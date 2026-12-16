# Weniger Kästen beim Einkauf: kein «📍 Laden · 35 m» neben ⏹, Erinnerung «Für andere Läden» eingeklappt (Antippen zeigt Navigation + «Nicht mehr erinnern»), Dringend bleibt
from playwright.sync_api import sync_playwright
import os
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':844},geolocation={'latitude':47.0101,'longitude':8.0,'accuracy':10},permissions=['geolocation'])
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.wait_for_timeout(400)
    def setst(shop):
        d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'gpsLive':False,'gps':'auto','rem':{'open':True}},
           'mine':[{'name':'Aldi','chain':'Aldi','lat':47.0101,'lon':8.0,'r':80}],
           'items':[{'id':'a','name':'Eier','qty':1,'unit':'Stk','urg':True},{'id':'b','name':'Balsamico Crema','qty':1,'unit':'Stk','stores':['Aligro']},{'id':'c','name':'Milch','qty':1,'unit':'l','cat':'m1'}]}
        if shop:d['shop']={'store':'Aldi','chain':'Aldi','start':'2026-12-16T08:00:00Z'}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(1500)
    setst(True)
    t=pg.inner_text('#app')
    print('Einkauf: kein 📍-Kasten','📍' not in t.split('Milch')[0].replace('📍 ','📍') or not pg.locator('.ban:has-text("📍")').count(), pg.locator('.ban:has-text("📍")').count()==0)
    print('  Erinnerung eingeklappt',pg.locator('.remtog').count()==1 and pg.locator('[data-a=remoff]').count()==0)
    pg.click('.remtog');pg.wait_for_timeout(200)
    print('  Antippen: 🔕 da',pg.locator('[data-a=remoff]').count()==1,'Navigation da',pg.locator('.remban a, .remban [data-a=map]').count()>=1)
    pg.click('.remtog');pg.wait_for_timeout(200)
    print('  nochmals: wieder zu',pg.locator('[data-a=remoff]').count()==0)
    print(errs)
