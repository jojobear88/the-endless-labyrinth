// node tools/art/build.mjs bg|sprites|ui [tên]; 'sprites full [cop|tort|wolf|mon|flint|pris|soul]' = bản màu của các biểu cảm  — sinh toàn bộ hình bổ sung vào game/
import {run} from './cdp.mjs';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';import os from 'os';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.join(here,'../../game');const [what,only='',one='']=process.argv.slice(2);
const rd=f=>fs.readFileSync(path.join(here,f),'utf8');const A={};
if(what!='bg')for(const f of['chara/flint_spirit','chara/ken_child_clean','chara/ken_wolf_full','chara/flint_monster','black_sun_logo'])A[path.basename(f)]='data:image/webp;base64,'+fs.readFileSync(path.join(root,'images',f+'.webp'),'base64');
if(what=='sprites'){for(const f of['ken_cop','ken_tortured','flint','flint_prisoner'])A[f]='data:image/webp;base64,'+fs.readFileSync(path.join(root,'images/chara',f+'.webp'),'base64');for(const f of['child','cop','tortured','wolf','flint','prisoner','flint_monster'])A['s_'+f]='data:image/webp;base64,'+fs.readFileSync(path.join(here,'sheets',f+'.webp'),'base64')}
const main={bg:`for(const k in BG)if(k.includes(ONLY))BG[k]();if('hub'.includes(ONLY))for(const s of[1,2,3])for(const m of['','open','hover'])hub(s,m)`,sprites:'await SPR()',items:'ITEMS()',ui:'await UI()'}[what];
const h=path.join(os.tmpdir(),`tel_${what}_${process.pid}.html`);
fs.writeFileSync(h,`<meta charset=utf8><script>${rd('lib.js')};${rd('bg.js')};${rd('faces.js')};${fs.existsSync(path.join(here,what+'.js'))&&what!='bg'?rd(what+'.js'):''};const A=${JSON.stringify(A)},ONLY='${only}',FACE='${one}';(async()=>{${main};_o('{"done":1}')})()</script>`);
let n=0;await run(h,(name,b)=>{const p=path.join(root,name.startsWith('gui/')?name:'images/'+name);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,b);n++});console.log(what,n);process.exit(0)
