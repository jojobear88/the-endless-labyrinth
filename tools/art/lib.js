// Bộ dựng cảnh: camera 3D đơn giản + hậu kỳ dithering
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,rr=(a,b)=>a+(b-a)*rnd();
let g,cv,S=1,Lt=[],amb=.1,F=520,HY=250,CAM=1.5,CX=480;
function begin(s=1,w=960,h=540){seed=7;S=s;cv=document.createElement('canvas');cv.width=w*s;cv.height=h*s;g=cv.getContext('2d',{willReadFrequently:true});g.scale(s,s);g.lineJoin=g.lineCap='round';Lt=[];amb=.1;F=520;HY=250;CAM=1.5;CX=480;g.fillStyle='#040406';g.fillRect(0,0,w,h)}
const pj=(p)=>{const z=Math.max(.25,p[2]);return[CX+F*p[0]/z,HY-F*(p[1]-CAM)/z,z]};
const light=(x,y,z,i,c=[1,1,1],k=.35)=>Lt.push({p:[x,y,z],i,c,k});
function lit(p,n,c){let r=amb,gg=amb,b=amb;for(const l of Lt){const d=[l.p[0]-p[0],l.p[1]-p[1],l.p[2]-p[2]],q=Math.hypot(...d)||1;const f=l.i*Math.max(.06,(d[0]*n[0]+d[1]*n[1]+d[2]*n[2])/q)/(1+l.k*q*q);r+=f*l.c[0];gg+=f*l.c[1];b+=f*l.c[2]}return[c[0]*r,c[1]*gg,c[2]*b]}
const rgb=(c,a=1)=>`rgba(${c.map(v=>Math.max(0,Math.min(255,v|0))).join()},${a})`;
function poly(pts,fill,stroke,lw=1){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw;g.stroke()}}
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
function face(A,B,C,D,nu,nv,col,n,o={}){for(let j=0;j<nv;j++){const off=o.brick&&j%2?.5:0;for(let i=off?-1:0;i<nu;i++){const u0=Math.max(0,(i+off)/nu),u1=Math.min(1,(i+1+off)/nu),v0=j/nv,v1=(j+1)/nv;if(u1<=u0)continue;const P=(u,v)=>mix(mix(A,B,u),mix(D,C,u),v);const m=P((u0+u1)/2,(v0+v1)/2);let c=o.fn?o.fn((u0+u1)/2,(v0+v1)/2,col):col;const jt=1+rr(-1,1)*(o.jit??.12);c=lit(m,n,c.map(v=>v*jt));const q=[P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)].map(pj);poly(q,rgb(c),o.gap?rgb(c.map(v=>v*o.gap)):rgb(c),o.gap?Math.max(.6,5/q[0][2]):.6)}}}
function room(w,h,z0,z1,o){const x=w/2,t=o.t||.5,nu=Math.max(1,Math.round(w/t)),nz=Math.max(1,Math.round((z1-z0)/t)),nh=Math.max(1,Math.round(h/(o.th||t)));
 const wo=o.wo||{gap:.45,brick:1,jit:.2},fo=o.fo||{gap:.5,jit:.15},co=o.co||{jit:.08};
 if(o.floor)face([-x,0,z0],[x,0,z0],[x,0,z1],[-x,0,z1],nu,nz*2,o.floor,[0,1,0],fo);
 if(o.ceil)face([-x,h,z0],[x,h,z0],[x,h,z1],[-x,h,z1],nu,nz*2,o.ceil,[0,-1,0],co);
 if(o.back)face([-x,h,z1],[x,h,z1],[x,0,z1],[-x,0,z1],nu,nh,o.back,[0,0,-1],o.bo||wo);
 if(o.wall){face([-x,h,z0],[-x,h,z1],[-x,0,z1],[-x,0,z0],nz,nh,o.wall,[1,0,0],wo);face([x,h,z0],[x,h,z1],[x,0,z1],[x,0,z0],nz,nh,o.wall,[-1,0,0],wo)}}
function box(x,y,z,w,h,d,c,o={}){const a=x-w/2,b=x+w/2,n=o.n||3,f={jit:.03,...o};
 if(y+h<CAM)face([a,y+h,z],[b,y+h,z],[b,y+h,z+d],[a,y+h,z+d],n,n,c,[0,1,0],f);if(y>CAM)face([a,y,z],[b,y,z],[b,y,z+d],[a,y,z+d],n,n,c,[0,-1,0],f);
 if(a>0)face([a,y+h,z],[a,y+h,z+d],[a,y,z+d],[a,y,z],n,n,c,[-1,0,0],f);if(b<0)face([b,y+h,z],[b,y+h,z+d],[b,y,z+d],[b,y,z],n,n,c,[1,0,0],f);
 face([a,y+h,z],[b,y+h,z],[b,y,z],[a,y,z],n,n,c,[0,0,-1],f);
 if(o.line){const q=[[a,y+h,z],[b,y+h,z],[b,y,z],[a,y,z]].map(pj);poly(q,null,o.line,1)}}
