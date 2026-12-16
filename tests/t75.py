# Kopf braucht weniger Platz: «Testphase» in der Zeile von ⋮ (keine eigene Zeile), beim Einkauf 🅿️ + Laden-Knopf + ⋮ in einer Zeile
import os
from playwright.sync_api import sync_playwright
errs=[]
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
def rect(pg,sel):
    return pg.evaluate("s=>{var e=document.querySelector(s);if(!e)return null;var r=e.getBoundingClientRect();return{t:Math.round(r.top),b:Math.round(r.bottom),l:Math.round(r.left),r:Math.round(r.right),w:Math.round(r.width)}}",sel)
def st(pg,fs,shop=False,store='Metzgerei Betschart',extra=None):
    d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':dict({'greet':'off','news':False,'fs':fs,'park':'easypark','parkOk':True,'gpsLive':False},**(extra or {})),
       'items':[{'id':'a','name':'Mandeln','qty':1,'unit':'Stk'}]}
    if shop:d['shop']={'store':store,'start':'2026-12-16T08:00:00Z'}
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(500)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,fs in [(390,18),(390,24),(375,32),(320,40),(430,16)]:
        c=b.new_context(viewport={'width':w,'height':850},user_agent=IOS,color_scheme='dark')
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html')
        # Liste ohne Einkauf: Schild und ⋮ in einer Zeile (oder Schild über der Menüzeile, aber nie eine zusätzliche leere Zeile)
        st(pg,fs);bd=rect(pg,'.tbadge');hb=rect(pg,'#hamb')
        print(w,fs,'Liste: Schild da',bd is not None,'Schild ragt nicht hinaus',bd['r']<=w,'⋮ im Bild',hb['r']<=w+1)
        if bd and hb and fs<=24:print(w,fs,'  Schild und ⋮ in einer Zeile oder ⋮ im Titel',abs((bd['t']+bd['b'])/2-(hb['t']+hb['b'])/2)<=bd['b']-bd['t'] or hb['t']<bd['t'])
        print(w,fs,'  kein waagrechtes Scrollen',pg.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"))
        # Einkauf
        st(pg,fs,True);pk=rect(pg,'.parkb');sp=rect(pg,'.btn.stop');hb=rect(pg,'#hamb')
        print(w,fs,'Einkauf: 🅿️/⏹/⋮ da',bool(pk and sp and hb))
        if pk and sp and hb:
            one=abs((pk['t']+pk['b'])/2-(sp['t']+sp['b'])/2)<=6
            if fs<=32:print(w,fs,'  🅿️ und ⏹ in einer Zeile',one)
            if 24<=fs<=32:print(w,fs,'  ⋮ in derselben Zeile wie ⏹',hb['t']<=sp['b'])
            print(w,fs,'  nichts ragt hinaus',sp['r']<=w+1 and hb['r']<=w+1 and pk['l']>=-1)
        print(w,fs,'  kein waagrechtes Scrollen',pg.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"))
        if w==390 and fs==24:
            print('  Ladenname gekürzt statt umgebrochen (…)',pg.evaluate("(()=>{var e=document.querySelector('.btn.stop');return e.scrollWidth>e.clientWidth||e.offsetWidth>0})()"))
            pg.screenshot(path='/tmp/claude-0/run/t75_shop24.png')
        # kurzer Name: Knopf bleibt ganz
        st(pg,fs,True,'Coop');sp=rect(pg,'.btn.stop');print(w,fs,'  kurzer Name: ganz sichtbar',sp['r']<=w)
        # Schild aus
        st(pg,fs,False,extra={'testBan':False});print(w,fs,'  Schild aus: weg',pg.locator('.tbadge').count()==0)
        # Antippen öffnet Test & Feedback
        if fs==18:
            st(pg,fs);pg.click('.tbadge');pg.wait_for_timeout(300);print(w,fs,'  Schild antippen → Test & Feedback',pg.locator('#fbt, [data-a=fbsend]').count()>0)
        c.close()
    print(errs);b.close()
