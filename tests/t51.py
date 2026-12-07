# Anonymer Zähler: einmal pro Tag, abschaltbar, nur Pfad /app
from playwright.sync_api import sync_playwright
import os
errs=[];hits=[]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800})
    c.route('https://*.goatcounter.com/**',lambda r:(hits.append(r.request.url),r.fulfill(status=200,body='')))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.add_init_script("window.__gcTest=1")
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off'},items:[{id:'a',name:'Milch',qty:1,unit:'l'}]}))");hits.clear();pg.reload();pg.wait_for_timeout(500)
    print('gezählt',len(hits)==1,'nur /app',all('p=%2Fapp' in h and 'Milch' not in h for h in hits))
    pg.reload();pg.wait_for_timeout(500);print('gleicher Tag nicht nochmals',len(hits)==1)
    pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.click('[data-a=sub][data-v=data]')
    print('Schalter da',pg.locator('[data-chk=stats]').is_checked());pg.click('[data-chk=stats]')
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.statDay='';localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(500)
    print('aus = nichts gemeldet',len(hits)==1)
    b.close()
print(errs)
