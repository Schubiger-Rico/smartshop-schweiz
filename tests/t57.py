# Ladenerkennung: laufend messen, Rand-Distanz, «In der Nähe» (auch Hofladen), Ort merken, «Welcher Laden?» mit mehreren, Ersatz-Server, ungenaues GPS, Einkauf/Hintergrund
from playwright.sync_api import sync_playwright
import os,json
errs=[]
STORES=[
 {'type':'way','bounds':{'minlat':47.0,'minlon':8.0,'maxlat':47.0004,'maxlon':8.0006},'tags':{'shop':'supermarket','name':'Migros Test','brand':'Migros'}},
 {'type':'node','lat':47.0102,'lon':8.0,'tags':{'shop':'farm','name':'Hofladen Muster'}},
 {'type':'node','lat':47.0104,'lon':8.0003,'tags':{'shop':'clothes','name':'Boutique Ohne Kette'}},
 {'type':'node','lat':47.0200,'lon':8.0,'tags':{'shop':'supermarket','name':'Coop Mall','brand':'Coop'}},
 {'type':'node','lat':47.02005,'lon':8.0001,'tags':{'shop':'shoes','name':'Dosenbach','brand':'Dosenbach'}},
 {'type':'node','lat':47.01995,'lon':7.9999,'tags':{'shop':'supermarket','name':'Denner Mall','brand':'Denner'}},
 {'type':'node','lat':47.0300,'lon':8.0,'tags':{'shop':'supermarket','name':'Volg Dorf','brand':'Volg'}},
]
calls=[];mode={'v':'ok','delay':0}
def ov(route):
    calls.append(('de',route.request.post_data or ''))
    if mode['v']=='down':route.fulfill(status=504,body='busy');return
    if mode['delay']:
        import time;time.sleep(mode['delay'])
    route.fulfill(status=200,body=json.dumps({'elements':STORES}),content_type='application/json')
def ov2(route):
    calls.append(('kumi',''));route.fulfill(status=200,body=json.dumps({'elements':STORES}),content_type='application/json')