const glow=(x,y,r,c,a=1,m='lighter')=>{g.save();g.globalCompositeOperation=m;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,rgb(c,a));q.addColorStop(.4,rgb(c,a*.35));q.addColorStop(1,rgb(c,0));g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()};
function vig(a=.75,r0=230,r1=620){const q=g.createRadialGradient(480,260,r0,480,270,r1);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,`rgba(0,0,0,${a})`);g.fillStyle=q;g.fillRect(0,0,960,540)}
function line(pts,c,w=1,j=0){g.beginPath();pts.forEach((p,i)=>{const x=p[0]+rr(-j,j),y=p[1]+rr(-j,j);i?g.lineTo(x,y):g.moveTo(x,y)});g.strokeStyle=c;g.lineWidth=w;g.stroke()}
const oval=(x,y,a,b,c,s,lw=1,rot=0)=>{g.beginPath();g.ellipse(x,y,a,b,rot,0,7);if(c){g.fillStyle=c;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}};
function text(t,x,y,sz,c,f='Arial',al='center',rot=0){g.save();g.translate(x,y);g.rotate(rot);g.font=`${sz}px ${f}`;g.textAlign=al;g.fillStyle=c;g.fillText(t,0,0);g.restore()}
function splat(x,y,r,c,n=26,flat=1){g.fillStyle=c;for(let i=0;i<n;i++){const a=rr(0,6.3),d=r*Math.pow(rnd(),.6);oval(x+Math.cos(a)*d,y+Math.sin(a)*d*flat,rr(.05,.28)*r,rr(.05,.28)*r*flat,c)}}
function drip(x,y,l,w,c){line([[x,y],[x,y+l]],c,w);oval(x,y+l,w*.8,w*1.1,c)}
function vein(x,y,a,len,w,c){let p=[[x,y]];for(let i=0;i<len;i++){a+=rr(-.5,.5);x+=Math.cos(a)*9;y+=Math.sin(a)*9;p.push([x,y]);if(w>1&&rnd()<.16)vein(x,y,a+rr(-1.2,1.2),len*.5,w*.6,c)}line(p,c,w)}
function crack(x,y,n,len,c,w=1){for(let i=0;i<n;i++){let a=i/n*6.28+rr(-.2,.2),X=x,Y=y,p=[[x,y]];const m=len*rr(.5,1);for(let d=0;d<m;d+=m/6){a+=rr(-.25,.25);X+=Math.cos(a)*m/6;Y+=Math.sin(a)*m/6;p.push([X,Y])}line(p,c,w)}}
function sun(x,y,r,c,hole='#000',sy=1){g.save();g.translate(x,y);g.scale(1,sy);g.fillStyle=c;for(let i=0;i<8;i++){g.save();g.rotate(i*Math.PI/4);g.beginPath();g.moveTo(0,-r*(i%2?.9:1));g.lineTo(r*.12,-r*.3);g.lineTo(-r*.12,-r*.3);g.fill();g.restore()}g.beginPath();g.arc(0,0,r*.68,0,7);g.strokeStyle=c;g.lineWidth=r*.1;g.stroke();g.beginPath();g.arc(0,0,r*.36,0,7);g.fill();g.fillStyle=hole;g.beginPath();g.arc(0,0,r*.17,0,7);g.fill();g.restore()}
const B4=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>(v+.5)/16-.5);
const RAMP=[[5,5,8],[25,24,31],[56,54,64],[101,98,108],[158,154,160],[228,223,215]];
function dither(c,o={}){const x=c.getContext('2d'),w=c.width,h=c.height,d=x.getImageData(0,0,w,h),p=d.data,N=RAMP.length-1,gm=o.g||1,gr=o.grain??10,thr=o.thr||.34;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const k=(j*w+i)*4;if(o.alpha){p[k+3]=p[k+3]>120?255:0;if(!p[k+3])continue}const b=B4[(j&3)*4+(i&3)],n=(Math.random()-.5)*gr;let r=p[k]+n,G=p[k+1]+n,B=p[k+2]+n;const mx=Math.max(r,G,B,1),mn=Math.min(r,G,B),s=(mx-mn)/mx;
 if(!o.mono&&s+b*.12>thr&&mx>28){const v=Math.pow(mx/255,gm);let q=Math.max(1,Math.round(v*4+b))/4;q=Math.min(1,q);const st=Math.min(1,s*1.25)/Math.max(s,.01);p[k]=Math.max(0,255*(1-(1-r/mx)*st))*q;p[k+1]=Math.max(0,255*(1-(1-G/mx)*st))*q;p[k+2]=Math.max(0,255*(1-(1-B/mx)*st))*q}
 else{const L=Math.pow(Math.max(0,(.3*r+.55*G+.15*B)/255),gm);const q=Math.max(0,Math.min(N,Math.round(L*N+b)));[p[k],p[k+1],p[k+2]]=RAMP[q]}}x.putImageData(d,0,0);return c}
const out=(n,c,t='image/png',q)=>_o(JSON.stringify({n,d:c.toDataURL(t,q)}));
const img=async u=>{const i=new Image;i.src=u;await i.decode();return i};
