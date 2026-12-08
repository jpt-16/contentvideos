// transparent caption layer: node tools/render_caps.js [frames=1050] [only comma list]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const root=path.resolve(__dirname,'..');const dir=path.join(root,'build','caps');fs.mkdirSync(dir,{recursive:true});
 const total=+(process.argv[2]||1050);const only=process.argv[3];
 const b=await chromium.launch();const pg=await (await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1})).newPage();
 pg.on('pageerror',e=>console.log('PAGEERR',e.message));
 await pg.goto('file://'+path.join(root,'src','captions.html'));await pg.waitForTimeout(300);
 let blank=null;const list=only?only.split(',').map(Number):[...Array(total).keys()];
 for(const i of list){const empty=await pg.evaluate(n=>{window.renderFrame(n);return document.getElementById('root').innerHTML===''},i);
  const f=path.join(dir,'cap_'+String(i).padStart(4,'0')+'.png');
  if(empty&&blank&&fs.existsSync(blank))fs.copyFileSync(blank,f);else{await pg.screenshot({path:f,omitBackground:true});if(empty)blank=f}}
 await b.close();console.log('caps done',list.length)})();
