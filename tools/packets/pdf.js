const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const B=__dirname+'/build/';
const jobs=JSON.parse(fs.readFileSync(B+'jobs.json'));
for(const [h,out] of jobs){await p.goto('file://'+B+h);await p.waitForTimeout(250);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((pg,i)=>{const ft=pg.querySelector('.ft').getBoundingClientRect().top;let m=0;pg.querySelectorAll('*').forEach(e=>{if(e.closest('.ft'))return;const r=e.getBoundingClientRect();if(r.height>0)m=Math.max(m,r.bottom)});return Math.round(ft-m)}));
const bad=ov.map((v,i)=>v<6?(i+1)+':'+v:null).filter(Boolean);
console.log(out, ov.length+'pp', bad.length?'OVERFLOW '+bad.join(' '):'ok');
await p.pdf({path:__dirname+'/out/'+out,format:'Letter',printBackground:true,preferCSSPageSize:true});}
await b.close()})()
