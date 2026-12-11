const { chromium } = require('playwright');
const FPS=30, DUR=48, TOTAL=FPS*DUR, W=4;
(async () => {
  const b = await chromium.launch();
  await Promise.all([...Array(W).keys()].map(async w=>{
    const p = await b.newPage({viewport:{width:1080,height:1920}});
    await p.goto('file://'+process.cwd()+'/index.html'); await p.waitForFunction('window.READY');
    for(let f=w; f<TOTAL; f+=W){
      await p.evaluate(t=>seek(t), f/FPS);
      await p.screenshot({path:`frames/f${String(f).padStart(5,'0')}.jpg`, type:'jpeg', quality:93});
    }
  }));
  await b.close(); console.log('done');
})();
