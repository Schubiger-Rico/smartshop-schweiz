# Leichter bedienen: Begrüssung (Ja/Nein, Auswahl), Sehen, Koordination, Kacheln, Löschen per Knopf mit Rückfrage
from playwright.sync_api import sync_playwright
import os
errs=[]
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.clear()");pg.reload()
    pg.fill('#onn','Rico');pg.click('[data-a=onname]');print('hand q',pg.locator('[data-a=onhand]').count());pg.click('[data-a=onhand][data-v=left]')
    print('acc question','Koordination oder Sehen' in pg.inner_text('#app'))
    pg.click('[data-a=onacc][data-v="1"]');print('accsel rows',pg.locator('[data-chk^=ax]').count())
    pg.click('[data-chk=axSee]');pg.click('[data-chk=axCo]')
    s=st(pg)['set'];print('see',s.get('axBig'),s.get('axHc'),s.get('axThick'),'fs',s.get('fs'),'co',s.get('axTiles'),s.get('axBtn'),s.get('axNoSw'),s.get('axConf'))
    print('classes',pg.evaluate("document.documentElement.className"))
    pg.click('[data-a=onaccok]');print('next is size','Schrift' in pg.inner_text('#app'))
    pg.click('[data-a=onsize]');pg.click('[data-a=onview]');pg.click('[data-a=ontour][data-v="0"]');pg.click('[data-a=onset][data-v="0"]');pg.wait_for_timeout(300)
    if pg.locator('#greet').count():pg.click('#greet')
    print('tiles btn',pg.locator('.tilego').count(),'add row hidden',pg.locator('#dn').count()==0)
    pg.click('.tilego');print('cat tiles',pg.locator('.sheet .tile.cat').count())
    pg.click('.sheet .tile.cat >> nth=0');print('fruit tiles',pg.locator('.sheet [data-a=tileadd]').count())
    pg.click('.sheet [data-a=tileadd][data-n=Apfel]');pg.click('.sheet [data-a=tileadd][data-n=Apfel]');pg.click('.sheet [data-a=tileadd][data-n=Banane]')
    it={i['name']:i['qty'] for i in st(pg)['items']};print('items',it,'badge',pg.inner_text('.sheet [data-n=Apfel] .cnt'))
    pg.click('.sheet [data-a=tileminus][data-n=Banane]');print('banane removed','Banane' not in [i['name'] for i in st(pg)['items']])
    pg.screenshot(path='/tmp/claude-0/shots/s39.png')
    pg.click('.sheet .tbar [data-a=shclose]')
    print('trash',pg.locator('[data-a=rmitem]').count());pg.click('[data-a=rmitem] >> nth=0');print('confirm',pg.locator('[data-a=rmgo]').count())
    pg.click('[data-a=rmgo]');print('deleted',len(st(pg)['items']))
    pg.screenshot(path='/tmp/claude-0/shots/s40.png')
    # settings: Sehen aus -> Schrift zurück
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.click('[data-a=sub][data-v=easy]');pg.click('[data-chk=axSee]')
    s=st(pg)['set'];print('see off',s.get('axBig'),s.get('axHc'),'fs back',s.get('fs'))
    c.close();b.close()
print(errs)
