# Neue Kategorie mit Name und Farbe (Einstellungen und aus der Kategorie-Auswahl)
from playwright.sync_api import sync_playwright
import os
errs=[]
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{newsSeen:'n34',greet:'off'}}))");pg.reload()
    pg.fill('#dn','Wolle');pg.click('#catb');pg.click('[data-a=gocats]')
    pg.fill('#ncn','Basteln');pg.click('[data-a=nccol][data-v="#ec407a"]');pg.click('[data-a=ncsave]')
    c=[x for x in st(pg)['cats'] if x['name']=='Basteln'][0];print('created',c['color'],'back to picker',pg.locator('.sheet [data-a=setcat]').count()>5)
    pg.click('.sheet [data-a=setcat][data-c="%s"]'%c['id']);pg.click('[data-a=add]')
    it=st(pg)['items'][0];print('assigned',it['cat']==c['id'])
    print('stripe',pg.evaluate("getComputedStyle(document.querySelector('.card[data-swk=i]')).borderLeftColor"))
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.click('[data-a=sub][data-v=cats]')
    pg.click('[data-a=catsetopen][data-id="%s"]'%c['id']);pg.click('[data-a=subadd][data-id="%s"]'%c['id']);pg.fill('#ncn','Wolle & Garn');pg.click('[data-a=ncsave]')
    print('sub',[(x['name'],x['color']) for x in st(pg)['cats'] if x.get('parentId')==c['id']])
    b.close()
print(errs)