INIT="""(function(){var g=navigator.geolocation,w=g.watchPosition.bind(g),cw=g.clearWatch.bind(g);window.__w=0;window.__live=0;
 g.watchPosition=function(a,b,c){window.__w++;window.__live++;return w(a,b,c)};g.clearWatch=function(i){window.__live--;return cw(i)}})()"""
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
def bans(pg):return [x.replace('\n',' ') for x in pg.locator('#app .ban').all_inner_texts()]
def goto(c,la,lo,acc=10):c.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc})
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':47.0002,'longitude':8.0003,'accuracy':10},permissions=['geolocation'])
    c.route('https://overpass-api.de/**',ov);c.route('https://overpass.kumi.systems/**',ov2);c.add_init_script(INIT)
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{gps:'auto',radius:'auto',greet:'off',newsSeen:'n49',shopAuto:false}}))");pg.reload()
    pg.wait_for_timeout(1200)
    print('1 im Gebäude (Rand 0 m):',bans(pg)[:1],'GPS läuft',pg.evaluate('window.__live'))
    print('  Abfrage mit Hofladen/Bäckerei, verankert',all(k in calls[0][1] for k in ['farm','bakery','butcher','%5E(']))
    # weg vom Laden → verlässt ihn, «In der Nähe» mit Hofladen (Laden ohne Kette); Boutique ohne Kette nicht
    goto(c,47.0101,8.0);pg.wait_for_timeout(2600)
    print('2 In der Nähe:',bans(pg),'Boutique nicht',pg.inner_text('#app').count('Boutique')==0)
    pg.click('#nearban [data-a=nearset][data-n="Hofladen Muster"]');pg.wait_for_timeout(300)
    m=st(pg)['mine'];print('  gewählt:',bans(pg)[:1],'Ort gemerkt',len(m)==1 and m[0].get('auto')==1 and m[0]['name']=='Hofladen Muster')
    # neu öffnen am Hofladen: sofort erkannt, auch wenn die Karte langsam ist
    mode['delay']=3;pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.shop=null;localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(900)
    print('3 sofort erkannt (gemerkter Ort, Karte lädt noch):',bans(pg)[:1])
    mode['delay']=0;pg.wait_for_timeout(3000)
    # Einkaufszentrum: drei fast gleich nah → «Welcher Laden?», Laden mit Produkten auf der Liste zuerst
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.items=[{id:'a1',name:'Schuhcreme',qty:1,unit:'',stores:['Dosenbach']}];localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(800)
    goto(c,47.0200,8.00003);pg.wait_for_timeout(2600)
    t=pg.locator('#pickban').inner_text().replace('\n',' | ') if pg.locator('#pickban').count() else bans(pg)
    print('4 Mall:',t)
    print('  Reihenfolge Dosenbach zuerst',pg.locator('#pickban [data-a=pick]').first.inner_text().startswith('Dosenbach'),'Knöpfe',pg.locator('#pickban [data-a=pick]').count())
    pg.click('#pickban [data-a=pick]:has-text("Coop Mall")');pg.wait_for_timeout(300)
    lp=st(pg)['learn'].get('pick',{});print('  gewählt',bans(pg)[:1],'gelernt',sorted(lp.values()),'Ort',[x['name'] for x in st(pg)['mine']])
    # etwas daneben stehen: bleibt Coop (gelernt), keine Frage
    goto(c,47.02002,8.00006);pg.wait_for_timeout(2600);print('  daneben:',bans(pg)[:1],'Frage',pg.locator('#pickban').count())
    # ✕ = nicht dieser Laden: kommt nicht sofort wieder
    pg.click('#app .ban [data-a=no]');pg.wait_for_timeout(300);goto(c,47.02001,8.00005);pg.wait_for_timeout(2600)
    print('5 nach ✕ Ruhe (kein Coop, keine Frage)',bans(pg)==[])
    # 🔄 von Hand: setzt Ablehnung zurück → Coop wieder
    pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1500);print('  🔄:',bans(pg)[:1])
    # weit weg, kein Laden: 🔄 öffnet «Laden wählen» mit «In der Nähe» zuoberst
    goto(c,47.0300+0.0018,8.0);pg.wait_for_timeout(2600)
    pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1500)
    print('6 nichts erkannt → Laden wählen',pg.locator('.sheet #stnear').count(),'In der Nähe zuoberst',pg.evaluate("(function(){var a=document.querySelector('#nearhere'),b=document.querySelector('#newhere');return!!a&&!!b&&a.getBoundingClientRect().top<b.getBoundingClientRect().top})()"),pg.locator('#stnear').inner_text().replace('\n',' '))
    pg.click('#stnear [data-a=nearset]');pg.wait_for_timeout(300);print('  gewählt',bans(pg)[:1],'Sheet zu',pg.locator('.sheet').count()==0)
    # ungenaues GPS: zuerst warten, nichts entscheiden; dann genau → erkannt
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.mine=[];s.learn.pick={};localStorage.setItem('sebu.v1',JSON.stringify(s))")
    goto(c,47.0002,8.0003,400);pg.reload();pg.wait_for_timeout(1500)
    print('7 ungenau (±400 m): nichts entschieden',bans(pg)==[])
    goto(c,47.0002,8.0003,8);pg.wait_for_timeout(2600);print('  genau:',bans(pg)[:1])
    # Fenster offen (Menge): nicht dazwischenfunken, danach nachholen
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.items=[{id:'q1',name:'Milch',qty:1,unit:'lt'}];localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(1500)
    pg.click('.card[data-swk=i] .q');pg.wait_for_timeout(300);pg.fill('#qm','7')
    goto(c,47.0300,8.0);pg.wait_for_timeout(3000)
    print('8 Fenster bleibt',pg.locator('#qm').count()==1,'Eingabe bleibt',pg.locator('#qm').input_value() if pg.locator('#qm').count() else '-','noch Migros',pg.inner_text('#app').count('📍 Migros Test')==1)
    pg.click('[data-a=shclose]');pg.wait_for_timeout(4500);print('  danach nachgeholt:',bans(pg)[:1])
    # Einkauf: GPS ruht; nach dem Einkauf wieder an
    print('9 GPS an',pg.evaluate('window.__live'));pg.click('#shopbtn');pg.wait_for_timeout(400)
    print('  im Einkauf GPS aus',pg.evaluate('window.__live'));pg.click('[data-a=shopend]');pg.wait_for_timeout(400)
    if pg.locator('[data-a=enddone]').count():pg.click('[data-a=endno]') if pg.locator('[data-a=endno]').count() else None
    pg.wait_for_timeout(300);print('  nach Einkauf GPS an',pg.evaluate('window.__live'))
    # Laufend aus: nur einmal beim Öffnen
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.gpsLive=false;s.shop=null;localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(2000)
    print('10 Laufend aus: erkannt',bans(pg)[:1],'GPS danach aus',pg.evaluate('window.__live'),'gestartet',pg.evaluate('window.__w'))
    # Ersatz-Server: erster Server gestört → zweiter
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.gpsLive=true;s.cache=[];s.mine=[];localStorage.setItem('sebu.v1',JSON.stringify(s))")
    mode['v']='down';n0=len(calls);goto(c,47.0002,8.0003);pg.reload();pg.wait_for_timeout(2500)
    print('11 Ersatz-Server benutzt',[x[0] for x in calls[n0:]],'erkannt',bans(pg)[:1]);mode['v']='ok'
    # «In der Nähe» ausblenden (✕) → diese Läden nicht mehr anbieten; Schalter aus → keine Zeile
    goto(c,47.0101,8.0);pg.wait_for_timeout(2600);print('12 Zeile da',pg.locator('#nearban').count())
    pg.click('[data-a=nearno]');pg.wait_for_timeout(200);print('  ausgeblendet',pg.locator('#nearban').count()==0,'gemerkt',len(st(pg)['learn'].get('nearNo',[])))
    pg.reload();pg.wait_for_timeout(2600);print('  nach Neustart nicht mehr angeboten',pg.locator('#nearban').count()==0)
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.learn.nearNo=[];s.set.nearBan=false;localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(2600)
    print('  Schalter aus → keine Zeile',pg.locator('#nearban').count()==0)
    # Einstellungen: Schalter, Status, gemerkte Orte mit 📌
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.nearBan=true;s.mine=[{name:'Hofladen Muster',lat:47.0101,lon:8.0,r:25,auto:1}];localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(1500)
    pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.evaluate("document.querySelector('[data-a=sub][data-v=gps]')||document.getElementById('setmore').click()");pg.click('[data-a=sub][data-v=gps]')
    print('13 Schalter',pg.locator('[data-chk=gpsLive]').count(),pg.locator('[data-chk=nearBan]').count(),'Status',pg.inner_text('#stmsg'))
    pg.click('[data-a=sub][data-v=main]');pg.evaluate("document.querySelector('[data-a=sub][data-v=stores]')||document.getElementById('setmore').click()");pg.click('[data-a=sub][data-v=stores]')
    print('  gemerkte Orte mit 📌',pg.inner_text('#app').count('📌 gemerkt'))
    # Teil 2 mit nachgebautem GPS (Tempo) und Uhr: unterwegs, ungenau, Korrektur
    FAKE='''(function(){var g=navigator.geolocation;window.__cb=[];g.watchPosition=function(ok){window.__cb.push(ok);return window.__cb.length};g.clearWatch=function(i){window.__cb[i-1]=null};
     g.getCurrentPosition=function(ok){ok({coords:window.__last||{latitude:0,longitude:0,accuracy:9999,speed:null},timestamp:Date.now()})};
     window.__fix=function(la,lo,acc,sp){window.__last={latitude:la,longitude:lo,accuracy:acc,speed:sp};window.__cb.forEach(function(f){f&&f({coords:window.__last,timestamp:Date.now()})})}})()'''
    c2=b.new_context(viewport={'width':390,'height':800},permissions=['geolocation']);c2.route('https://overpass-api.de/**',ov);c2.add_init_script(FAKE)
    p2=c2.new_page();p2.on('pageerror',lambda e:errs.append(str(e)));p2.clock.install()
    p2.goto('file://'+os.getcwd()+'/index.html');p2.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{gps:'auto',radius:'auto',greet:'off',newsSeen:'n49',shopAuto:false}}))");p2.reload();p2.wait_for_timeout(500)
    fx=lambda la,lo,acc,sp:p2.evaluate('window.__fix(%r,%r,%r,%s)'%(la,lo,acc,'null' if sp is None else sp))
    fx(47.0200,8.00003,10,12);p2.wait_for_timeout(2500);fx(47.0200,8.00003,10,0);p2.wait_for_timeout(2500)
    print('14 im Auto vorbei: nichts',bans(p2)==[])
    p2.clock.fast_forward(31000);fx(47.0200,8.00003,10,0);p2.wait_for_timeout(2500)
    print('  30 s nach dem Anhalten: Frage',p2.locator('#pickban').count())
    # ungenau (±70 m): zuerst warten, dann fragen statt selber wechseln
    p2.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.learn.pick={};localStorage.setItem('sebu.v1',JSON.stringify(s))");p2.reload();p2.wait_for_timeout(500)
    fx(47.0002,8.0003,70,None);p2.wait_for_timeout(2500);print('15 ungenau: zuerst nichts',bans(p2)==[])
    p2.clock.fast_forward(13000);fx(47.0002,8.0003,70,None);p2.wait_for_timeout(2500)
    print('  dann Nachfrage statt Wechsel',p2.locator('[data-a=yes]').count(),bans(p2)[:1])
    # falsch gemerkter Ort: ✕, dann richtigen Laden wählen → ersetzt, nächstes Mal richtig
    p2.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.mine=[{name:'Coop Mall',chain:'Coop',lat:47.0200,lon:8.00003,r:25,auto:1}];s.learn.pick={};localStorage.setItem('sebu.v1',JSON.stringify(s))");p2.reload();p2.wait_for_timeout(500)
    fx(47.0200,8.00003,10,0);p2.wait_for_timeout(2500);print('16 falsch gemerkt:',bans(p2)[:1])
    p2.click('#app .ban [data-a=no]');p2.click('[data-a=storepick]');p2.wait_for_timeout(300)
    p2.click('#stnear [data-a=nearset][data-n=Dosenbach]');p2.wait_for_timeout(300);s2=st(p2)
    print('  korrigiert:',bans(p2)[:1],'Orte',[(m['name'],m.get('auto')) for m in s2['mine']],'gelernt',list(s2['learn'].get('pick',{}).values()))
    p2.reload();p2.wait_for_timeout(500);fx(47.0200,8.00003,10,0);p2.wait_for_timeout(2500);print('  nächstes Mal:',bans(p2)[:1])
    b.close()
print(errs)
