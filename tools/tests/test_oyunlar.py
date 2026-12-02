"""Oyun Köşesi: games/ dosyaları eksiksiz okunur, ortak CSS/JS yerleşir, sayfa tanımlıdır; (Playwright varsa) her oyun tarayıcıda hatasız açılır ve temel kuralları doğru çalışır."""
import os, re, sys, types
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APP = open(os.path.join(_ROOT, "app.py"), encoding="utf-8").read()

# 1) uygulama kablolaması
for needle in ["MODULES['ui/oyun']", "'ui/oyun'", "oyun as oyun_ui", '"oyun": oyun_ui.home', '("oyun", "pink"', 'key="nv_oyun"']:
    assert needle in APP, "app.py'de eksik: " + needle

# 2) modülü sahte streamlit ile yükle; her oyun okunabilsin
src = re.search(r"MODULES\['ui/oyun'\] = r'''(.*?)\n'''\n", APP, re.S).group(1)
fake = types.ModuleType("streamlit")
fake.components = types.ModuleType("streamlit.components")
fake.components.v1 = types.ModuleType("streamlit.components.v1")
fake.components.v1.html = lambda *a, **k: None
for n, m in (("streamlit", fake), ("streamlit.components", fake.components), ("streamlit.components.v1", fake.components.v1)):
    sys.modules[n] = m
pkg = types.ModuleType("ui"); pkg.__path__ = []; sys.modules["ui"] = pkg
stt = types.ModuleType("ui.state"); stt.nav = lambda *a, **k: None; sys.modules["ui.state"] = stt; pkg.state = stt
mod = types.ModuleType("ui.oyun"); mod.__package__ = "ui"; mod.__file__ = os.path.join(_ROOT, "ui", "oyun.py")
exec(compile(src, mod.__file__, "exec"), mod.__dict__)
assert len(mod._GAMES) == 6, "6 oyun olmalı"
for gid, emoji, title, desc, h, renk in mod._GAMES:
    html = mod._read(gid)
    assert "/*ORTAK_" not in html, gid + ": ortak parça yerleşmedi"
    assert "function lsGet" in html and "<canvas" in html or gid in ("sudoku", "2048", "hafiza"), gid
    assert html.count("<script>") == html.count("</script>") and "</html>" in html, gid + ": bozuk HTML"
    assert 600 <= h <= 1000, gid + ": yükseklik"
    assert re.search(r"https?://", html) is None, gid + ": dış bağlantı olmamalı (çevrimdışı çalışır)"

# 2b) sayfa davranışı (sahte streamlit): kart menüsü, oyun görünümü ve tam ekran modu
class _Ctx:
    def __enter__(self): return self
    def __exit__(self, *a): return False
class _St:
    def __init__(self, state):
        self.session_state = dict(state); self.calls = []
    def __getattr__(self, n):
        def f(*a, **k):
            self.calls.append((n, a, k))
            if n == "columns": return [_Ctx() for _ in range(a[0] if isinstance(a[0], int) else len(a[0]))]
            if n == "container": return _Ctx()
        return f
def _calc(state):
    s = _St(state); mod.st = s
    comp = []; mod.components.html = lambda h, **k: comp.append((h, k))
    mod.home(); return s, comp
def _keys(s): return [c[2].get("key") for c in s.calls if c[0] == "button"]
# menü: 6 kart, hepsinin "Oyna" düğmesi var, oyun penceresi yok
s0, c0 = _calc({})
assert len(c0) == 0, "menüde oyun penceresi olmamalı"
for g in mod._GAMES:
    assert "oyun_play_" + g[0] in _keys(s0), "kartta Oyna düğmesi yok: " + g[0]
assert sum(1 for c in s0.calls if c[0] == "container") == 6, "6 kart olmalı"
html_cards = " ".join(c[1][0] for c in s0.calls if c[0] == "markdown" and "oyun-t" in c[1][0])
for g in mod._GAMES:
    assert g[2] in html_cards and g[3] in html_cards, "kart metni eksik: " + g[0]
# kart düğmesine basınca oyun seçilir; geçersiz kimlik menüye döner
mod._oyun_sec("platform"); assert mod.st.session_state["oyun_cur"] == "platform" and mod.st.session_state["oyun_tam"] is False
s1, c1 = _calc({"oyun_cur": "2048"})
assert "oyun_full" in _keys(s1) and "oyun_menu" in _keys(s1), "oyun görünümünde Tam ekran ve Oyunlar düğmesi olmalı"
assert len(c1) == 1 and "function slideRow" in c1[0][0] and "window.__TAM=true" not in c1[0][0]
s3, c3 = _calc({"oyun_cur": "yok"}); assert len(c3) == 0, "geçersiz oyun menüye dönmeli"
s2, c2 = _calc({"oyun_tam": True, "oyun_cur": "2048"})
css = [c for c in s2.calls if c[0] == "markdown"][0][1][0]
for need in ("stSidebar", "stHeader", "iframe[srcdoc]", "100dvh", "st-key-oyun_exit"):
    assert need in css, "tam ekran CSS'inde eksik: " + need
