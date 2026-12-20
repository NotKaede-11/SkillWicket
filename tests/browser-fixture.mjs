// Optional integration test. Run from an existing Playwright project.
import {createServer} from 'node:http';
import assert from 'node:assert/strict';
import {check} from '../skills/web-design-evidence/scripts/check-ui.mjs';
let writes=0;
const server=createServer((req,res)=>{
  if(req.method!=='GET') writes++;
  if(req.url==='/missing'){res.writeHead(404);res.end();return;}
  res.setHeader('Content-Type','text/html');
  res.end('<!doctype html><meta name="viewport" content="width=device-width"><h1>Test</h1>'+
    (req.url==='/broken' ? '<div id="x" style="width:1800px;height:100px"></div><div id="x"></div><img src="/missing"><a href="#none">Go</a><script>fetch("/submit",{method:"POST"}).catch(()=>{});throw Error("sample")</script>' : ''));
});
await new Promise(done=>server.listen(0,'127.0.0.1',done));
try {
  const url='http://127.0.0.1:'+server.address().port;
  const good=await check(url);
  assert.equal(good.length,4);
  for(const row of good) assert.deepEqual(row.errors,[]);
  for(const row of await check(url+'/broken')){
    for(const label of ['horizontal overflow','missing fragment target','duplicate ID','runtime Error','404 image'])
      assert.ok(row.errors.includes(label),JSON.stringify(row));
    assert.ok(row.review.includes('blocked external or write request'));
  }
  assert.equal(writes,0);
  console.log('Passed four good and four faulty views. No writes reached the server.');
} finally {server.close();}
