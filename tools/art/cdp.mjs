// usage: node cdp.mjs page.html outdir  -> page calls window.out(name,dataURL); sets window.done
import {spawn} from 'child_process';import fs from 'fs';import path from 'path';import os from 'os';import {pathToFileURL} from 'url';
export async function run(html,onOut,args=[]){
 const prof=fs.mkdtempSync(path.join(os.tmpdir(),'edge-'));const port=9400+Math.floor(Math.random()*500);
 const p=spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',['--headless=new','--no-first-run','--remote-debugging-port='+port,'--user-data-dir='+prof,'--allow-file-access-from-files','--disable-extensions',...args,'about:blank'],{stdio:'ignore'});
 let t;for(let i=0;i<60;i++){try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type=='page');if(t)break}catch{}await new Promise(r=>setTimeout(r,200))}
 const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const pend={};
 const send=(m,pa={})=>new Promise(r=>{pend[++id]=r;ws.send(JSON.stringify({id,method:m,params:pa}))});
 const fin=new Promise(res=>{ws.onmessage=e=>{const d=JSON.parse(e.data);if(d.id){pend[d.id]?.(d);return}
  if(d.method=='Runtime.bindingCalled'){const o=JSON.parse(d.params.payload);if(o.done)res();else onOut(o.n,Buffer.from(o.d.split(',')[1],'base64'))}
  if(d.method=='Runtime.exceptionThrown'){console.log('EXC',d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text);res()}
  if(d.method=='Runtime.consoleAPICalled')console.log(...d.params.args.map(a=>a.value))}});
 await send('Runtime.enable');await send('Runtime.addBinding',{name:'_o'});await send('Page.enable');
 await send('Page.navigate',{url:pathToFileURL(html).href});
 const to=setTimeout(()=>{console.log('TIMEOUT');p.kill();process.exit(1)},110000);await fin;clearTimeout(to);await send('Browser.close');}
