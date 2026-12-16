# Schrift lädt später (iPhone): wird der Untertitel dadurch breiter und rutscht nach unten, rückt «Testphase» nachträglich neben «sEBU»; ohne Änderung keine Neuberechnung
import os
from playwright.sync_api import sync_playwright
errs=[]
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
JS="""()=>{var b=document.querySelector('.tbadge'),br=document.querySelector('.brand'),sb=document.querySelector('.sub');return{par:b.parentNode.className,low:sb.offsetTop>br.offsetTop+br.offsetHeight/2,top:b.getBoundingClientRect().top}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,fs in [(393,24),(390,24),(375,22),(402,26)]:
        c=b.new_context(viewport={'width':w,'height':852},user_agent=IOS,color_scheme='dark')
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html')
        d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':fs,'gpsLive':False,'quick':'lists'},'items':[{'id':'a','name':'Eier','qty':1,'unit':'Stk'}]}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(700)
        r0=pg.evaluate(JS)
        # ohne Änderung: Kopf bleibt dasselbe Element (keine Neuberechnung)
        pg.evaluate("window.__h=document.querySelector('header')");pg.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))");pg.wait_for_timeout(400)
        same=pg.evaluate("window.__h===document.querySelector('header')")
        # Schrift wird später breiter: Untertitel rutscht nach unten
        pg.add_style_tag(content='.sub{letter-spacing:.18em!important}.brand{letter-spacing:.06em!important}')
        pg.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))");pg.wait_for_timeout(500)
        r1=pg.evaluate(JS)
        print(w,fs,'vorher',r0['par'],'low' if r0['low'] else 'beside','· ohne Änderung keine Neuberechnung',same,'· nach breiterer Schrift',r1['par'],'low' if r1['low'] else 'beside','→ ok' if (not r1['low'] or r1['par']=='ttl hup' or r1['par']=='ttl') else '→ FEHLER')
        c.close()
    print(errs)
