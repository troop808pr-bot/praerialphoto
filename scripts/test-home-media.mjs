// Deterministic lifecycle tests against the actual controller in index.html.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(new URL('../index.html',import.meta.url),'utf8');
const controller=html.split('// BEGIN HOME MEDIA LIFECYCLE — RELM')[1].split('// END HOME MEDIA LIFECYCLE — RELM')[0];
function target(){const listeners=new Map();return {
 addEventListener(name,f){if(!listeners.has(name))listeners.set(name,new Set());listeners.get(name).add(f)},
 removeEventListener(name,f){listeners.get(name)?.delete(f)},
 emit(name){for(const f of listeners.get(name)||[])f({type:name})}
}}
function makeVideo(i){
 const attrs=new Map(),sourceAttrs=new Map();
 if(i===0)attrs.set('poster','hero.webp');
 const source={dataset:{prapVideoSrc:i?'reel'+i+'.mp4':'desktop.mp4',prapMobileSrc:i?undefined:'mobile.mp4'},
 hasAttribute:k=>sourceAttrs.has(k),getAttribute:k=>sourceAttrs.get(k),setAttribute:(k,v)=>sourceAttrs.set(k,v),removeAttribute:k=>sourceAttrs.delete(k)};
 return {source,paused:true,loads:0,plays:0,pauses:0,preload:'none',top:i?4000:0,height:800,
 dataset:{prapPoster:'video'+i+'.webp'},querySelector:()=>source,hasAttribute:k=>attrs.has(k),setAttribute:(k,v)=>attrs.set(k,v),
 getBoundingClientRect(){return {top:this.top,bottom:this.top+this.height,left:0,right:1000,width:1000,height:this.height}},
 load(){this.loads++;this.paused=true},pause(){this.pauses++;this.paused=true},
 play(){this.plays++;if(this.reject)return Promise.reject({name:'NotAllowedError'});this.paused=false;return Promise.resolve()}
 }
}
async function scenario({mobile=false,reduced=false,saveData=false,hasIO=true}={}){
 const videos=Array.from({length:4},(_,i)=>makeVideo(i));
 const home={hidden:false,querySelectorAll:()=>videos};const window=target(),document={...target(),hidden:false};
 const mq={...target(),matches:reduced,addListener(f){this.addEventListener('change',f)}};
 const mobileMq={...target(),matches:mobile};const connection={...target(),saveData};
 const frames=new Map();let id=0;
 class IO{constructor(fn){this.fn=fn}observe(){}disconnect(){}}
 if(hasIO)window.IntersectionObserver=IO;
 const context={window,document,navigator:{connection},home,innerWidth:1200,innerHeight:900,IntersectionObserver:IO,
 matchMedia:q=>q.includes('prefers')?mq:mobileMq,requestAnimationFrame:f=>{frames.set(++id,f);return id},cancelAnimationFrame:i=>frames.delete(i)};
 vm.createContext(context);vm.runInContext(controller+'\n globalThis.api={switchHomeVideos,scheduleHomeMedia};',context);
 const api=context.api;
 const flush=async()=>{for(const [i,f] of [...frames]){frames.delete(i);f()}await Promise.resolve();await Promise.resolve()};
 const src=v=>v.source.getAttribute('src');const active=()=>videos.filter(v=>src(v));
 api.switchHomeVideos(true);await flush();
 if(reduced||saveData){
    assert.equal(active().length,0);assert(videos[0].hasAttribute('poster'));return;
 }
 assert.equal(active().length,1);assert.equal(src(videos[0]),mobile?'mobile.mp4':'desktop.mp4');
 assert.equal(videos[0].paused,false);assert.equal(videos.slice(1).reduce((a,v)=>a+v.loads,0),0);
 api.scheduleHomeMedia();await flush();assert.equal(videos[0].loads,1);assert.equal(videos[0].plays,1);
 // Near but not visible: poster only, hero fully off-screen releases.
 videos[0].top=-1200;videos[1].top=970;window.emit('scroll');await flush();
 assert.equal(active().length,0);assert(videos[1].hasAttribute('poster'));assert(videos[0].paused);
 videos[1].top=100;window.emit('scroll');await flush();assert.equal(active().length,1);assert.equal(src(videos[1]),'reel1.mp4');assert(!videos[1].paused);
 videos[1].top=950;window.emit('scroll');await flush();assert(videos[1].paused);
 videos[1].top=100;window.emit('scroll');await flush();assert(!videos[1].paused);
 document.hidden=true;document.emit('visibilitychange');await flush();assert.equal(active().length,0);
 document.hidden=false;document.emit('visibilitychange');await flush();assert.equal(active().length,1);
 window.emit('pagehide');await flush();assert.equal(active().length,0);
 window.emit('pageshow');await flush();assert.equal(active().length,1);
 mq.matches=true;mq.emit('change');await flush();assert.equal(active().length,0);
 mq.matches=false;mq.emit('change');await flush();assert.equal(active().length,1);
 connection.saveData=true;connection.emit('change');await flush();assert.equal(active().length,0);
 connection.saveData=false;connection.emit('change');await flush();assert.equal(active().length,1);
 home.hidden=true;api.switchHomeVideos(false);await flush();assert.equal(active().length,0);
 home.hidden=false;videos[0].top=0;videos[1].top=4000;videos[0].reject=true;api.switchHomeVideos(true);await flush();
 const attempts=videos[0].plays;api.scheduleHomeMedia();await flush();assert.equal(videos[0].plays,attempts);
 assert(videos[0].hasAttribute('poster'));
}
await scenario();await scenario({mobile:true});await scenario({reduced:true});await scenario({saveData:true});await scenario({hasIO:false});
console.log('PASS: desktop/mobile; first-load only hero; posters; visibility; scroll; route unload; pagehide; reduced motion; data saver; blocked autoplay; fallback');
