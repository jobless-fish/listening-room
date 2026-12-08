const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1056,height:792},deviceScaleFactor:1});
const svg=fs.readFileSync(process.argv[2],'utf8');
await p.setContent('<body style="margin:0;background:#000">'+svg+'</body>');
await p.screenshot({path:process.argv[3]});await b.close();})();
