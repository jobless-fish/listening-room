// node art/render_layers.js <scene.svg> <outdir>  -> preview.png (all layers) + layer_bg/mid/props/fg.png (transparent, 2112x1584)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [src,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const svg=fs.readFileSync(src,'utf8');const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1056,height:792},deviceScaleFactor:1});
await p.setContent('<body style="margin:0;background:#000">'+svg+'</body>');
await p.screenshot({path:path.join(out,'preview.png')});
const p2=await b.newPage({viewport:{width:1056,height:792},deviceScaleFactor:2});
await p2.setContent('<body style="margin:0;background:transparent">'+svg+'</body>');
for(const l of ['bg','mid','props','fg']){
  await p2.evaluate(id=>{for(const g of ['bg','mid','props','fg'])document.getElementById('g-'+g).style.display=(g===id)?'':'none';},l);
  await p2.screenshot({path:path.join(out,'layer_'+l+'.png'),omitBackground:true});}
await b.close();})();
