# «Testphase» rückt neben «sEBU», wenn der Untertitel keinen Platz neben dem Titel hat
import os
from playwright.sync_api import sync_playwright
errs=[]
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
JS="""()=>{var b=document.querySelector('.tbadge'),br=document.querySelector('.brand'),sb=document.querySelector('.sub');if(!b)return null;var q=function(e){return e.getBoundingClientRect()},B=q(b),R=q(br);
 return{inTtl:!!b.closest('.ttl'),sameLine:(B.top+B.bottom)/2>R.top&&(B.top+B.bottom)/2<R.bottom,right:Math.round(B.right),subLow:sb.offsetTop>br.offsetTop+br.offsetHeight/2,sw:document.documentElement.scrollWidth<=document.documentElement.clientWidth+1}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,fs,shop in [(390,18,False),(390,30,False),(390,30,True),(390,36,True),(320,24,False),(320,40,True),(430,16,False)]:
        c=b.new_context(viewport={'width':w,'height':844},user_agent=IOS,color_scheme='dark')
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html')
        d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':fs,'park':'easypark','parkOk':True,'gpsLive':False},'items':[{'id':'a','name':'Eier','qty':1,'unit':'Stk'}]}
        if shop:d['shop']={'store':'Aldi','chain':'Aldi','start':'2026-12-16T08:00:00Z'}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(700)
        r=pg.evaluate(JS)
        if r is None: print(w,fs,shop,'kein Schild (beim Einkauf in der Zeile ausgeblendet)');continue
        ok=(not r['subLow']) or (r['inTtl'] and r['sameLine']) or not r['inTtl']
        print(w,fs,'Einkauf' if shop else 'Liste',r,'· Untertitel unten → Schild oben' if r['subLow'] and r['inTtl'] and r['sameLine'] else '· Untertitel daneben/Schild unten ok',ok and r['right']<=w and r['sw'])
        if r['inTtl']:
            pg.click('.tbadge');pg.wait_for_timeout(300);print('   Antippen öffnet Test & Feedback',pg.evaluate("document.body.innerText.indexOf('Rückmeldung')>-1"))
        c.close()
    print(errs)
