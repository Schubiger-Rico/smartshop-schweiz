# Kopf: «sEBU smarter EinkaufsBerater» immer in einer Zeile ganz oben, so gross wie die Breite erlaubt (höchstens 2,5-mal die Schrift);
# darunter Schild «Testphase» links und Menü ⋮ rechts (18.12., Rico). Ersetzt t79/t80.
import os, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
errs=[]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
class T(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
srv=T(('127.0.0.1',0),functools.partial(Q,directory=os.getcwd()));port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
JS="""()=>{var q=s=>document.querySelector(s),R=e=>e&&e.getBoundingClientRect(),tt=q('.ttl'),hd=q('header'),b=R(q('.brand')),s=R(q('.sub')),t=R(tt),h=R(hd),hr=R(q('.hrow')),hb=R(q('#hamb')),bd=R(q('.tbadge')),sr=R(q('.shoprow'));
 if(bd&&!bd.width)bd=null;
 return{oneLine:Math.abs((b.top+b.bottom)/2-(s.top+s.bottom)/2)<b.height*.4,subRightOfBrand:s.left>=b.right-1,ttlW:t.width,hdW:h.width,fill:t.width>=h.width-4&&t.width<=h.width+1,fs:parseFloat(tt.style.fontSize),f0:parseFloat(getComputedStyle(tt.parentNode).fontSize),
  below:hb.top>=t.bottom-2&&(!bd||bd.top>=t.bottom-2),rowSame:!bd||Math.abs((bd.top+bd.bottom)/2-(hb.top+hb.bottom)/2)<Math.max(hb.height,bd.height),badgeLeft:!bd||bd.left<hb.left,hambRight:hb.right>=h.right-3,
  inHeader:hd.children.length,shoprow:!!sr,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,hdbg:document.body.innerText.length}}"""
ok=True
def chk(name,v):
    global ok
    if not v:ok=False;print('  FEHLT:',name)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    for w,fs,shop,tb in [(390,24,0,1),(393,16,0,1),(375,32,0,1),(320,40,0,1),(430,18,0,1),(390,24,1,1),(320,40,1,1),(393,24,0,0),(393,22,1,1)]:
        c=b.new_context(viewport={'width':w,'height':850},user_agent=IOS,color_scheme='dark');pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:%d/index.html'%port)
        d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':fs,'gpsLive':False,'testBan':bool(tb)},'items':[{'id':'a','name':'Mandeln','qty':1,'unit':'Stk'}]}
        if shop:d['shop']={'store':'Müller Drogerie','start':1}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(1300)
        r=pg.evaluate(JS)
        print(w,fs,'Einkauf' if shop else 'Liste','' if tb else '(Schild aus)','Titel',round(r['fs'],1),'px (Schrift',round(r['f0'],1),')',
              'eine Zeile',r['oneLine'] and r['subRightOfBrand'],'· füllt die Breite',r['fill'],'· darunter Schild+⋮ in einer Zeile',r['below'] and r['rowSame'] and r['badgeLeft'] and r['hambRight'],'· nichts ragt hinaus',r['sw']<=r['cw']+1)
        chk('eine Zeile',r['oneLine'] and r['subRightOfBrand']);chk('füllt die Breite',r['fill']);chk('darunter',r['below'] and r['rowSame'] and r['badgeLeft'] and r['hambRight']);chk('kein Scrollen',r['sw']<=r['cw']+1)
        chk('Kopf nur Titel',r['inHeader']==1)
        if shop:chk('Einkauf: Knöpfe in der Zeile darunter',r['shoprow'])
        if not (r['below'] and r['rowSame'] and r['badgeLeft'] and r['hambRight']):print('   DEBUG',{k:r[k] for k in ['below','rowSame','badgeLeft','hambRight']})
        c.close()
    # grosser Bildschirm: Titel wächst höchstens auf das 2,5-fache der Schrift
    c=b.new_context(viewport={'width':1024,'height':800});pg=c.new_page();pg.goto('http://127.0.0.1:%d/index.html'%port)
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':18,'gpsLive':False}});pg.reload();pg.wait_for_timeout(1000)
    r=pg.evaluate(JS);print('1024 Obergrenze: Titel',round(r['fs'],1),'px bei Schrift',round(r['f0'],1),r['fs']<=r['f0']*2.5+.1);chk('Obergrenze',r['fs']<=r['f0']*2.5+.1);c.close()
    # Schrift lädt später und wird breiter: Titel passt sich an, ohne neu zu zeichnen
    c=b.new_context(viewport={'width':393,'height':850},user_agent=IOS);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('http://127.0.0.1:%d/index.html'%port)
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':24,'gpsLive':False}});pg.reload();pg.wait_for_timeout(1000)
    a=pg.evaluate(JS)['fs'];pg.add_style_tag(content='.sub{letter-spacing:.18em!important}.brand{letter-spacing:.06em!important}');pg.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))");pg.wait_for_timeout(500)
    r=pg.evaluate(JS);print('Schrift später breiter: vorher',round(a,1),'nachher',round(r['fs'],1),'passt',r['fill'] and r['oneLine']);chk('später breiter',r['fs']<a and r['fill'] and r['oneLine'])
    # Test & Feedback zeigt die Messung
    pg.click('.tbadge');pg.wait_for_timeout(400);txt=pg.inner_text('#app');print('Messung im Test & Feedback','Titel ' in txt and 'Kopfzeile prüfen' in txt);chk('Messung sichtbar','Titel ' in txt and 'Kopfzeile prüfen' in txt)
    # andere Ansicht: Titel auch dort eine Zeile
    pg.click('#hamb');pg.wait_for_timeout(200);r=pg.evaluate(JS);print('in Test & Feedback: eine Zeile',r['oneLine'],'füllt',r['fill']);chk('andere Ansicht',r['oneLine'] and r['fill']);c.close()
print('alles ok',ok);print(errs)