assert "oyun_exit" in _keys(s2) and len(c2) == 1
assert "window.__TAM=true" in c2[0][0] and "function slideRow" in c2[0][0], "seçili oyun (2048) tam ekranda yüklenmeli"
s4, c4 = _calc({"oyun_tam": True}); assert len(c4) == 0, "oyun seçili değilse tam ekran açılmamalı"
mod._tam_ayarla(False); assert mod.st.session_state["oyun_tam"] is False

# 3) tarayıcı testi (Playwright yoksa atlanır)
try:
    from playwright.sync_api import sync_playwright
except Exception:
    print("playwright yok: tarayıcı testi atlandı"); sys.exit(0)
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        print("chromium yok: tarayıcı testi atlandı"); sys.exit(0)
    errs = []
    def new(name):
        pg = b.new_page(viewport={"width": 420, "height": 900})
        pg.on("pageerror", lambda e: errs.append(name + ": " + str(e)))
        pg.on("console", lambda m: m.type == "error" and errs.append(name + ": " + m.text))
        pg.set_content(mod._read(name)); return pg
    # Sudoku: her seviyede benzersiz çözüm, tam çözüm kazandırır
    pg = new("sudoku")
    for lv, given in (("k4", 8), ("k6", 18), ("k9e", 40), ("k9h", 27)):
        pg.select_option("#lv", lv)
        r = pg.evaluate("()=>({n:solve(Int8Array.from(cur),2,false),g:giv.filter(Boolean).length})")
        assert r["n"] == 1, f"sudoku {lv}: benzersiz çözüm değil {r}"
        assert r["g"] <= given + 1, f"sudoku {lv}: ipucu sayısı {r}"
    pg.select_option("#lv", "k4"); pg.evaluate("()=>{for(var i=0;i<cur.length;i++){if(!giv[i]){sel=i;place(sol[i])}}}")
    assert "Tebrikler" in pg.inner_text("#ms"), "sudoku kazanma"
    # 2048 kaydırma kuralları
    pg = new("2048")
    got = pg.evaluate("()=>[slideRow([2,2,2,2]),slideRow([2,2,4,0]),slideRow([4,2,2,0]),slideRow([2,4,8,16])].map(x=>x.row.join(',')+'|'+x.gained)")
    assert got == ["4,4,0,0|8", "4,4,0,0|4", "4,4,0,0|4", "2,4,8,16|0"], got
    # Hafıza: işlem kartları gerçekten doğru çarpım, eşleşince biter
    pg = new("hafiza")
    assert pg.evaluate("""()=>{var m={};document.querySelectorAll('.k').forEach(k=>{(m[k.dataset.id]=m[k.dataset.id]||[]).push(k.querySelector('.fa').textContent)});
        return Object.values(m).every(p=>{var e=p.find(x=>x.includes('×')),r=p.find(x=>!x.includes('×')),q=e.split(' × ');return +q[0]*+q[1]===+r})}""")
    pg.select_option("#md", "kt")
    assert pg.evaluate("""()=>{var m={};document.querySelectorAll('.k').forEach(k=>{(m[k.dataset.id]=m[k.dataset.id]||[]).push(k.querySelector('.fa').textContent)});
        return Object.values(m).every(p=>{var f=p.find(x=>x.includes('/')),d=p.find(x=>!x.includes('/')),q=f.split('/');return Math.abs(+q[0]/+q[1]-parseFloat(d.replace(',','.')))<1e-9})}"""), "kesir-ondalık eşleşmesi yanlış"
    # Yılan: yeme, duvar, kendine çarpma
    pg = new("yilan")
    r = pg.evaluate("""()=>{startGame();clearInterval(timer);var o={};
      snake=[[10,10],[9,10],[8,10]];dir='r';ndir='r';apple=[11,10];tick();o.yedi=score===10&&snake.length===4;
      over=false;running=true;wrap=false;snake=[[19,5],[18,5],[17,5]];dir='r';ndir='r';apple=[0,0];tick();o.duvar=over;
      over=false;running=true;wrap=false;snake=[[5,5],[4,5],[4,4],[5,4],[6,4],[6,5],[6,6]];dir='r';ndir='r';tick();o.kendine=over;return o}""")
    assert r == {"yedi": True, "duvar": True, "kendine": True}, r
    # Labirent: 25 rastgele labirent tamamen bağlı ve çıkmaz sokaksız; güç topu / çarpışma
    pg = new("labirent")
    r = pg.evaluate("""()=>{var bad=0,dead=0;for(var k=0;k<25;k++){M=genMaze();var seen={'9,13':1},q=[[9,13]],n=0;
      for(var y=0;y<H;y++)for(var x=0;x<W;x++)if(M[y][x]===0)n++;
      while(q.length){var c=q.pop();[[1,0],[-1,0],[0,1],[0,-1]].forEach(function(d){var a=c[0]+d[0],b=c[1]+d[1];if(open(a,b)&&!seen[a+','+b]){seen[a+','+b]=1;q.push([a,b])}})}
      if(Object.keys(seen).length!==n)bad++;
      for(var y=1;y<H-1;y++)for(var x=1;x<W-1;x++){if(M[y][x]!==0)continue;var nb=0;[[1,0],[-1,0],[0,1],[0,-1]].forEach(function(d){if(open(x+d[0],y+d[1]))nb++});if(nb<=1)dead++}}
      var o={bagsiz:bad,cikmaz:dead};
      lives=3;level=1;over=false;running=true;newLevel();pauseT=0;fright=0;var g=Gs[0];g.delay=0;g.x=P.x;g.y=P.y;g.dx=0;g.dy=0;g.t=0;collide();o.canAzaldi=lives===2;
      lives=3;over=false;running=true;newLevel();pauseT=0;fright=5;g=Gs[0];g.delay=0;g.x=P.x;g.y=P.y;g.dx=0;g.dy=0;g.t=0;var s0=score;collide();o.yedi=g.eaten&&lives===3&&score-s0===200;return o}""")
    assert r == {"bagsiz": 0, "cikmaz": 0, "canAzaldi": True, "yedi": True}, r
    # seviye tamamlanır (mikropsuz, ileriyi planlayan otomatik oyuncu)
    r = pg.evaluate("""()=>{running=true;over=false;level=1;newLevel();pauseT=0;Gs=[];var lv0=level,st=0;
      function plan(){var mv=P.dx||P.dy,s=mv?[P.x+P.dx,P.y+P.dy]:[P.x,P.y],q=[[s[0],s[1],null]],seen={};seen[s[0]+','+s[1]]=1;if(mv)seen[P.x+','+P.y]=1;
        while(q.length){var c=q.shift();if(dots[c[1]][c[0]]&&!(c[0]===s[0]&&c[1]===s[1]))return c[2];for(var k in DIRS){var v=DIRS[k],a=c[0]+v[0],b=c[1]+v[1];if(open(a,b)&&!seen[a+','+b]){seen[a+','+b]=1;q.push([a,b,c[2]||k])}}}return null}
      while(level===lv0&&st<9000){var d=plan();if(d)setWant(d);update(1/30);st++}return level>lv0}""")
    assert r is True, "labirent seviyesi tamamlanamadı"
    # Tam ekran (bağımsız sayfa): gerçek tam ekran düğmesi var; Streamlit tam ekran modunda (window.__TAM) düğme yok, gövde 'fs' sınıfında
    for gid in ("sudoku", "labirent", "2048", "hafiza", "yilan", "platform"):
        pg = new(gid)
        assert pg.evaluate("()=>!!document.getElementById('fsb')"), gid + ": bağımsız sayfada tam ekran düğmesi olmalı"
        pg2 = b.new_page(viewport={"width": 390, "height": 760})
        pg2.on("pageerror", lambda e, g=gid: errs.append(g + ": " + str(e)))
        pg2.set_content(mod._read(gid, True))
        assert pg2.evaluate("()=>!document.getElementById('fsb')&&document.body.classList.contains('fs')"), gid + ": tam ekran modunda 'fs' sınıfı olmalı"
        # sığıyor mu: yatay taşma yok
        assert pg2.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1"), gid + ": yatay taşma"
        # düzen: telefon ekranına (390x700) taşmadan sığar; üstte nefes payı, altta büyük boşluk yok
        pg2.set_viewport_size({"width": 390, "height": 700}); pg2.wait_for_timeout(900)
        m = pg2.evaluate("""()=>{var k=[...document.querySelector('.wrap').children].filter(e=>e.offsetHeight>0),f=k[0].getBoundingClientRect(),l=k[k.length-1].getBoundingClientRect();
          return {tasma:document.documentElement.scrollHeight-innerHeight,ust:Math.round(f.top),alt:Math.round(innerHeight-l.bottom)}}""")
        assert m["tasma"] <= 1, f"{gid}: tam ekranda dikey taşma {m}"
        assert m["ust"] >= 60, f"{gid}: üst boşluk yok {m}"
        assert m["alt"] <= 70, f"{gid}: altta büyük boşluk {m}"
        pg2.close()
    # Yanlışlıkla basmaya karşı: oyun sürerken "Yeniden başla" ilk dokunuşta onay ister, ikincide yeniden başlar
    pg = new("labirent"); pg.click("#go"); pg.wait_for_timeout(100); pg.evaluate("()=>{score=40;pauseT=0;time=2}")
    pg.click("#rs")
    st = pg.evaluate("()=>({run:running,txt:document.getElementById('rs').textContent})")
    assert st["run"] is True and "Emin misin" in st["txt"], "labirent: ilk dokunuş yeniden başlatmamalı " + str(st)
    pg.click("#rs")
    assert pg.evaluate("()=>({run:running,sc:score})") == {"run": False, "sc": 0}, "labirent: ikinci dokunuş yeniden başlatmalı"
    pg = new("2048"); pg.evaluate("()=>{score=8}"); pg.click("#nw")
    assert pg.evaluate("()=>score") == 8, "2048: ilk dokunuş oyunu sıfırlamamalı"
    pg.click("#nw")
    assert pg.evaluate("()=>score") == 0, "2048: ikinci dokunuş yeni oyun başlatmalı"
    pg = new("2048"); pg.click("#nw")  # oyun başlamamışken onay istenmez
    assert "Emin" not in pg.inner_text("#nw")
    # Platform oyunu: aynı tohumla aynı seviye; 16 seviye otomatik oyuncuyla bitirilebilir (çukur/yengeç/? blok/bayrak çalışır)
    pg = new("platform")
    r = pg.evaluate("""()=>{var ok=0,pit=0,det=true;
      for(var seed=1;seed<=16;seed++){
        seed0=seed;level=1;genLevel(1,seed);var a=JSON.stringify(G)+JSON.stringify(foes.map(f=>f.x));genLevel(1,seed);if(a!==JSON.stringify(G)+JSON.stringify(foes.map(f=>f.x)))det=false;
        score=0;lives=99;over=false;finishT=0;loadLevel();running=true;pauseT=0;var d0=die;die=function(){if(P.y>VH+40)pit++;d0()};
        for(var st=0;st<9000&&level===1;st++){var p=P,gx=Math.floor((p.x+p.w+4)/TS),gap=p.og&&!solid(gx,GR)&&!solid(gx,GR-1),wall=solid(gx,GR-1)||solid(gx,GR-2),
          near=foes.some(function(e){return !e.dead&&e.x>p.x-10&&e.x-p.x<80&&Math.abs(e.y-p.y)<40});
          inp.r=true;inp.l=false;inp.j=!!((p.og&&(gap||wall||near))||(!p.og&&p.vy<-30));update(1/60)}
        die=d0;if(level>1)ok++}
      // ? blok: alttan vurunca yıldız verir; yengeç: üstten zıplayınca ölür, yandan değince can azalır
      level=1;genLevel(1,3);var cc=-1,rr=7;for(var c=0;c<COLS&&cc<0;c++)if(G[7][c]===3)cc=c;
      P=newPlayer();P.x=cc*TS+5;P.y=8*TS;P.vy=-300;var c0=coinsN;running=true;pauseT=0;over=false;finishT=0;for(var i=0;i<20;i++)update(1/60);var blok=G[7][cc]===4&&coinsN===c0+1;
      lives=3;foes=[{x:200,y:GR*TS-22,w:26,h:22,vx:0,a:0,b:9999,dead:0}];P=newPlayer();P.x=200;P.y=GR*TS-22-24;P.vy=200;P.inv=0;pauseT=0;update(1/60);var ustten=foes[0].dead>0&&lives===3;
      foes=[{x:200,y:GR*TS-22,w:26,h:22,vx:0,a:0,b:9999,dead:0}];P=newPlayer();P.x=190;P.y=GR*TS-28;P.vy=0;P.inv=0;pauseT=0;safe={x:40,y:GR*TS-28};update(1/60);var yandan=lives===2;
      return {ok:ok,pit:pit,det:det,blok:blok,ustten:ustten,yandan:yandan}}""")
    assert r["det"] and r["ok"] == 16 and r["blok"] and r["ustten"] and r["yandan"], "platform: " + str(r)
    assert r["pit"] <= 16, "platform: çukur ölümü çok fazla (kenara yakın engel?) " + str(r)
    assert not errs, errs
    b.close()
print("tamam")
