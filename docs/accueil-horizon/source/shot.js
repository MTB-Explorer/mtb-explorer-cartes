const {chromium}=require('playwright');
(async()=>{
 const [,, out, lat, lon, z, pitch, b, w, h, ex]=process.argv;
 const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'],proxy:{server:process.env.HTTPS_PROXY||'http://127.0.0.1:45207',bypass:'localhost,127.0.0.1'}});
 const pg=await br.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:2});
 pg.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text().slice(0,150))});
 await pg.goto(`http://localhost:8765/map.html?lat=${lat}&lon=${lon}&z=${z}&pitch=${pitch}&b=${b}&ex=${ex||1.4}`);
 await pg.waitForFunction('window.__ready===true',null,{timeout:90000}).catch(e=>console.log('timeout'));
 await pg.screenshot({path:out});
 await br.close();
})();
