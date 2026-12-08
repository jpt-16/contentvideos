// usage: node tools/render.js shot_01_hook 90 [outdir]  -> PNG frames + mp4
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{
 const [name,frames,only]=[process.argv[2],+process.argv[3],process.argv[4]];
 const root=path.resolve(__dirname,'..');const dir=path.join(root,'build',name);fs.mkdirSync(dir,{recursive:true});
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const ctx=await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 const pg=await ctx.newPage();pg.on('pageerror',e=>console.log('PAGEERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 await pg.goto('file://'+path.join(root,'src',name+'.html'));await pg.waitForTimeout(300);
 const list=only?only.split(',').map(Number):[...Array(frames).keys()];
 for(const i of list){await pg.evaluate(n=>window.renderFrame(n),i);await pg.screenshot({path:path.join(dir,'frame_'+String(i).padStart(4,'0')+'.png')})}
 await b.close();
 if(!only){fs.mkdirSync(path.join(root,'out'),{recursive:true});
  execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${dir}/frame_%04d.png -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p ${path.join(root,'out',name+'.mp4')}`);}
 console.log('done',name,list.length);
})();
