# Einkaufszentrum: «Welcher Laden?» auch bei 30 m Unterschied und wenn ein Laden schon (z. B. in der Tiefgarage) von selbst gewählt wurde; Schalter «Nachfragen, wenn mehrere Läden nah sind»
from playwright.sync_api import sync_playwright
import os,json
errs=[]
STORES=[
 {'type':'node','lat':47.0300,'lon':8.0,'tags':{'shop':'department_store','name':'Müller Linthpark','brand':'Müller'}},
 {'type':'node','lat':47.0304,'lon':8.0,'tags':{'shop':'supermarket','name':'Coop Linthpark','brand':'Coop'}},
]
def ov(route):route.fulfill(status=200,body=json.dumps({'elements':STORES}),content_type='application/json')
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
def bans(pg):return [x.replace('\n',' ') for x in pg.locator('#app .ban').all_inner_texts()]
def goto(c,la,acc=10):c.set_geolocation({'latitude':la,'longitude':8.0,'accuracy':acc})
def setup(pg,extra=''):
    pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{gps:'auto',radius:'auto',greet:'off',newsSeen:'n59',shopAuto:false%s},learn:{}}))"%extra);pg.reload();pg.wait_for_timeout(1200)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':47.0300,'longitude':8.0,'accuracy':10},permissions=['geolocation'])
    c.route('https://overpass-api.de/**',ov);c.route('https://overpass.kumi.systems/**',ov)
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    # 1 Müller 6 m, Coop 39 m entfernt (33 m Unterschied): fragt nach
    goto(c,47.03005);setup(pg);pg.wait_for_timeout(1800)
    print('1 Frage',pg.locator('#pickban').count(),'Knöpfe',pg.locator('#pickban [data-a=pick]').count(),'Texte',[x.split('·')[0].strip() for x in pg.locator('#pickban [data-a=pick]').all_inner_texts()])
    # 2 Schalter aus: wie früher, Müller von selbst, keine Frage
    setup(pg,",pickWide:false");pg.wait_for_timeout(1800)
    print('2 aus: Frage',pg.locator('#pickban').count(),'Banner',bans(pg)[:1])
    # 3 Tiefgarage: Müller von selbst gewählt (Coop 44 m weg, keine Gruppe), dann beim Lift 17/28 m → Frage trotz gewähltem Müller
    goto(c,47.03000);setup(pg);pg.wait_for_timeout(1800)
    print('3 Garage: Frage',pg.locator('#pickban').count(),'Banner',bans(pg)[:1])
    goto(c,47.03015);pg.wait_for_timeout(2800)
    print('  Lift: Frage',pg.locator('#pickban').count(),'Knöpfe',pg.locator('#pickban [data-a=pick]').count())
    # 4 Coop gewählt → bleibt, keine neue Frage, auch nicht beim Hin- und Herlaufen
    pg.click('#pickban [data-a=pick]:has-text("Coop")');pg.wait_for_timeout(300)
    goto(c,47.03008);pg.wait_for_timeout(2800)
    print('4 nach Wahl: Frage',pg.locator('#pickban').count(),'Banner',bans(pg)[:1],'gelernt',sorted(st(pg)['learn'].get('pick',{}).values()))
    # 5 Einstellung und Führung
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.pickWide=true;localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(600)
    pg.click('#hamb');pg.wait_for_timeout(300)
    pg.fill('#msq','mehrere Läden nah');pg.wait_for_timeout(400)
    print('5 Hilfe-Suche Treffer',pg.locator('#msres [data-a=hgo]').count(),pg.locator('#msres').inner_text().replace('\n',' | ')[:160])
    pg.locator('#msres [data-a=hgo]').first.click();pg.wait_for_timeout(900)
    print('  Schalter da',pg.locator('[data-chk=pickWide]').count(),'an',pg.locator('[data-chk=pickWide]').is_checked() if pg.locator('[data-chk=pickWide]').count() else None)
    pg.click('[data-chk=pickWide]');pg.wait_for_timeout(200);print('  aus gespeichert',st(pg)['set'].get('pickWide'))
print('ERRS',errs)
