async function UI(){const I={};for(const k in A)I[k]=await img(A[k]);const W2='gui/';
const cvs=(w,h,f)=>{cv=document.createElement('canvas');cv.width=w;cv.height=h;g=cv.getContext('2d',{willReadFrequently:true});g.lineJoin=g.lineCap='round';seed=13;f(w,h);return cv};
const INK=[9,8,12],BO='#d9d4cb',MU='#57545e';
const put=(n,c)=>{out('gui/'+n,c)};const both=(n,w,h,f)=>{const c=cvs(w,h,f);put(n,c);put('phone/'+n,c)};
// alpha dithering: a(x,y)->0..1 , điểm 3px
const dfade=(w,h,a,c=INK,mx=1,s=3)=>{for(let y=0;y<h;y+=s)for(let x=0;x<w;x+=s){const v=a(x/w,y/h)+B4[(y/s&3)*4+(x/s&3)]*.98;if(v>.5){g.fillStyle=rgb(c,mx);g.fillRect(x,y,s,s)}}};
both('textbox.png',1920,318,(w,h)=>{dfade(w,h,(u,v)=>Math.min(1,v*5.2),INK,.93)});
both('nvl.png',1920,1080,(w,h)=>{g.fillStyle='rgba(6,5,9,.94)';g.fillRect(0,0,w,h)});
both('namebox.png',300,56,(w,h)=>{});
const plate=(w,h,bg,ln,inv)=>{g.fillStyle=bg;g.beginPath();g.moveTo(14,0);g.lineTo(w,0);g.lineTo(w-14,h);g.lineTo(0,h);g.fill();if(ln){g.strokeStyle=ln;g.lineWidth=3;g.beginPath();g.moveTo(14,1.5);g.lineTo(w-2,1.5);g.moveTo(0,h-1.5);g.lineTo(w-14,h-1.5);g.stroke()}};
both('button/choice_idle_background.png',1180,76,(w,h)=>plate(w,h,'rgba(9,8,12,.92)',MU));both('button/choice_hover_background.png',1180,76,(w,h)=>{plate(w,h,BO)});
both('button/slot_idle_background.png',414,309,(w,h)=>{g.fillStyle='rgba(14,13,18,.92)';g.fillRect(0,0,w,h);g.fillStyle='#34323b';g.fillRect(0,h-3,w,3)});both('button/slot_hover_background.png',414,309,(w,h)=>{g.fillStyle='rgba(40,38,46,.96)';g.fillRect(0,0,w,h);g.strokeStyle=BO;g.lineWidth=3;g.strokeRect(1.5,1.5,w-3,h-3)});
for(const n of['idle','hover','quick_idle','quick_hover'])both(`button/${n}_background.png`,24,24,()=>{});
const mark=(c,f)=>(w,h)=>{sun(w/2-2,h/2,13,c,f)};for(const k of['check','radio']){both(`button/${k}_foreground.png`,36,50,(w,h)=>oval(16,25,7,7,null,MU,3));both(`button/${k}_selected_foreground.png`,36,50,(w,h)=>sun(16,25,15,'#7fe3ea','#09080c'))}
for(const s of['idle','hover']){const hv=s=='hover';both(`slider/horizontal_${s}_bar.png`,525,38,(w,h)=>{g.fillStyle=hv?'#8a8792':MU;g.fillRect(0,h/2-2,w,4)});both(`slider/vertical_${s}_bar.png`,38,525,(w,h)=>{g.fillStyle=hv?'#8a8792':MU;g.fillRect(w/2-2,0,4,h)});for(const d of['horizontal','vertical'])both(`slider/${d}_${s}_thumb.png`,38,38,()=>sun(19,19,19,hv?'#7fe3ea':BO,'#09080c'));
 both(`scrollbar/horizontal_${s}_bar.png`,525,12,(w,h)=>{g.fillStyle='#24222a';g.fillRect(0,4,w,4)});both(`scrollbar/horizontal_${s}_thumb.png`,525,12,(w,h)=>{g.fillStyle=hv?'#7fe3ea':'#8a8792';g.fillRect(0,2,w,8)});both(`scrollbar/vertical_${s}_bar.png`,12,525,(w,h)=>{g.fillStyle='#24222a';g.fillRect(4,0,4,h)});both(`scrollbar/vertical_${s}_thumb.png`,12,525,(w,h)=>{g.fillStyle=hv?'#7fe3ea':'#8a8792';g.fillRect(2,0,8,h)})}
both('bar/left.png',525,38,(w,h)=>{g.fillStyle='#7fe3ea';g.fillRect(0,14,w,10)});both('bar/right.png',525,38,(w,h)=>{g.fillStyle='#34323b';g.fillRect(0,14,w,10)});both('bar/bottom.png',38,525,(w,h)=>{g.fillStyle='#7fe3ea';g.fillRect(14,0,10,h)});both('bar/top.png',38,525,(w,h)=>{g.fillStyle='#34323b';g.fillRect(14,0,10,h)});
both('frame.png',300,300,(w,h)=>{g.fillStyle='rgba(12,11,16,.97)';g.fillRect(0,0,w,h);g.strokeStyle='#8a8792';g.lineWidth=3;g.strokeRect(1.5,1.5,w-3,h-3)});
both('notify.png',600,54,(w,h)=>dfade(w,h,(u)=>1.3-u*1.4,INK,.95));both('skip.png',360,54,(w,h)=>dfade(w,h,(u)=>1.3-u*1.4,INK,.95));
both('overlay/confirm.png',1920,1080,(w,h)=>{g.fillStyle='rgba(5,4,8,.82)';g.fillRect(0,0,w,h)});both('overlay/game_menu.png',1920,1080,(w,h)=>{g.fillStyle='rgba(9,8,12,.72)';g.fillRect(420,0,w-420,h);g.fillStyle='rgba(6,5,9,.93)';g.fillRect(0,0,420,h)});both('overlay/main_menu.png',1920,1080,()=>{});
// Nền menu chính: đứa trẻ và cái bóng của nó
begin();const q=g.createRadialGradient(650,250,60,650,260,560);q.addColorStop(0,'#c9c5c2');q.addColorStop(.38,'#77747e');q.addColorStop(.75,'#1d1c23');q.addColorStop(1,'#08080b');g.fillStyle=q;g.fillRect(0,0,960,540);
for(let j=0;j<17;j++)for(let i=-1;i<17;i++){const x=i*64+(j%2)*32,y=j*27;g.fillStyle=`rgba(0,0,0,${rr(0,.22)})`;g.fillRect(x,y,63,26);g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=1.4;g.strokeRect(x,y,64,27)}const fl=g.createLinearGradient(0,440,0,540);fl.addColorStop(0,'#111015');fl.addColorStop(1,'#312f38');g.fillStyle=fl;g.fillRect(0,440,960,100);
const sh=document.createElement('canvas');sh.width=864;sh.height=1152;const s2=sh.getContext('2d');s2.drawImage(I.ken_wolf_full,0,0);s2.globalCompositeOperation='source-in';s2.fillStyle='#030305';s2.fillRect(0,0,864,1152);
g.globalAlpha=.96;g.drawImage(sh,425,-6,470,520);g.globalAlpha=1;const ex=425+334*470/864,ey=-6+132*520/1152;for(const[x,y]of[[ex,ey],[ex+30.5,ey-1]]){glow(x,y,26,[255,190,20],.8);oval(x,y,6,3.6,'#ffc21a')}
oval(655,506,74,8,'rgba(0,0,0,.6)');g.filter='saturate(0) contrast(1.1) brightness(1.15)';g.drawImage(I.ken_child_clean,555,268,184,245);g.filter='none';glow(560,372,44,CY,.9);oval(560,372,7,7,'#eaffff');oval(560,372,13,13,null,'rgba(127,227,234,.7)',1.5);
const lf=g.createLinearGradient(0,0,430,0);lf.addColorStop(0,'rgba(5,4,8,.96)');lf.addColorStop(.6,'rgba(5,4,8,.7)');lf.addColorStop(1,'rgba(5,4,8,0)');g.fillStyle=lf;g.fillRect(0,0,430,540);put('main_menu.png',dither(cv,{g:.95}));
begin();for(let j=0;j<20;j++)for(let i=-1;i<17;i++){const L=rr(14,34);g.fillStyle=rgb([L,L,L*1.15]);g.fillRect(i*64+(j%2)*32,j*27,63,26)}sun(700,270,230,'#050507','#24222a');vig(.6);put('game_menu.png',dither(cv,{g:.95}));
const wi=cvs(256,256,()=>{g.drawImage(I.black_sun_logo,0,0,256,256);glow(128,128,60,[110,235,245],1,'source-over')});put('window_icon.png',wi);
}
