const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:14040,height:1350}});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>window.ready.then(()=>1));await p.waitForTimeout(400);
for(let i=0;i<13;i++)await p.screenshot({path:`${__dirname}/../slide-${String(i+1).padStart(2,'0')}.png`,clip:{x:i*1080,y:0,width:1080,height:1350}});await b.close()})()
