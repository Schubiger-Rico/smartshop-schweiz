# UX-Check 11.12.: Meldungsdauer/Fehler bleiben, Pfeile ▲▼ bei Koordination, Quellenhinweis, Zurück-Geste, weniger Bewegung
from playwright.sync_api import sync_playwright
import os,json
errs=[]
ST={'ob':{'done':True},'set':{'greet':'off','news':False,'newsSeen':'n99'},'items':[{'id':'a','name':'Milch','qty':2,'unit':'l'},{'id':'b','name':'Brot','qty':1,'unit':'Stk.'}]}
def open_(b,st,**kw):
    c=b.new_context(viewport={'width':390,'height':844},**kw);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",st);pg.reload();pg.wait_for_timeout(400)
    return c,pg
def menu(pg,v):
    if not pg.locator('.menu').is_visible():pg.click('#hamb');pg.wait_for_timeout(200)
    pg.click('.menu [data-a=nav][data-v=%s]'%v);pg.wait_for_timeout(300)
def toast(pg):return pg.evaluate("(()=>{var e=document.getElementById('toast');return e.classList.contains('show')?(e.classList.contains('err')?'err':'show'):'aus'})()")
with sync_playwright() as p:
    b=p.chromium.launch()
    # 1. Meldungen
    c,pg=open_(b,ST)
    menu(pg,'settings');pg.click('[data-a=sub][data-v=data]');pg.wait_for_timeout(200)
    pg.fill('#bk','das ist keine Sicherung');pg.click('[data-a=bkload]');pg.wait_for_timeout(300)
    print('Fehler sichtbar',toast(pg))
    pg.wait_for_timeout(9000);print('Fehler nach 9 s noch da',toast(pg)=='err','Rolle',pg.get_attribute('#toast','role'))
    pg.click('#toast');pg.wait_for_timeout(300);print('Antippen schliesst',toast(pg)=='aus')
    pg.click('[data-a=bkload]');pg.wait_for_timeout(300);pg.click('#bk');pg.wait_for_timeout(200);print('Tippen anderswo schliesst und wirkt',toast(pg)=='aus',pg.evaluate("document.activeElement.id")=='bk')
    print('Quellenhinweis','OpenStreetMap-Mitwirkende' in pg.inner_text('#osmsrc'),'Open Food Facts' in pg.inner_text('#osmsrc'))
    menu(pg,'list')
    bb=pg.locator('.topbar [data-a=gpsrefresh]').bounding_box();pg.mouse.move(bb['x']+8,bb['y']+8);pg.mouse.down();pg.wait_for_timeout(2200);pg.mouse.up()
    ln=len(pg.inner_text('#toast'));d=max(4500,min(9000,max(2600,1600+55*ln)))
    pg.wait_for_timeout(d-2200-700);print('Dauer nach Länge',ln,d,'noch da',toast(pg)=='show')
    pg.wait_for_timeout(3300);print('danach weg',toast(pg)=='aus')
    c.close()
    # 2. Pfeile ▲▼: bestehende Koordination bekommt sie automatisch
    st=json.loads(json.dumps(ST));st['set'].update({'axCo':True,'axBtn':True})
    c,pg=open_(b,st)
    print('axArr gesetzt',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.axArr")==True)
    menu(pg,'settings');pg.click('[data-a=sub][data-v=cats]');pg.wait_for_timeout(300)
    rows=lambda:pg.eval_on_selector_all('.ordrow input[data-ren]','l=>l.slice(0,3).map(e=>e.value)')
    r0=rows();print('Griff weg',pg.locator('[data-drag]').count()==0,'Pfeile',pg.locator('.ordrow [data-a=up]').count()>5)
    print('erstes ▲ gesperrt',pg.locator('.ordrow [data-a=up]').first.is_disabled(),'letztes ▼ gesperrt',pg.locator('.ordrow [data-a=dn]').last.is_disabled())
    pg.locator('.ordrow [data-a=dn]').first.click();pg.wait_for_timeout(300);r1=rows()
    print('▼ verschiebt',r1[0]==r0[1] and r1[1]==r0[0],r0[:2],'->',r1[:2])
    pg.locator('.ordrow [data-a=up]').nth(1).click();pg.wait_for_timeout(300);print('▲ zurück',rows()==r0)
    pg.click('[data-a=sub][data-v=easy]') if pg.locator('[data-a=sub][data-v=easy]').count() else None
    c.close()
    st=json.loads(json.dumps(ST));c,pg=open_(b,st)
    menu(pg,'settings');pg.click('[data-a=sub][data-v=cats]');pg.wait_for_timeout(300)
    print('ohne Koordination: Griff',pg.locator('[data-drag]').count()>5,'keine Pfeile',pg.locator('.ordrow [data-a=up]').count()==0)
    pg.click('[data-a=sub][data-v=easy]') if False else None
    c.close()
    # 4. Zurück-Geste
    c,pg=open_(b,ST)
    menu(pg,'favs');pg.go_back();pg.wait_for_timeout(300);print('Zurück: Favoriten → Liste',pg.locator('#dn').count()==1)
    pg.click('#hamb');pg.wait_for_timeout(200);print('Menü offen',pg.locator('.menu').is_visible());pg.go_back();pg.wait_for_timeout(300);print('Zurück schliesst Menü',not pg.locator('.menu').is_visible())
    pg.click('.card [data-a=qty] >> nth=0') if pg.locator('.card [data-a=qty]').count() else pg.click('.card .qu >> nth=0')
    pg.wait_for_timeout(300);sh=pg.locator('.sheet').count();pg.go_back();pg.wait_for_timeout(300);print('Zurück schliesst Fenster',sh>0 and pg.locator('.sheet').count()==0)
    menu(pg,'settings');pg.click('[data-a=sub][data-v=look]');pg.wait_for_timeout(200)
    pg.go_back();pg.wait_for_timeout(300);print('Zurück: Unterseite → Einstellungen',pg.locator('[data-a=sub][data-v=look]').count()==1)
    pg.go_back();pg.wait_for_timeout(300);print('Zurück: Einstellungen → Liste',pg.locator('#dn').count()==1)
    for k in range(4):menu(pg,'favs');menu(pg,'list')
    pg.wait_for_timeout(300);print('Verlauf wächst nicht',pg.evaluate('history.length')<=3,pg.evaluate('history.length'))
    print('Liste noch da',pg.locator('#dn').count()==1)
    c.close()
    # 5. Weniger Bewegung
    c,pg=open_(b,ST,reduced_motion='reduce')
    print('Bewegung aus',pg.eval_on_selector('#toast','e=>getComputedStyle(e).transitionDuration'))
    c.close()
    c,pg=open_(b,ST)
    print('Bewegung normal',pg.eval_on_selector('#toast','e=>getComputedStyle(e).transitionDuration'))
    c.close()
    b.close()
print(errs)
