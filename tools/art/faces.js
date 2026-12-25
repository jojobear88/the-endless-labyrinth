// Cắt 7 spritesheet biểu cảm và ghép khuôn mặt lên thân nhân vật.
const C4=[0,216,432,648,864],CF=[0,219,432,643,864],C3=[0,288,576,864];
const SHEET={
 child:{x:C4,y:[[88,318],[440,672],[790,1024]],e:'neutral smile surprised confused sad crying scared anxious determined angry uncanny wild'},
 cop:{x:C4,y:[[28,318],[412,702],[796,1086]],e:'neutral smile surprised confused sad pained shocked anxious determined angry uncanny feral'},
 tortured:{x:C3,y:[[16,250],[304,539],[592,827],[880,1115]],e:'neutral sad pained shocked scared growl angry fierce enraged weary uncanny mutating'},
 wolf:{x:C4,y:[[34,304],[418,679],[796,1059]],e:'neutral smile surprised confused sad pained horrified growl determined roar uncanny feral'},
 flint:{x:CF,y:[[76,341],[440,705],[804,1069]],e:'neutral smile surprised confused sad crying scared anxious determined angry blush uncanny'},
 prisoner:{x:CF,y:[[76,341],[440,705],[804,1069]],e:'neutral sad crying surprised pained horrified scared anxious determined angry weary uncanny'},
 flint_monster:{x:C4,y:[[36,319],[417,700],[798,1081]],e:'neutral smile surprised confused sad pained horrified growl determined roar uncanny feral'}};
for(const k in SHEET)SHEET[k].e=SHEET[k].e.split(' ');
const mkc=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const cell=(im,k,e)=>{const s=SHEET[k],i=s.e.indexOf(e),n=s.x.length-1,x=s.x[i%n],w=s.x[i%n+1]-x,[y0,y1]=s.y[i/n|0],c=mkc(w,y1-y0);c.getContext('2d').drawImage(im,x,y0,w,y1-y0,0,0,w,y1-y0);return c};
// Vị trí khớp (dò bằng tương quan ảnh): [thân, sheet, tỉ lệ, x, y, đường cắt ở cổ theo toạ độ (x-40, y-20)]
const FIT={
 child:['ken_child_clean','child',1.014,315,85,[[-60,185],[88,190],[100,200],[122,226],[145,227],[172,210],[190,197],[330,190]]],
 cop:['ken_cop','cop',.862,327,33,[[-60,190],[50,196],[95,216],[150,202],[200,172],[216,150],[330,150]]],
 tort:['ken_tortured','tortured',.968,273,57,[[-60,180],[60,186],[100,206],[150,216],[195,200],[235,168],[330,150]]],
 wolf:['ken_wolf_full','wolf',1.088,251,7,[[62,-60],[62,105],[80,130],[85,175],[105,215],[150,232],[190,215],[225,185],[245,150],[262,120],[262,-60]]],
 mon:['flint_monster','flint_monster',1.126,226,51,[[46,-60],[46,140],[76,160],[84,190],[104,222],[122,262],[140,284],[166,284],[190,262],[214,238],[240,214],[252,190],[262,165],[262,92],[284,78],[284,-60]]],
 flint:['flint','flint',1.09,308,67,[[-60,202],[75,206],[95,225],[125,240],[150,226],[175,206],[330,202]]],
 pris:['flint_prisoner','prisoner',1.069,309,70,[[-60,205],[70,208],[88,220],[122,238],[150,228],[172,208],[330,205]]],
 soul:['flint_spirit','flint',1.086,300,67,[[-60,205],[85,205],[105,216],[130,223],[155,216],[172,205],[330,205]]]};
const putFace=(body,sheet,key,e)=>{const [,k,s,x,y,pl]=FIT[key],ox=x-40,oy=Math.max(0,y-20),c=cell(sheet,k,e);
 const m=mkc(864,1152),h=m.getContext('2d');h.filter='blur(3px)';h.beginPath();if(key!='wolf'&&key!='mon'){h.moveTo(-200,-200);for(const[a,b]of pl)h.lineTo(a==-60?-200:a==330?1100:a+ox,b+oy);h.lineTo(1100,-200)}else for(const[a,b]of pl)h.lineTo(a+ox,b+oy);h.fill();
 const H=mkc(864,1152),q=H.getContext('2d');q.imageSmoothingQuality='high';
 if(key=='soul'){q.shadowColor='#8ff4ff';q.shadowBlur=22}q.drawImage(c,x,y,c.width*s,c.height*s);q.shadowBlur=0;
 if(key=='soul'){q.globalCompositeOperation='source-atop';q.fillStyle='rgba(190,252,255,.17)';q.fillRect(0,0,864,1152)}
 q.globalCompositeOperation='destination-in';q.drawImage(m,0,0);
 const r=mkc(864,1152),g=r.getContext('2d');g.drawImage(body,0,0);g.globalCompositeOperation='destination-out';g.drawImage(m,0,0);g.globalCompositeOperation='lighter';g.drawImage(H,0,0);return r};
// Giữ lại màu của mắt (lục -> vàng khi biến đổi), mắt dại và mạch máu tím khi chuyển sang đơn sắc.
const tint=(f,gold)=>{const c=mkc(864,1152),h=c.getContext('2d',{willReadFrequently:true});h.drawImage(f,0,0,864,370,0,0,864,370);const d=h.getImageData(0,0,864,370),a=d.data;
 for(let i=0;i<a.length;i+=4){const r=a[i],G=a[i+1],b=a[i+2],m=Math.max(r,G,b);let k=0;if(m>70){if(G>r*1.12&&G>b*1.12)k=gold?1:0;else if(G>r*.86&&r>=G*.88&&G>b*1.7&&m>120)k=1;else if(b>G*1.28&&r>G*1.05&&b>70)k=2}
  if(!k){a[i+3]=0;continue}const v=Math.min(1,.45+m/300);if(k==1){a[i]=255*v;a[i+1]=194*v;a[i+2]=26*v}else{a[i]=150;a[i+1]=60;a[i+2]=225}}
 h.clearRect(0,0,864,1152);h.putImageData(d,0,0);return c};
const FULL=async I=>{const map={cop:'cop',tort:'tortured',wolf:'wolf',mon:'flint_monster',flint:'flint',pris:'prisoner',soul:'flint'};
 for(const k in map)if(!FACE||FACE==k)for(const e of SHEET[map[k]].e)out('chara/expr/'+k+'_'+e+'.webp',putFace(I[FIT[k][0]],I['s_'+map[k]],k,e),'image/webp',.9)};
