function $(s){return document.querySelector(s)}
function lsGet(k,d){try{var v=localStorage.getItem('dm_oyun_'+k);return v===null?d:JSON.parse(v)}catch(e){return d}}
function lsSet(k,v){try{localStorage.setItem('dm_oyun_'+k,JSON.stringify(v))}catch(e){}}
function fmt(s){s=Math.floor(s);var m=Math.floor(s/60),r=s%60;return m+':'+(r<10?'0':'')+r}
function rnd(n){return Math.floor(Math.random()*n)}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=rnd(i+1),t=a[i];a[i]=a[j];a[j]=t}return a}
// Yön tuşları sayfayı kaydırmasın; kaydırma hareketi (swipe) algılayıcı
function onSwipe(el,cb){var sx=0,sy=0,on=false;
  el.addEventListener('touchstart',function(e){var t=e.touches[0];sx=t.clientX;sy=t.clientY;on=true},{passive:true});
  el.addEventListener('touchmove',function(e){if(on)e.preventDefault()},{passive:false});
  el.addEventListener('touchend',function(e){if(!on)return;on=false;var t=e.changedTouches[0],dx=t.clientX-sx,dy=t.clientY-sy;
    if(Math.max(Math.abs(dx),Math.abs(dy))<24)return;
    if(Math.abs(dx)>Math.abs(dy))cb(dx>0?'r':'l');else cb(dy>0?'d':'u')},{passive:true})}
var KEYDIR={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r',w:'u',s:'d',a:'l',d:'r',W:'u',S:'d',A:'l',D:'r'};
// Mola hatırlatması: 15 dakika oynayınca nazik uyarı
(function(){var t0=Date.now(),shown=false;setInterval(function(){if(!shown&&Date.now()-t0>15*60*1000){shown=true;var d=document.createElement('div');d.id='mola';d.textContent='⏰ 15 dakikadır oynuyorsun. Gözlerini dinlendir, su iç; sonra derslere dön! 💧';document.body.insertBefore(d,document.body.firstChild)}},10000)})();
// Tam ekran: uygulama içindeki iframe'i tüm sayfaya genişletir (iPhone dahil her telefonda çalışır);
// tarayıcı destekliyorsa ayrıca gerçek tam ekran moduna da geçilir.
(function(){
  var fe=null;try{fe=window.frameElement}catch(e){}
  var de=document.documentElement,canFS=!!(de.requestFullscreen||de.webkitRequestFullscreen);
  if(!fe&&!canFS)return;
  var on=false,saved=[],btn=document.createElement('button');
  btn.id='fsb';btn.type='button';btn.textContent='⛶';btn.title='Tam ekran';btn.setAttribute('aria-label','Tam ekran');
  document.body.appendChild(btn);
  function put(el,props){var o={};for(var k in props){o[k]=el.style.getPropertyValue(k)+'|'+el.style.getPropertyPriority(k);el.style.setProperty(k,props[k],'important')}saved.push([el,o])}
  function fit(){if(on&&fe){try{fe.style.setProperty('height',window.parent.innerHeight+'px','important')}catch(e){}}}
  function enter(){
    on=true;
    if(fe){try{
      var P=window.parent,d=P.document,el=fe.parentElement;
      while(el&&el!==d.documentElement){put(el,{transform:'none',filter:'none','will-change':'auto',contain:'none',perspective:'none'});el=el.parentElement}
      put(d.documentElement,{overflow:'hidden'});put(d.body,{overflow:'hidden'});
      put(fe,{position:'fixed',top:'0',left:'0',width:'100vw',height:P.innerHeight+'px','max-width':'none','z-index':'2147483000',background:'#f6f8fc',border:'0'});
      P.addEventListener('resize',fit);P.addEventListener('orientationchange',fit);
    }catch(e){}}
    try{var rq=de.requestFullscreen||de.webkitRequestFullscreen,pr=rq&&rq.call(de);if(pr&&pr.catch)pr.catch(function(){})}catch(e){}
    document.body.classList.add('fs');btn.textContent='✕';btn.title='Tam ekrandan çık';btn.setAttribute('aria-label','Tam ekrandan çık');
    try{window.dispatchEvent(new Event('resize'))}catch(e){}
  }
  function exit(){
    on=false;
    try{window.parent.removeEventListener('resize',fit);window.parent.removeEventListener('orientationchange',fit)}catch(e){}
    saved.reverse().forEach(function(s){var el=s[0],o=s[1];for(var k in o){var p=o[k].split('|');el.style.removeProperty(k);if(p[0])el.style.setProperty(k,p[0],p[1]||'')}});saved=[];
    try{if(document.fullscreenElement||document.webkitFullscreenElement)(document.exitFullscreen||document.webkitExitFullscreen).call(document)}catch(e){}
    document.body.classList.remove('fs');btn.textContent='⛶';btn.title='Tam ekran';btn.setAttribute('aria-label','Tam ekran');
    try{window.dispatchEvent(new Event('resize'))}catch(e){}
  }
  btn.onclick=function(){on?exit():enter()};
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&on)exit()});
  window.__tamEkran={enter:enter,exit:exit,acik:function(){return on}};
})();
