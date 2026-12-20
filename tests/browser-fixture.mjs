// Optional integration test. Run from an existing Playwright project.
import {createServer} from 'node:http';
import assert from 'node:assert/strict';
import {check} from '../skills/web-design-evidence/scripts/check-ui.mjs';
let writes=0, escaped=0;
const outside=createServer((req,res)=>{escaped++;res.end('unexpected');});
await new Promise(done=>outside.listen(0,'127.0.0.1',done));
const server=createServer((req,res)=>{
  if(req.method!=='GET') writes++;
  if(req.url==='/jump'){
    res.writeHead(302,{location:'http://127.0.0.1:'+outside.address().port+'/outside'});
    res.end();
    return;
  }
  if(req.url==='/missing'){res.writeHead(404);res.end();return;}
  res.setHeader('Content-Type','text/html');
  if(req.url==='/design'){
    res.end('<!doctype html><style>article{padding:24px;border-radius:24px;background:#eee}button{padding:16px}</style>'+
      '<style>@keyframes wave{to{opacity:.8}}h1{animation:wave 1s infinite}</style><main><h1>Plans</h1><h3>Options</h3><button>Start</button><button>Start</button>'+
      '<section><article>One</article><article>Two</article><article>Three</article><article>Four</article></section>'+
      '<div role="button">Unreachable</div></main>');
    return;
  }
  res.end('<!doctype html><meta name="viewport" content="width=device-width"><h1>Test</h1>'+
    (req.url==='/broken' ? '<button style="width:12px;height:12px"></button><a href="#%ZZ">Malformed</a><div style="width:30px;white-space:nowrap;overflow:hidden">Text that will clip</div><img src="/jump" alt=""><div id="x" style="width:1800px;height:100px"></div><div id="x"></div><img src="/missing"><a href="#none">Go</a><script>fetch("/submit",{method:"POST"}).catch(()=>{});throw Error("sample")</script>' : ''));
});
await new Promise(done=>server.listen(0,'127.0.0.1',done));
try {
  const url='http://127.0.0.1:'+server.address().port;
  const good=await check(url);
  assert.equal(good.length,4);
  for(const row of good){ assert.deepEqual(row.errors,[]); assert.deepEqual(row.findings,[]); }
  for(const row of await check(url+'/broken')){
    for(const label of ['horizontal overflow','missing fragment target','duplicate ID','runtime Error','404 image'])
      assert.ok(row.errors.includes(label),JSON.stringify(row));
    assert.ok(row.review.includes('blocked external or write request'));
    assert.ok(row.errors.includes('malformed fragment'));
    assert.ok(row.errors.includes('blocked external redirect'));
    for(const rule of ['small-target','clipped-text','control-name'])
      assert.ok(row.findings.some(item=>item.rule===rule && item.selector),rule);
  }
  for(const row of await check(url+'/design')){
    assert.deepEqual(row.errors,[]);
    for(const rule of ['repeated-panels','indistinct-actions','heading-skip','keyboard-reach'])
      assert.ok(row.findings.some(item=>item.rule===rule && item.selector),rule);
    assert.equal(row.review.includes('continuous-motion'),row.width===390);
    assert.equal(row.review.includes('missing viewport declaration'),row.width<=768);
  }
  assert.equal(writes,0);
  assert.equal(escaped,0);
  console.log('Passed four good, four advisory and four faulty views. No writes reached the server.');
} finally {server.close();outside.close();}
