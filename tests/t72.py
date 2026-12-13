# Eingabe «Fertig»: Seite geht wieder dorthin zurück, wo sie vor dem Öffnen stand (Kopf wieder ganz sichtbar), grosse Schrift wie auf Ricos iPhone
import os
from playwright.sync_api import sync_playwright
ITEMS=[{'id':'a%d'%i,'name':n,'qty':q,'unit':'Stk.'} for i,(n,q) in enumerate([('Maisstärke',1),('Mandeln gemahlen',3),('Tomatenpüree',4)])]
HIST=[{'id':'h%d'%i,'name':n,'qty':1,'unit':'Stk.','date':1764900000000-i*1000} for i,n in enumerate(['Brot','Eier','Snickers','Ananas dose','Kandiszucker','Emmentaler','Salat','Pasta','Mayonnaise','Safran'])]
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for fs,pre in [(28,0),(18,0),(28,120)]:
        c=b.new_context(**p.devices['iPhone 13'],color_scheme='dark');pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html')
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':fs},'items':ITEMS,'hist':HIST});pg.reload();pg.wait_for_timeout(400)
        if pre:pg.evaluate("y=>window.scrollTo(0,y)",pre);pg.wait_for_timeout(100)
        y0=pg.evaluate("window.scrollY")
        pg.click('#dn');pg.wait_for_timeout(600);y1=pg.evaluate("window.scrollY")
        pg.keyboard.type('Milch');pg.click('[data-a=add]');pg.wait_for_timeout(500)
        pg.click('[data-a=addclose]');pg.wait_for_timeout(700);y2=pg.evaluate("window.scrollY")
        top=pg.evaluate("document.querySelector('header').getBoundingClientRect().top")
        print(fs,'pre',pre,'opened scrolled',y1>y0+20,'back to start',abs(y2-y0)<=4,(y0,y1,y2),'header visible' if pre==0 else '',top>=0 if pre==0 else '')
        # zweites Öffnen/Schliessen ohne ＋
        pg.click('#dn');pg.wait_for_timeout(600);pg.click('[data-a=addclose]');pg.wait_for_timeout(700);print(fs,'again back',abs(pg.evaluate("window.scrollY")-y0)<=4)
        c.close()
    b.close()
    print(errs)
