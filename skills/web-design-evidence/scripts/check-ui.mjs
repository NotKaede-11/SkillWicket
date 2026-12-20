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
      await context.routeWebSocket('**/*',ws=>ws.close());
      await context.route('**/*',route=>{
        const r=route.request(), u=new URL(r.url());
        if(u.origin!==url.origin || !['GET','HEAD'].includes(r.method())){
          review.add('blocked external or write request');
          return route.abort();
        }
        return route.continue();
      });
      await page.goto(url.href,{waitUntil:'load',timeout:15000});
      const result=await page.evaluate(async()=>{
        await document.fonts.ready;
        const all=s=>Array.from(document.querySelectorAll(s));
        const issues=[], advice=[];
        if(document.documentElement.scrollWidth>innerWidth+1)issues.push('horizontal overflow');
        const ids=all('[id]').map(el=>el.id);
        if(new Set(ids).size!==ids.length)issues.push('duplicate ID');
        for(const a of all('a[href^="#"]')){
          const id=a.getAttribute('href').slice(1);
          if(id && !document.getElementById(decodeURIComponent(id)))issues.push('missing fragment target');
        }
        for(const el of all('[aria-controls],[aria-labelledby],[aria-describedby],label[for]')){
          for(const key of ['aria-controls','aria-labelledby','aria-describedby','for']){
            const refs=el.getAttribute(key)?.trim();
            if(refs && refs.split(/\s+/).some(id=>!document.getElementById(id))) issues.push('missing '+key+' target');
          }
        }
        if(all('img').some(i=>i.complete && i.currentSrc && !i.naturalWidth))issues.push('broken image');
        if(all('img:not([alt])').length)advice.push('image without alt');
        if(all('button,input:not([type=hidden]),select,textarea').some(e=>
          !e.labels?.length && !e.innerText?.trim() && !e.getAttribute('aria-label') &&
          !e.getAttribute('aria-labelledby') && !e.value))advice.push('inspect control names');
        if(all('h1').length!==1)advice.push('check heading hierarchy');
        const cards=all('article,section,li').filter(el=>parseFloat(getComputedStyle(el).borderRadius)>=16);
        if(cards.length>=6)advice.push('review repeated rounded containers for hierarchy');
        if(all('body *').filter(e=>getComputedStyle(e).backgroundImage.includes('gradient(')).length>10)
          advice.push('review competing gradients');
        return {issues,advice};
      });
      result.issues.forEach(x=>errors.add(x));
      result.advice.forEach(x=>review.add(x));
      report.push({width,height,errors:[...errors],review:[...review]});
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
