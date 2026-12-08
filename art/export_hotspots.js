// Export hs_* bounding boxes (SVG user units) for every scene into one JSON.
// usage: node art/export_hotspots.js <out.json> <scene_dir>...
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const out=process.argv[2];const dirs=process.argv.slice(3);const b=await chromium.launch();const p=await b.newPage();const res={};
for(const d of dirs){const svg=fs.readFileSync(path.join(d,'scene.svg'),'utf8');
 await p.setContent(`<html><body style="margin:0">${svg}</body></html>`);
 res[path.basename(d)]=await p.evaluate(()=>{const s=document.querySelector('svg');const vb=s.viewBox.baseVal;const o={_size:[vb.width,vb.height]};
  s.querySelectorAll('[id^="hs_"]').forEach(e=>{const r=e.getBBox();o[e.id.slice(3)]=[r.x,r.y,r.width,r.height].map(v=>Math.round(v))});return o;});}
fs.writeFileSync(out,JSON.stringify(res,null,1));await b.close();})();
