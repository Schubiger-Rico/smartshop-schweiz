# Eingabe offen: nur noch die Eingabe zu sehen (Liste, Hinweise, Letzte Produkte ausgeblendet), nach ＋ bleibt es so, Meldung «… ist auf der Liste», «Fertig» zeigt die Liste wieder
from playwright.sync_api import sync_playwright
import os
errs=[]
def vis(pg,sel):return pg.evaluate("s=>{var e=document.querySelector(s);if(!e)return false;var r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).display!=='none'}",sel)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    items=[{'id':'a1','name':'Dinkelmehl hell','qty':2,'unit':'kg','stores':[]},{'id':'a2','name':'Milch','qty':1,'unit':'','stores':[]}]
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True,'hq':1,'tq':1,'vq':1},'items':items,'set':{'greet':'off','newsSeen':'n59','news':False}});pg.reload();pg.wait_for_timeout(700)
    print('1 zu: Liste sichtbar',vis(pg,'.card[data-swk=i]'),'Letzte',pg.locator('.lrest').count()==1)
    pg.click('#dn');pg.wait_for_timeout(500)
    print('2 offen: Eingabe sichtbar',vis(pg,'.addw.open'),'Feld',vis(pg,'#dn'),'Kacheln',vis(pg,'.addtiles'),'Produkte weg',not vis(pg,'.card[data-swk=i]'),'Letzte weg',not vis(pg,'#app h2'))
    pg.keyboard.type('Brot');pg.click('[data-a=add]');pg.wait_for_timeout(400)
    print('3 nach ＋: noch offen',vis(pg,'.addtiles'),'Liste weg',not vis(pg,'.card[data-swk=i]'),'Meldung',[m for m in pg.locator('.toast,#toast,.say').all_inner_texts() if 'Liste' in m][:1] or pg.inner_text('body').count('«Brot» ist auf der Liste'))
    pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(400);print('4 Mengenfenster sichtbar',vis(pg,'#wq'));pg.click('button[data-a=shclose]');pg.wait_for_timeout(300)
    print('  danach Liste noch weg',not vis(pg,'.card[data-swk=i]'))
    pg.click('[data-a=addclose]');pg.wait_for_timeout(500)
    print('5 Fertig: Liste da',pg.locator('.card[data-swk=i]').count(),'Brot dabei',pg.locator('.card[data-swk=i]',has_text='Brot').count()==1)
    # Einstellungen: Vorschau der Eingabe lässt die Seite ganz
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.wait_for_timeout(400);pg.click('[data-a=sub][data-v=liste]') if pg.locator('[data-a=sub][data-v=liste]').count() else None
    print('6 Einstellungen: Seite sichtbar',vis(pg,'#app h2'),'Vorschau-Eingabe',pg.locator('.pv .addw').count()<=1)
    b.close()
print(errs)
