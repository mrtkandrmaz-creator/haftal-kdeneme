function $(s){return document.querySelector(s)}
function lsGet(k,d){try{var v=localStorage.getItem('dm_oyun_'+k);return v===null?d:JSON.parse(v)}catch(e){return d}}
function lsSet(k,v){try{localStorage.setItem('dm_oyun_'+k,JSON.stringify(v))}catch(e){}}
function fmt(s){s=Math.floor(s);var m=Math.floor(s/60),r=s%60;return m+':'+(r<10?'0':'')+r}
function rnd(n){return Math.floor(Math.random()*n)}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=rnd(i+1),t=a[i];a[i]=a[j];a[j]=t}return a}
// Yanlışlıkla basılmasın: oyun sürerken (activeFn doğruysa) ilk dokunuş onay ister, 3 sn içinde ikinci dokunuş işlemi yapar
function guardTap(btn,activeFn,label){var orig=btn.onclick,t=null,txt=btn.textContent;
  btn.onclick=function(e){
    if(!activeFn()){if(t){clearTimeout(t);t=null;btn.textContent=txt;btn.classList.remove('warn')}orig.call(btn,e);return}
    if(t){clearTimeout(t);t=null;btn.textContent=txt;btn.classList.remove('warn');orig.call(btn,e);return}
    txt=btn.textContent;btn.textContent=label||'Emin misin? Tekrar dokun';btn.classList.add('warn');
    t=setTimeout(function(){t=null;btn.textContent=txt;btn.classList.remove('warn')},3000)}}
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
// Tam ekran. Streamlit içinde (iframe) tam ekranı sayfanın kendisi yönetir (__TAM işareti: başlık ve yan menü gizlenir, oyun ekran yüksekliğine uzar).
// Yalnız bağımsız açıldığında (ör. yeni sekme) tarayıcının gerçek tam ekran modu düğmesi gösterilir.
(function(){
  var fe=null;try{fe=window.frameElement}catch(e){}
  if(window.__TAM){document.body.classList.add('fs');return}
  var de=document.documentElement,rq=de.requestFullscreen||de.webkitRequestFullscreen;
  if(fe||!rq)return;
  var btn=document.createElement('button');btn.id='fsb';btn.type='button';btn.textContent='⛶';btn.title='Tam ekran';btn.setAttribute('aria-label','Tam ekran');document.body.appendChild(btn);
  btn.onclick=function(){var el=document.fullscreenElement||document.webkitFullscreenElement;
    try{if(el){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}else{var pr=rq.call(de);if(pr&&pr.catch)pr.catch(function(){})}}catch(e){}};
  document.addEventListener('fullscreenchange',function(){btn.textContent=document.fullscreenElement?'✕':'⛶'});
})();

// Tam ekran modunda tahta (data-board) boş yüksekliğe sığacak şekilde boyutlanır; kalan boşluk içerik arasında dağıtılır (CSS: space-evenly).
(function(){
  function fit(){
    var b=document.querySelector('[data-board]'),wrap=document.querySelector('.wrap');
    if(!b||!wrap||!document.body.classList.contains('fs'))return;
    var cs=getComputedStyle(document.body),padV=parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom),others=0,old=b.getBoundingClientRect().width;
    [].forEach.call(wrap.children,function(c){if(c===b)return;var r=c.getBoundingClientRect();if(r.height>0){var m=getComputedStyle(c);others+=r.height+(parseFloat(m.marginTop)||0)+(parseFloat(m.marginBottom)||0)}});
    var bm=getComputedStyle(b),bmar=(parseFloat(bm.marginTop)||0)+(parseFloat(bm.marginBottom)||0);
    b.style.maxWidth='none';
    var avail=innerHeight-padV-others-bmar-8;
    if(window.__fillCards)window.__fillCards(avail);
    var r=b.getBoundingClientRect();
    if(r.height>avail&&avail>120)b.style.maxWidth=Math.floor(r.width*avail/r.height)+'px';
    var nw=b.getBoundingClientRect().width;
    if(Math.abs(nw-old)>1){try{window.dispatchEvent(new Event('resize'))}catch(e){}}
  }
  window.__fitBoard=fit;
  window.addEventListener('resize',function(){setTimeout(fit,30)});
  window.addEventListener('orientationchange',function(){setTimeout(fit,200)});
  setInterval(fit,500);setTimeout(fit,60);
})();
