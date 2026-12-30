// node render.js overlay.json outDir [t1,t2,...]   renders transparent overlay frames
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,dj,out,only]=process.argv,D=JSON.parse(fs.readFileSync(dj)),W=4;fs.mkdirSync(out,{recursive:true});
const list=only?only.split(',').map(t=>Math.round(t*D.fps)):[...Array(D.frames).keys()];const b=await chromium.launch();
await Promise.all([...Array(W).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'overlay.html'));
await p.evaluate(async d=>{init(d);seek(0);await Promise.all(['800 40px Cairo','700 40px Cairo','700 40px Inter'].map(f=>document.fonts.load(f,'شA')))},D);
for(const f of list.filter((_,i)=>i%W==w)){await p.evaluate(t=>seek(t),f/D.fps);await p.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}}));
await b.close()})();
