const {chromium}=require('playwright');
(async()=>{
 const [,, out, qs]=process.argv;
 const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'],proxy:{server:process.env.HTTPS_PROXY||'http://127.0.0.1:45207',bypass:'localhost,127.0.0.1'}});
 const pg=await br.newPage({viewport:{width:+(process.env.VW||640),height:+(process.env.VH||320)},deviceScaleFactor:2});
 pg.on('console',m=>{if(m.type()==='error'||m.type()==='log')console.log(m.type(),m.text().slice(0,200))});
 pg.on('pageerror',e=>console.log('PAGEERR',String(e).slice(0,300)));
 await pg.goto('http://localhost:8765/mountain.html?'+qs);
 await pg.waitForFunction('window.__ready===true',null,{timeout:120000}).catch(e=>console.log('timeout'));
 await pg.locator('canvas').screenshot({path:out,omitBackground:true});
 await br.close();
})();
