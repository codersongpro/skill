'use strict';
/* Offline cinematic player, with hardware presentation remote support. */
const order=window.CINEMATIC_CHAPTERS;
const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
const pad=n=>String(n+1).padStart(2,'0');
const commandByKey=key=>({PageDown:'next',ArrowRight:'next',ArrowDown:'next',' ':'next',Enter:'next',PageUp:'prev',ArrowLeft:'prev',ArrowUp:'prev',Home:'first',End:'last',r:'replay',R:'replay',p:'pause',P:'pause',f:'full',F:'full',F5:'full',b:'black',B:'black','.':'black',g:'grid',G:'grid',n:'presenter',N:'presenter',m:'sound',M:'sound'})[key];
const $=id=>document.getElementById(id),video=$('video'),bgm=$('bgm'),hold=$('hold'),outgoing=$('outgoing'),light=$('light'),stage=$('stage'),controls=$('controls'),status=$('status'),panel=$('panel');
const app={index:0,busy:false,blank:false,first:true,paused:false,started:Date.now(),speaker:null,transitionID:0,hideTimer:null,soundEnabled:false};
const durations=order.map(c=>c.duration||6);
function setStatus(message){status.textContent=message||'';status.hidden=!message;}
function notifyPresenter(){const p=app.speaker;if(p&&!p.closed){try{p.postMessage({kind:'cinematic-state',index:app.index,elapsed:Math.round((Date.now()-app.started)/1000),playing:!video.paused&&!video.ended,blank:app.blank},'*')}catch{}}}
function wake(){controls.classList.remove('quiet');clearTimeout(app.hideTimer);app.hideTimer=setTimeout(()=>{if(!panel.open&&!app.blank)controls.classList.add('quiet')},2600)}
function update(){const i=app.index;$('counter').textContent=`${pad(i)} / ${order.length}`;$('chapterTitle').textContent=order[i].title;$('prev').disabled=i===0;$('next').disabled=i===order.length-1;$('pause').textContent='일시정지';$('progress').style.width='0%';document.querySelectorAll('.chapter').forEach((b,j)=>b.classList.toggle('active',i===j));notifyPresenter();}
const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
function mediaReady(v,ms=4500){if(v.readyState>=2)return Promise.resolve();return new Promise((resolve,reject)=>{let timer;const clean=()=>{clearTimeout(timer);v.removeEventListener('loadeddata',ok);v.removeEventListener('error',bad)};const ok=()=>{clean();resolve()};const bad=()=>{clean();reject(new Error('video load error'))};timer=setTimeout(bad,ms);v.addEventListener('loadeddata',ok,{once:true});v.addEventListener('error',bad,{once:true})})}
async function show(n,{transition=true,force=false}={}){
  if(n<0||n>=order.length||app.busy||(!force&&n===app.index&&!app.first))return;
  const previous=app.index,first=app.first;app.first=false;app.busy=true;const id=++app.transitionID;wake();setStatus('');app.blank=false;stage.classList.remove('blank');video.pause();
  if(!first&&transition){outgoing.getAnimations?.().forEach(a=>a.cancel());light.getAnimations?.().forEach(a=>a.cancel());outgoing.src=`stills/${pad(previous)}.png`;outgoing.className='outgoing shown';outgoing.style.opacity='1';}
  app.index=n;video.loop=order[n].loop===true;setBgm();syncAudio();update();hold.classList.remove('visible');hold.src=`stills/${pad(n)}.png`;video.poster=hold.src;video.src=`videos/${pad(n)}.mp4`;video.load();
  try{await mediaReady(video);if(id!==app.transitionID)return;await video.play();setStatus('');}
  catch{setStatus('영상 재생 준비: 화면 클릭 또는 P로 재생');hold.classList.add('visible');}
  if(!first&&transition){
    const direction=n>previous?1:-1;const kind=n%4;
    outgoing.animate([{opacity:1,transform:'scale(1)',filter:'brightness(1)'},{opacity:.98,offset:.24,filter:'brightness(.72)'},{opacity:0,transform:kind===1?`scale(1.055) translateX(${-direction*1.8}%)`:'scale(1.025)',filter:'brightness(.45) blur(2px)'}],{duration:580,easing:'cubic-bezier(.3,.05,.2,1)',fill:'forwards'});
    light.className=`light sweep-${kind}`;light.animate([{opacity:0,transform:`translateX(${-100*direction}%) skewX(-16deg)`},{opacity:.45,offset:.35},{opacity:0,transform:`translateX(${100*direction}%) skewX(-16deg)`}],{duration:510,easing:'ease-in-out',fill:'forwards'});
    await wait(590);outgoing.className='outgoing';outgoing.style.opacity='0';light.className='light';
  }
  app.busy=false;notifyPresenter();wake();
}
function replay(){if(app.busy)return;setStatus('');app.blank=false;stage.classList.remove('blank');hold.classList.remove('visible');video.currentTime=0;if(hasBgm())bgm.currentTime=0;video.play().catch(()=>setStatus('화면 클릭 또는 P로 재생'));wake();}
function pause(){if(app.busy)return;if(video.ended){replay();return;}if(video.paused){hold.classList.remove('visible');video.play().catch(()=>setStatus('재생하려면 화면을 클릭하세요.'));}else{video.pause();$('pause').textContent='재생';}notifyPresenter();wake();}
function full(){if(document.fullscreenElement)document.exitFullscreen?.();else document.documentElement.requestFullscreen?.().catch(()=>{});wake();}
function black(){app.blank=!app.blank;stage.classList.toggle('blank',app.blank);if(app.blank)video.pause();notifyPresenter();wake();}
function grid(){if(panel.open){panel.close();wake();return;}video.pause();panel.showModal();wake();}
function present(){if(app.speaker&&!app.speaker.closed){app.speaker.focus();notifyPresenter();return;}app.speaker=window.open('presenter.html','cinematic-presenter','width=1100,height=820,resizable=yes,scrollbars=yes');if(!app.speaker)setStatus('발표자 창 팝업을 허용해 주세요.');else{setStatus('');setTimeout(notifyPresenter,450)}}
function hasBgm(){return Boolean(order[app.index].bgm);}
function setBgm(){bgm.pause();bgm.loop=true;if(hasBgm()){bgm.src=order[app.index].bgm;bgm.load();}else{bgm.src='';}}
function syncAudio(){video.muted=!app.soundEnabled||hasBgm();bgm.muted=!app.soundEnabled;const a=$('audioStart');if(a)a.hidden=!(order[app.index].audioPrompt===true&&!app.soundEnabled);const b=$('sound');if(b)b.textContent=app.soundEnabled?'음소거':'소리 켜기';}
function playBgm(){if(hasBgm()&&!video.paused&&!app.blank&&app.soundEnabled&&bgm.paused){bgm.play().catch(()=>{});}}
function sound(){app.soundEnabled=!app.soundEnabled;syncAudio();if(!app.soundEnabled)bgm.pause();else if(hasBgm()){if(video.paused&&!video.ended)video.play().catch(()=>{});else playBgm();}else if(video.paused&&!video.ended)video.play().catch(()=>{});wake()}
function command(c){if(panel.open&&c==='grid'){panel.close();return;}if(panel.open&&c!=='full'){panel.close();}if(app.blank&&['next','prev','pause','replay'].includes(c)){app.blank=false;stage.classList.remove('blank');}switch(c){case'next':show(app.index+1);break;case'prev':show(app.index-1);break;case'first':show(0);break;case'last':show(order.length-1);break;case'replay':replay();break;case'pause':pause();break;case'full':full();break;case'grid':grid();break;case'black':black();break;case'presenter':present();break;case'sound':sound();break;}wake()}
video.addEventListener('ended',()=>{hold.classList.add('visible');$('pause').textContent='다시 재생';$('progress').style.width='100%';bgm.pause();notifyPresenter();wake()});
video.addEventListener('playing',()=>{hold.classList.remove('visible');$('pause').textContent='일시정지';setStatus('');playBgm();notifyPresenter()});video.addEventListener('pause',()=>{bgm.pause();notifyPresenter()});
video.addEventListener('timeupdate',()=>{if(video.duration)$('progress').style.width=`${100*video.currentTime/video.duration}%`});
video.addEventListener('error',()=>{setStatus('영상 파일을 열 수 없습니다. 전체 ZIP을 압축 해제했는지 확인하세요.');hold.classList.add('visible');app.busy=false;});
for(let i=0;i<order.length;i++){const b=document.createElement('button');b.className='chapter';const im=document.createElement("img");im.src=`stills/${pad(i)}.png`;im.alt="";const sp=document.createElement("span"),bold=document.createElement("b");bold.textContent=pad(i);sp.appendChild(bold);sp.appendChild(document.createTextNode(" "+order[i].title));b.appendChild(im);b.appendChild(sp);b.onclick=()=>{panel.close();show(i,{force:i===app.index})};$('gridItems').appendChild(b)}
for(const b of document.querySelectorAll('[data-command]'))b.addEventListener('click',()=>command(b.dataset.command));$('closePanel').onclick=()=>panel.close();
stage.addEventListener('click',()=>{if(order[app.index].audioPrompt===true&&!app.soundEnabled){sound();return;}if(status.hidden)command('next');else pause()});
$('audioStart')?.addEventListener('click',e=>{e.stopPropagation();sound()});
document.addEventListener('mousemove',wake);document.addEventListener('touchstart',wake,{passive:true});
document.addEventListener('keydown',e=>{if(e.repeat||e.altKey||e.ctrlKey||e.metaKey)return;const c=commandByKey(e.key);if(!c)return;e.preventDefault();command(c)});
window.addEventListener('message',e=>{if(e.source!==app.speaker)return;const data=e.data;if(data?.kind==='cinematic-request-state')notifyPresenter();if(data?.kind==='cinematic-command'&&['next','prev','replay','pause','black','first','last'].includes(data.command))command(data.command)});
setInterval(notifyPresenter,1000);show(0,{transition:false,force:true});
