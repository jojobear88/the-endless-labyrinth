// node tools/make_audio.mjs — tổng hợp toàn bộ âm thanh (không dùng mẫu có bản quyền)
import fs from 'fs';const R=22050;let sd=31;const rnd=()=>((sd=(sd*16807)%2147483647)/2147483647)*2-1,TP=2*Math.PI;
const N=s=>new Float32Array(s*R|0),mk=(s,f)=>N(s).map((_,i)=>f(i/R,i)),hz=n=>440*2**((n-69)/12);
function bq(x,f,t='low',q=.7){const w=TP*f/R,c=Math.cos(w),a=Math.sin(w)/2/q;let b=t=='low'?[(1-c)/2,1-c,(1-c)/2]:t=='high'?[(1+c)/2,-1-c,(1+c)/2]:[a,0,-a];let x1=0,x2=0,y1=0,y2=0;const A=1+a;return x.map(v=>{const y=(b[0]*v+b[1]*x1+b[2]*x2+2*c*y1-(1-a)*y2)/A;x2=x1;x1=v;y2=y1;y1=y;return y})}
const nm=x=>{let m=1e-9;for(const v of x)m=Math.max(m,Math.abs(v));return x.map(v=>v/m)},ns=(s,f,t,q)=>nm(bq(mk(s,rnd),f,t,q));
const put=(b,x,at,g=1)=>{const o=at*R|0;for(let i=0;i<x.length&&o+i<b.length;i++)b[o+i]+=x[i]*g};
const pad=(n,s,d=.4)=>{const f=hz(n),p=[0,1,2,3].map(rnd);return mk(s,t=>(Math.sin(TP*f*t+p[0])+.5*Math.sin(TP*2*f*t+p[1])+.2*Math.sin(TP*3*f*t+p[2])+.7*Math.sin(TP*(f+d)*t))*Math.min(1,t/(s*.35),(s-t)/(s*.35))*.4)};
const pno=(n,s=4,w=0)=>{const f=hz(n);return mk(s,t=>[[1,1],[2,.45],[3,.22],[4,.1]].reduce((a,[h,g])=>a+Math.sin(TP*f*h*(1+.0004*h*h)*t+w*Math.sin(TP*.8*t))*g*Math.exp(-t*(1.1+.7*h)),0)*.6)};
const box=(n,s=3)=>{const f=hz(n);return mk(s,t=>(Math.sin(TP*f*t)*Math.exp(-t*1.8)+.4*Math.sin(TP*f*4.07*t)*Math.exp(-t*6))*.6)};
const beat=mk(.4,t=>Math.sin(TP*(46*t+.3*Math.exp(-t*22)*-1))*Math.exp(-t*12));const wind=s=>{const x=nm(bq(bq(mk(s,rnd),420,'band',.6),700)),l=nm(bq(mk(s,rnd),.35));return x.map((v,i)=>v*(.35+.65*Math.abs(l[i])))};
const echo=(b,d,f)=>{const k=d*R|0;for(let i=k;i<b.length;i++)b[i]+=b[i-k]*f;return b};
function save(n,x,loop=0,pk=.7){if(loop){const k=loop*R|0,L=x.length-k,y=x.slice(0,L);for(let i=0;i<k;i++){const u=i/k;y[i]=x[i]*Math.sqrt(u)+x[L+i]*Math.sqrt(1-u)}x=y}x=nm(x);const b=Buffer.alloc(44+x.length*2);b.write('RIFF');b.writeUInt32LE(36+x.length*2,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(R,24);b.writeUInt32LE(R*2,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(x.length*2,40);x.forEach((v,i)=>b.writeInt16LE(v*pk*32767|0,44+i*2));fs.writeFileSync(new URL('../game/audio/'+n+'.wav',import.meta.url),b)}
const L=36,drone=(b,ch,g=.09,step=8.6)=>ch.forEach((c,i)=>c.forEach((n,j)=>put(b,pad(n,step+2.4,.25+.2*j),i*step,g)));let b;
b=N(L);put(b,wind(L),0,.05);drone(b,[[33,45,48],[32,44,47],[29,41,48],[28,40,44]]);[69,72,76,75,69,68,64,63,69,72,77,76,68,64,60,57].forEach((n,i)=>put(b,box(n),1+i*2.1,.12));save('title',echo(b,.38,.3),2,.6);
b=N(L);put(b,wind(L),0,.14);put(b,ns(L,90),0,.12);drone(b,[[31,38],[30,37],[31,38],[32,39]],.07);for(let i=0;i<13;i++)put(b,mk(.3,t=>Math.sin(TP*(1300-900*t)*t)*Math.exp(-t*26)),2+i*2.55+rnd()*.7,.07);save('maze',echo(b,.45,.42),2,.55);
b=N(L);put(b,ns(L,110),0,.2);for(let k=0;k<60;k++){put(b,beat,k*.6,.5);put(b,beat,k*.6+.2,.26)}drone(b,[[45,46,52],[44,45,51],[46,47,53],[45,46,57]],.075);for(let i=0;i<8;i++)put(b,ns(1.6,2600+i*200,'band',14).map((v,k,a)=>v*Math.sin(Math.PI*k/a.length)),3+i*4.2,.06);save('dread',b,2.4,.6);
b=N(L);drone(b,[[45,52,57],[41,48,57],[43,50,55],[40,47,56]],.05);[69,72,76,81,79,76,72,74,71,74,79,76,71,68,69,64].forEach((n,i)=>put(b,pno(n,5),i*2.1+.2,.2));save('memory',echo(b,.32,.25),2,.55);
b=N(L);put(b,mk(L,t=>.5*Math.sin(TP*60*t)+.25*Math.sin(TP*120*t+Math.sin(TP*.3*t))),0,.09);put(b,ns(L,240),0,.1);drone(b,[[33,34],[32,33],[33,34],[31,33]],.07);for(let i=0;i<30;i++)put(b,mk(.09,t=>Math.sin(TP*980*t)*Math.min(1,(.09-t)*60)),1+i*1.15,.035);save('lab',b,2,.55);
b=N(L);drone(b,[[45,52,57,60],[41,48,57,60],[38,50,53,57],[40,52,56,59]],.06);[69,72,76,72,69,72,77,72,69,74,77,74,68,71,76,71].forEach((n,i)=>{put(b,pno(n,4),i*2.1,.18);put(b,pno(n-12,4),i*2.1+1.05,.1)});put(b,wind(L),0,.03);save('ending',echo(b,.4,.3),2,.62);
const E=k=>(v,i,a)=>v*Math.exp(-i/R*k);
b=N(1.6);put(b,ns(.05,2400,'band').map(E(60)),0,.8);put(b,ns(1.4,380).map((v,i)=>v*(.3+.7*Math.abs(Math.sin(i/R*22)))*Math.exp(-i/R*2.4)),.08,.7);put(b,beat,1.1,.7);save('door',b,0,.75);
b=N(1);put(b,ns(1,1500,'high').map((v,i)=>v*Math.exp(-i/R*9)),0,1);put(b,beat,0,.4);save('flash',b,0,.5);
b=N(1.2);const zz=ns(1.2,1700,'band',.8);save('glitch',zz.map((v,i)=>v*(Math.floor(i/R*17)%3?1:.1)*(1-i/R/1.2)+.25*Math.sin(TP*820*i/R)*(i/R%0.31<.08)),0,.38);
b=N(1.6);put(b,ns(1.5,170).map(E(3.4)),0,1);put(b,beat,0,1);for(let i=0;i<14;i++)put(b,ns(.12,500+i*70,'band').map(E(30)),.1+i*.07,.4);save('quake',b,0,.9);
b=N(1.3);for(let i=0;i<40;i++){const f=2200+Math.abs(rnd())*4800;put(b,mk(.3,t=>Math.sin(TP*f*t)*Math.exp(-t*24)),Math.abs(rnd())**2*.7,.25)}put(b,ns(.3,3000,'high').map(E(14)),0,.7);save('glass',b,0,.6);
save('growl',mk(1.9,t=>{const f=62+16*Math.sin(TP*.5*t);return (((f*t+.05*Math.sin(TP*23*t))%1)*2-1)*(.6+.4*Math.sin(TP*27*t))*Math.sin(Math.PI*t/1.9)}).reduce((a,v,i)=>(a[i]=v,a),N(1.9)),0,.6);
b=mk(3.2,t=>{const e=Math.sin(Math.PI*t/3.2)**.7,f=260+250*Math.sin(Math.PI*Math.min(1,t/2.6))**1.2;return e*f});let ph=0;b=b.map((f,i)=>{const t=i/R,F=260+250*Math.sin(Math.PI*Math.min(1,t/2.6))**1.2;ph+=TP*F/R;return(Math.sin(ph)+.3*Math.sin(2*ph)+.1*rnd())*Math.sin(Math.PI*t/3.2)**.7});save('howl',echo(b,.27,.35),0,.6);
b=N(.7);put(b,ns(.25,2600,'band').map(E(16)),0,.9);put(b,ns(.5,260).map(E(12)),.05,.9);save('slash',b,0,.7);
b=N(2.4);put(b,beat,.05,1);put(b,beat,.33,.6);put(b,beat,1.25,1);put(b,beat,1.53,.6);save('heart',b,0,.95);
save('paper',ns(.6,3800,'band').map((v,i)=>v*Math.abs(Math.sin(i/R*31))*Math.exp(-i/R*5)),0,.35);save('drip',echo(mk(1.1,t=>t<.25?Math.sin(TP*(700+1500*t)*t)*Math.exp(-t*22):0),.21,.4),0,.5);
b=N(2.6);[69,76,81].forEach((n,i)=>put(b,box(n,2.4),i*.11,.6));save('item',echo(b,.2,.3),0,.5);
b=N(1.6);for(let i=0;i<9;i++)put(b,mk(.16,t=>(Math.sin(TP*(1700+i*130)*t)+Math.sin(TP*2911*t))*Math.exp(-t*30)),i*.13,.5);save('chain',b,0,.5);
b=N(1.4);for(let i=0;i<6;i++)put(b,ns(.05,1800,'high').map(E(70)).map((v,k)=>v),i*.21,1),put(b,beat,i*.21,.7);save('gun',echo(b,.09,.3),0,.75);
save('ui',mk(.06,t=>Math.sin(TP*520*t)*Math.exp(-t*70)),0,.25);save('ash',wind(4).map((v,i)=>v*Math.sin(Math.PI*i/R/4)),0,.5);
save('alarm',mk(2.4,t=>Math.sign(Math.sin(TP*(t%.8<.4?620:470)*t))*.5),0,.22);
