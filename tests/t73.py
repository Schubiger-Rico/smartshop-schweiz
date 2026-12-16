# Tastatur (iPhone): Fenster mit Suchfeld bleibt über der Tastatur sichtbar (visualViewport nachgebaut)
import os
from playwright.sync_api import sync_playwright
errs=[]
FAKE="""(function(){var vv=new EventTarget();vv.height=window.innerHeight;vv.width=window.innerWidth;vv.offsetTop=0;vv.offsetLeft=0;vv.scale=1;vv.pageTop=0;vv.pageLeft=0;
Object.defineProperty(window,'visualViewport',{value:vv,configurable:true});
window.__kb=function(px,top){vv.height=window.innerHeight-px-(top||0);vv.offsetTop=top||0;vv.dispatchEvent(new Event('resize'));vv.dispatchEvent(new Event('scroll'))}})()"""
def st(pg,**k):
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",dict({'ob':{'done':True},'set':{'greet':'off','news':False}},**k));pg.reload();pg.wait_for_timeout(400)
def vis(pg,sel):
    # Feld liegt innerhalb der sichtbaren Fläche (über der Tastatur) und im Fenster
    return pg.evaluate("""s=>{var e=document.querySelector(s);if(!e)return null;var r=e.getBoundingClientRect(),v=window.visualViewport;var sd=document.querySelector('.sheet>div').getBoundingClientRect();
      return{inView:r.top>=0&&r.bottom<=v.height+v.offsetTop+1,sheetBottom:Math.round(sd.bottom),sheetTop:Math.round(sd.top),vv:Math.round(v.height+v.offsetTop)}}""",sel)
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw,vh,fs in [('iPhone 13',390,844,18),('gross',390,844,32),('klein',320,568,24)]:
        c=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=1,has_touch=True,is_mobile=True)
        c.add_init_script(FAKE)
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');st(pg,set={'greet':'off','news':False,'fs':fs,'dm':'off'})
        # 1 «Wo kaufst du das?» über die Kachel Laden
        pg.click('#dn');pg.wait_for_timeout(200)
        pg.fill('#dn','Abdeckflies')
        pg.evaluate("()=>{var b=document.querySelector('.addtiles [data-a=shopsel]');b&&b.click()}");pg.wait_for_timeout(300)
        if not pg.locator('#shq').count():
            print(name,'Fenster «Laden» nicht gefunden');continue
        pg.focus('#shq');pg.wait_for_timeout(100)
        pg.evaluate("()=>window.__kb(300)");pg.wait_for_timeout(500)
        r=vis(pg,'#shq');print(name,'1 Suchfeld über der Tastatur sichtbar',r['inView'],r)
        print(name,'  Fenster endet über der Tastatur',r['sheetBottom']<=r['vv']+1)
        # mit scrollender Sicht (Safari schiebt die Seite)
        pg.evaluate("()=>window.__kb(300,60)");pg.wait_for_timeout(400)
        r=vis(pg,'#shq');print(name,'  mit verschobener Sicht',r['inView'],r['sheetBottom']<=r['vv']+1)
        # Tastatur zu → wieder unten
        pg.evaluate("()=>window.__kb(0)");pg.wait_for_timeout(300)
        r=vis(pg,'#shq');print(name,'2 Tastatur zu: Fenster unten am Rand',abs(r['sheetBottom']-vh)<=2,r['sheetBottom'])
        print(name,'  --kb weg',pg.evaluate("document.documentElement.style.getPropertyValue('--kb')")=='' )
        # 3 anderes Fenster mit Feld (Kategorie-Suche)
        pg.evaluate("()=>{document.querySelector('[data-a=shclose]').click()}");pg.wait_for_timeout(200)
        c.close()
    print(errs);b.close()
