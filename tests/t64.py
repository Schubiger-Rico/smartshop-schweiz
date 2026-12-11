# Liste teilen ohne Einrichtung: «Person einladen» (Link mit Code, Name, Datenbank), Beitreten per Link (Android/Computer),
# iPhone in Safari (Code kopieren / hier beitreten / neu), iPhone-App «Code einfügen» aus der Zwischenablage, Live-Verbindung
# (EventSource nachgebaut), Sicherheit (Name, fremde Datenbank, Unsinn in der Zwischenablage, unbekannter Code), alter Code, Neuheit, Hilfe-Suche
from playwright.sync_api import sync_playwright
import os,json,re
FB='https://fake-rtdb.firebasedatabase.app'
DEF='https://sebu-64701-default-rtdb.europe-west1.firebasedatabase.app'
store={};gets={};defhits=[]
def defh(route):
    defhits.append(route.request.url);route.fulfill(status=200,body='null',content_type='application/json')
def handler(route):
    r=route.request;k=r.url.split('/lists/')[1]
    if r.method=='PUT':store[k]=r.post_data;route.fulfill(status=200,body=r.post_data,content_type='application/json')
    else:gets[k]=gets.get(k,0)+1;route.fulfill(status=200,body=store.get(k,'null'),content_type='application/json')
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
AND='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36'
CLIP="""(()=>{window.__clip=window.__clip||'';Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:function(x){window.__clip=x;return Promise.resolve()},readText:function(){return Promise.resolve(window.__clip)}}})})()"""
SHARE="navigator.share=function(d){window.__shared=d;return Promise.resolve()}"
FAKEES="""(()=>{window.__ess=[];window.EventSource=function(u){this.url=u;this.readyState=1;this.L={};window.__ess.push(this)};
 EventSource.prototype.addEventListener=function(t,f){(this.L[t]=this.L[t]||[]).push(f)};EventSource.prototype.close=function(){this.readyState=2;this.closed=true};
 window.__emit=function(t,m){var e=window.__ess[window.__ess.length-1];(e.L[t]||[]).forEach(function(f){f({data:JSON.stringify(m)})})}})()"""
