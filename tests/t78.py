# Vlies (Abdeckvlies, Gartenvlies …) kommt automatisch in «Baumarkt & Garten» 🌱
from playwright.sync_api import sync_playwright
import os
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.wait_for_timeout(400)
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'view':'full'}});pg.reload();pg.wait_for_timeout(600)
    for n in ['Abdeckvlies','Gartenvlies','Frostschutzvlies','Unkrautvlies','Vlies']:
        pg.click('#dn');pg.fill('#dn',n);pg.wait_for_timeout(150)
        pg.click('.addb');pg.wait_for_timeout(250)
    r=pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).items.map(i=>[i.name,i.cat,i.sub])")
    print(r)
    print('alle in Baumarkt & Garten (m17/m17s0):',all(x[1]=='m17' and x[2]=='m17s0' for x in r) and len(r)==5)
    print(pg.evaluate("[].map.call(document.querySelectorAll('.card .ic'),e=>e.textContent.trim())"))
    print(errs)
