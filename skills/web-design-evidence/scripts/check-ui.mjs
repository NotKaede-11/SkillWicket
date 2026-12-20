// Explicit, read-only review of a trusted local preview. No user browser state.
import {createRequire} from 'node:module';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function localURL(value) {
  const u = new URL(value);
  if (u.protocol !== 'http:' || !['localhost','127.0.0.1','[::1]'].includes(u.hostname)
      || u.username || u.password) throw Error('Use a local HTTP preview without credentials');
  return u;
}

export async function check(value) {
  const url = localURL(value);
  const load = createRequire(resolve('package.json'));
  let chromium;
  try { ({chromium} = load('playwright')); }
  catch { ({chromium} = load('playwright-core')); }
  const browser = await chromium.launch({headless:true, executablePath:process.env.UI_CHROME || undefined});
  const report = [];
  try {
    for (const [width,height] of [[1440,900],[1280,800],[768,1024],[390,844]]) {
      const context = await browser.newContext({viewport:{width,height}, serviceWorkers:'block',
        reducedMotion:width === 390 ? 'reduce' : 'no-preference',hasTouch:width <= 768,acceptDownloads:false});
      const errors = new Set(), review = new Set();
      const page = await context.newPage();
      page.on('pageerror',e=>errors.add('runtime '+e.name));
      page.on('console',m=>{if(m.type()==='error')review.add('console error');});
      page.on('response',r=>{if(r.status()>=400)errors.add(r.status()+' '+r.request().resourceType());});
      page.on('requestfailed',r=>{
        if(new URL(r.url()).origin===url.origin && r.failure()?.errorText!=='net::ERR_ABORTED')
          errors.add('failed '+r.resourceType());
      });
      page.setDefaultTimeout(12000);
      await context.routeWebSocket('**/*',ws=>ws.close());
      await context.route('**/*',async route=>{
        const r=route.request(), u=new URL(r.url());
        if(u.origin!==url.origin || !['GET','HEAD'].includes(r.method())){
          review.add('blocked external or write request');
          return route.abort();
        }
        // A redirect after continue() may bypass interception. Inspect every first hop.
        try {
          const response=await route.fetch({maxRedirects:0,timeout:10000});
          const target=response.headers().location;
          if(target && new URL(target,r.url()).origin!==url.origin){
            errors.add('blocked external redirect');
            return route.abort();
          }
          return route.fulfill({response});
        } catch {
          errors.add('request failed');
          return route.abort().catch(()=>{});
        }
      });
      await page.goto(url.href,{waitUntil:'load',timeout:15000});
      const result=await page.evaluate(async()=>{
        await Promise.race([document.fonts.ready,new Promise(done=>setTimeout(done,2000))]);
        const all=s=>Array.from(document.querySelectorAll(s));
        const issues=[], advice=[], findings=[];
        if(document.fonts.status==='loading')advice.push('fonts still loading');
        const flag=(rule,el)=>{
          if(findings.length>=80)return;
          const parts=[];
          for(let node=el;node && node!==document.body;node=node.parentElement){
            let i=1;
            for(let n=node.previousElementSibling;n;n=n.previousElementSibling)i++;
            parts.unshift(node.localName+':nth-child('+i+')');
          }
          findings.push({rule,selector:['body',...parts].join(' > ')});
        };
        if(document.documentElement.scrollWidth>innerWidth+1)issues.push('horizontal overflow');
        const ids=all('[id]').map(el=>el.id);
        if(new Set(ids).size!==ids.length)issues.push('duplicate ID');
        for(const a of all('a[href^="#"]')){
          const id=a.getAttribute('href').slice(1);
          try {
            if(id && !document.getElementById(decodeURIComponent(id)))issues.push('missing fragment target');
          } catch { issues.push('malformed fragment'); }
        }
        for(const el of all('[aria-controls],[aria-labelledby],[aria-describedby],label[for]')){
          for(const key of ['aria-controls','aria-labelledby','aria-describedby','for']){
            const refs=el.getAttribute(key)?.trim();
            if(refs && refs.split(/\s+/).some(id=>!document.getElementById(id))) issues.push('missing '+key+' target');
          }
        }
        if(all('img').some(i=>i.complete && i.currentSrc && !i.naturalWidth))issues.push('broken image');
        if(all('img:not([alt])').length)advice.push('image without alt');
        for(const el of all('button,a[href],input:not([type=hidden]),select,textarea,[role=button]')){
          const r=el.getBoundingClientRect();
          if(!r.width || !r.height || getComputedStyle(el).visibility==='hidden')continue;
          if(!el.labels?.length && !el.innerText?.trim() && !el.getAttribute('aria-label') &&
             !el.getAttribute('aria-labelledby') && !el.querySelector('img[alt]:not([alt=""])') &&
             !el.matches('input[type=submit],input[type=reset]'))flag('control-name',el);
          if((r.width<24 || r.height<24) && getComputedStyle(el).display!=='inline')flag('small-target',el);
          if(el.tabIndex>0)flag('positive-tabindex',el);
          const center=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);
          if(center && !el.contains(center) && !el.disabled)flag('covered-center',el);
        }
        for(const el of all('body *')){
          if(!el.clientWidth || !el.clientHeight)continue;
          const style=getComputedStyle(el);
          if(el.scrollWidth>el.clientWidth+2 && ['hidden','clip'].includes(style.overflowX)
             && style.textOverflow!=='ellipsis' && el.textContent.trim())flag('clipped-text',el);
          if(el.getBoundingClientRect().right>innerWidth+2 && style.position!=='fixed')flag('outside-width',el);
          if(el.matches('p,li') && parseFloat(style.fontSize)<12)flag('tiny-copy',el);
          if(el.matches('h1,h2,h3') && el.clientHeight>innerHeight*.55)flag('oversized-heading',el);
          if(matchMedia('(prefers-reduced-motion: reduce)').matches && style.animationName!=='none'
             && style.animationIterationCount.includes('infinite'))flag('continuous-motion',el);
        }
        for(const rule of new Set(findings.map(f=>f.rule)))advice.push(rule);
        if(all('h1').length!==1)advice.push('check heading hierarchy');
        const cards=all('article,section,li').filter(el=>parseFloat(getComputedStyle(el).borderRadius)>=16);
        if(cards.length>=6)advice.push('review repeated rounded containers for hierarchy');
        if(all('body *').filter(e=>getComputedStyle(e).backgroundImage.includes('gradient(')).length>10)
          advice.push('review competing gradients');
        return {issues,advice,findings};
      });
      result.issues.forEach(x=>errors.add(x));
      result.advice.forEach(x=>review.add(x));
      report.push({width,height,errors:[...errors],review:[...review],findings:result.findings});
      await context.close();
    }
  } finally { await browser.close(); }
  return report;
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
  const rows=await check(process.argv[2]);
  console.log(JSON.stringify(rows,null,2));
  process.exitCode=rows.some(r=>r.errors.length) ? 1 : 0;
}
