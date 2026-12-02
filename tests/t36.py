# Kundenkarten: speichern, im Laden 💳 zeigen, Strichcode-Anzeige, löschen
from playwright.sync_api import sync_playwright
import os
errs=[]
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{newsSeen:'n29',greet:'off'}}))");pg.reload()
    pg.click('#hamb');pg.click('.menu [data-v=cards]')
    pg.fill('#cdn','Cumulus');pg.select_option('#cds','Migros');pg.fill('#cdc','2099123456786');pg.click('[data-a=cardadd]')
    print('saved',[(c['name'],c['store'],c['code']) for c in st(pg)['cards']])
    pg.click('[data-a=cardshow] >> nth=1');print('bars',pg.locator('.sheet .bars rect').count()>20)
    pg.screenshot(path='/tmp/claude-0/shots/s45.png');pg.click('.sheet [data-a=shclose] >> nth=-1')
    print('no 💳 outside store',pg.locator('.cardb').count()==0)
    pg.click('[data-a=nav][data-v=list] >> nth=0') if pg.locator('[data-a=nav][data-v=list]').count() else None
    pg.click('#hamb');pg.click('.menu [data-v=list]')
    pg.click('[data-a=storepick]');pg.fill('#stq','Migros');pg.click('#stres [data-n=Migros]')
    print('💳 in store',pg.locator('.cardb').count())
    (pg.click('#shopbtn') if pg.locator('#shopbtn').count() else None);print('💳 while shopping',pg.locator('.cardb').count())
    pg.click('.cardb');print('sheet','Cumulus' in pg.inner_text('.sheet'))
    pg.click('.sheet [data-a=shclose] >> nth=-1')
    pg.click('#hamb');pg.click('.menu [data-v=cards]');pg.click('[data-a=carddel]');pg.click('[data-a=carddelgo]');print('deleted',len(st(pg)['cards']))
    b.close()
print(errs)
