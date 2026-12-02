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