APP='file://'+os.getcwd()+'/index.html'
errs=[]
def ctx(b,ua=None,app=False,init=()):
    c=b.new_context(user_agent=ua,viewport={'width':390,'height':800}) if ua else b.new_context(viewport={'width':390,'height':800})
    if app:c.add_init_script("Object.defineProperty(navigator,'standalone',{get:function(){return true}})")
    for x in init:c.add_init_script(x)
    c.route(FB+'/**',handler);c.route(DEF+'/**',defh);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));return c,pg
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('sebu.v1')") or '{}')
def setst(pg,s,url=APP):pg.goto(APP);pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",s);pg.goto('about:blank');pg.goto(url);pg.wait_for_timeout(700)
def teilen(pg):pg.click('#hamb');pg.wait_for_timeout(150);pg.click('.menu [data-a=nav][data-v=teilen]');pg.wait_for_timeout(250)
OKS=[]
def ok(name,v):print(name,v);OKS.append((name,v))
with sync_playwright() as p:
    b=p.chromium.launch()
    # 1) Rico lädt ein (eigene Datenbank eingetragen, Name, ein Produkt)
    ca,a=ctx(b,init=(SHARE,CLIP))
    setst(a,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':False,'fbUrl':FB},'items':[{'id':'m1','name':'Milch','qty':1,'unit':'l'}]})
    teilen(a);tx=a.inner_text('#app')
    ok('Menü «Liste teilen» öffnet Ansicht','Person einladen' in tx and 'Code einfügen' in tx)
    ok('Anleitung Android + iPhone sichtbar','Android' in tx and 'Home-Bildschirm' in tx and 'Wenn es nicht klappt' in tx)
    a.click('[data-a=invite]');a.wait_for_timeout(900)
    sd=a.evaluate('window.__shared');txt=(sd or {}).get('text','')
    code=st(a).get('share',{}).get('code','')
    ok('Code 12 Zeichen',len(code)==12)
    m=re.search(r'#join=([A-Z0-9-]+)',txt)
    ok('Einladung mit Link',bool(m) and m.group(1).replace('-','').lower()==code)
    ok('Link mit Name und Datenbank','von=Rico' in txt and 'db=fake-rtdb.firebasedatabase.app' in txt)
    ok('Code lesbar im Text',('Code: '+'-'.join([code[i:i+4] for i in range(0,12,4)]).upper()) in txt)
    ok('Liste in der Datenbank',(code+'.json') in store)
    a.wait_for_timeout(300);tx=a.inner_text('#app')
    ok('Ansicht zeigt Verbunden + Code','Verbunden' in tx and code[:4].upper() in tx and 'Weitere Person einladen' in tx)
    link=m.group(0)+'&von=Rico&db=fake-rtdb.firebasedatabase.app'
    # 2) Android, bestehende Nutzerin ohne Datenbank: Link antippen → Beitreten
    cb,bb=ctx(b,AND)
    setst(bb,{'ob':{'done':True,'name':'Eva'},'set':{'greet':'off','news':False},'items':[{'id':'b1','name':'Brot','qty':1,'unit':''}]},APP+link)
    tx=bb.inner_text('#app')
    ok('Android: Einladung von Rico','Einladung von Rico' in tx and 'Beitreten' in tx)
    ok('Link aus der Adresse entfernt','#join' not in bb.url)
    bb.click('.sheet [data-a=joingo]');bb.wait_for_timeout(1200)
    s2=st(bb).get('share',{})
    ok('Android: verbunden mit Ricos Datenbank',s2.get('code')==code and s2.get('db')==FB)
    names=[i['name'] for i in st(bb).get('items',[])]
    ok('Produkte zusammengeführt','Milch' in names and 'Brot' in names)
    a.evaluate("document.dispatchEvent(new Event('visibilitychange'))");a.wait_for_timeout(1200)
    ok('Rico sieht Evas Brot','Brot' in [i['name'] for i in st(a).get('items',[])])
    # Einladung zur gleichen Liste nochmals: «schon verbunden»
    bb.goto(APP+link);bb.wait_for_timeout(700);ok('Gleiche Einladung: schon verbunden','schon verbunden' in bb.inner_text('.sheet'))
    cb.close()
    # 3) iPhone in Safari, neu (kein sEBU hier): Code kopieren, hier beitreten oder weiter zur Einrichtung
    ci,ip=ctx(b,IOS,init=(CLIP,))
    ip.goto(APP+link);ip.wait_for_timeout(800);tx=ip.inner_text('#app')
    ok('iPhone Safari neu: Einladungsseite vor der Einrichtung','Einladung von Rico' in tx and 'Code kopieren' in tx and 'Hier in Safari beitreten' in tx and 'Weiter zur Einrichtung' in tx)
    ok('iPhone: Schritte Home-Bildschirm','Code einfügen' in tx and 'eigenen Speicher' in tx)
    ip.click('[data-a=joincopy]');ip.wait_for_timeout(300)
    ok('Code kopiert (lesbar)',ip.evaluate('window.__clip').replace('-','').replace('-','').lower()==code)
    ip.click('[data-a=joinno]');ip.wait_for_timeout(300)
    ok('Weiter: Einrichtung mit Home-Bildschirm-Anleitung','Home-Bildschirm?' in ip.inner_text('#app'))
    ci.close()
    # 4) iPhone-App (Home-Bildschirm): ganze Nachricht kopiert → «Code einfügen»
    cs,ap=ctx(b,IOS,app=True,init=(CLIP,))
    setst(ap,{'ob':{'done':True,'name':'Lea'},'set':{'greet':'off','news':False},'items':[{'id':'c1','name':'Käse','qty':1,'unit':''}]})
    ap.evaluate("t=>{window.__clip='Milch und Brot'}",txt)
    teilen(ap);ap.click('[data-a=joinpaste]');ap.wait_for_timeout(400)
    ok('Unsinn in der Zwischenablage: kein Beitritt',not st(ap).get('share',{}).get('code') and 'kein Code' in ap.inner_text('#toast'))
    ap.evaluate("t=>{window.__clip=t}",txt);ap.click('[data-a=joinpaste]');ap.wait_for_timeout(1200)
    s3=st(ap).get('share',{})
    ok('iPhone-App: Code einfügen → verbunden (mit Datenbank aus der Nachricht)',s3.get('code')==code and s3.get('db')==FB)
    cs.close()
    # 5) Code eintippen mit Bindestrichen/Kleinbuchstaben, unbekannter Code, alter 14-stelliger Code
    cc,cp=ctx(b)
    setst(cp,{'ob':{'done':True},'set':{'greet':'off','news':False,'fbUrl':FB},'items':[]})
    teilen(cp);cp.fill('#shc','zzzz-zzzz-zzzz');cp.click('[data-a=sharejoin]');cp.wait_for_timeout(900)
    ok('Unbekannter Code: Hinweis, nicht verbunden','gibt es nicht' in cp.inner_text('#toast') and not st(cp).get('share',{}).get('code'))
    store['abcdefghjkmnpq.json']=json.dumps({'items':[{'id':'o1','name':'Eier','qty':6,'unit':'Stk.'}],'t':5,'by':'x'})
    cp.fill('#shc','abcdefghjkmnpq');cp.click('[data-a=sharejoin]');cp.wait_for_timeout(900)
    ok('Alter 14-stelliger Code geht',st(cp).get('share',{}).get('code')=='abcdefghjkmnpq' and 'Eier' in [i['name'] for i in st(cp).get('items',[])])
    cp.click('[data-a=sharestop]');cp.wait_for_timeout(300)
    ok('Teilen beenden',not st(cp).get('share',{}).get('code'))
    cc.close()
    # 6) Sicherheit: Name mit HTML, fremde Datenbank
    cx,xp=ctx(b)
    setst(xp,{'ob':{'done':True},'set':{'greet':'off','news':False},'items':[]},APP+'#join=ABCD-EFGH-JKMN&von=%3Cimg%20src%3Dx%20onerror%3Dwindow.__x%3D1%3E&db=evil.example.com')
    xp.wait_for_timeout(400)
    ok('Name ohne HTML',xp.locator('.sheet img').count()==0 and xp.evaluate('window.__x')is None)
    ok('Fremde Datenbank ignoriert','evil' not in xp.inner_text('.sheet'))
    xp.click('.sheet [data-a=joingo]');xp.wait_for_timeout(500)
    ok('Ohne eigene Datenbank: eingebaute Datenbank statt fremder',not st(xp).get('share',{}).get('db') and any('/lists/abcdefghjkmn.json' in u for u in defhits) and 'gibt es nicht' in xp.inner_text('#toast'))
    # eingebaute Datenbank: Einladung ohne db=, auch wenn die eigene Adresse gleich ist (mit Schrägstrich)
    for fb in (None,DEF+'/'):
        stt={'ob':{'done':True,'name':'Eva'},'set':{'greet':'off','news':False},'items':[]}
        if fb:stt['set']['fbUrl']=fb
        setst(xp,stt);xp.evaluate(SHARE);teilen(xp);xp.click('[data-a=invite]');xp.wait_for_timeout(400)
        t2=xp.evaluate('window.__shared&&window.__shared.text')or''
        ok('Einladung eingebaute Datenbank ohne db= ('+str(fb)+')','#join=' in t2 and 'db=' not in t2)
    xp.evaluate("""()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.share={code:'<b>x</b>',db:'https://evil.com',dev:'a"b'};localStorage.setItem('sebu.v1',JSON.stringify(s))}""");xp.reload();xp.wait_for_timeout(500)
    s6=st(xp).get('share',{})
    ok('Gespeicherte Teilen-Daten bereinigt',not s6.get('code') and 'db' not in s6)
    cx.close()
    # 7) Live-Verbindung: Änderung kommt sofort, kein Abfragen alle 5 s, Abbruch → wieder alle 5 s
    cl,lp=ctx(b,init=(FAKEES,))
    store['livelivelive.json']=json.dumps({'items':[],'t':1,'by':'x'})
    setst(lp,{'ob':{'done':True},'set':{'greet':'off','news':False,'fbUrl':FB},'share':{'code':'livelivelive','t':1,'dev':'me1'},'items':[]})
    n=lp.evaluate('window.__ess.length');u=lp.evaluate('window.__ess.length?window.__ess[window.__ess.length-1].url:""')
    ok('Live-Verbindung geöffnet',n>=1 and u.endswith('/lists/livelivelive.json'))
    lp.evaluate("""()=>__emit('put',{path:'/',data:{items:[{id:'k1',name:'Käse',qty:1,unit:''}],t:2,by:'other'}})""");lp.wait_for_timeout(500)
    ok('Änderung sofort da (ohne 5 s warten)','Käse' in lp.inner_text('#app'))
    L='livelivelive.json';lp.wait_for_timeout(1500);g0=gets.get(L,0);lp.wait_for_timeout(6000)
    ok('Live: kein Abfragen alle 5 s',gets.get(L,0)==g0)
    lp.evaluate("()=>__emit('cancel',null)");g1=gets.get(L,0);lp.wait_for_timeout(5600)
    ok('Abbruch: wieder alle 5 s',gets.get(L,0)>g1)
    cl.close()
    # 8) Ohne Teilen-Funktion des Browsers: Fenster mit Text, Kopieren, WhatsApp
    cn,np=ctx(b,init=(CLIP,"try{delete Navigator.prototype.share}catch(e){};navigator.share=undefined"))
    setst(np,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':False,'fbUrl':FB},'items':[]})
    teilen(np);np.click('[data-a=invite]');np.wait_for_timeout(500)
    ok('Fenster «Person einladen» mit Text',np.locator('.sheet textarea').count()==1 and '#join=' in np.input_value('.sheet textarea'))
    ok('WhatsApp-Knopf',np.locator('.sheet a[href^="https://wa.me/?text="]').count()==1)
    np.click('[data-a=invcopy]');np.wait_for_timeout(300);ok('Einladung kopiert','#join=' in np.evaluate('window.__clip'))
    # Neuheit + Hilfe-Suche
    np.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.news=true;s.set.newsSeen='n53';localStorage.setItem('sebu.v1',JSON.stringify(s))}");np.reload()
    try:np.wait_for_selector('[data-a=newsopen]',timeout=8000)
    except Exception:pass
    if np.locator('[data-a=newsopen]').count():
        np.click('[data-a=newsopen]')
        try:np.wait_for_selector('.sheet [data-a=newsshow]',timeout=5000)
        except Exception:pass
    ok('Neuheit n54','Liste teilen ganz einfach' in np.inner_text('#app'))
    if 'Liste teilen ganz einfach' not in np.inner_text('#app'):print('DEBUG',np.inner_text('#app')[:600].replace('\n',' | '))
    np.reload();np.wait_for_timeout(500)
    for q in ['teilen','verknüpfung']:
        np.click('#hamb');np.wait_for_timeout(150);np.fill('#msq',q);np.wait_for_timeout(300)
        ok('Hilfe-Suche «%s»'%q,'Liste teilen' in np.inner_text('#msres'));np.keyboard.press('Escape');np.reload();np.wait_for_timeout(400)
    cn.close();ca.close()
    b.close()
bad=[n for n,v in OKS if not v]
print('FEHLT:',bad) if bad else None
print(errs if not bad else errs+['FEHLT: '+', '.join(bad)])
