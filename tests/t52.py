# Ketten im Ausland: Land automatisch per Overpass (gemockt), Auswahl in Einstellungen, kurze Namen nur als ganzes Wort
from playwright.sync_api import sync_playwright
import os,json
errs=[];C={'v':'DE','el':None}
def ov(route):
    q=route.request.post_data or '';C['q']=q
    el=C['el'] or [{'type':'node','lat':48.0,'lon':11.0,'tags':{'shop':'supermarket','name':'EDEKA Huber','brand':'EDEKA'}}]
    el=list(el)
    if 'is_in' in q and C['v']:el.append({'type':'area','id':3600051477,'tags':{'name':'Land','ISO3166-1':C['v'],'admin_level':'2'}})
    route.fulfill(status=200,body=json.dumps({'elements':el}),content_type='application/json')
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('sebu.v1')"))
def stores(pg):
    pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.evaluate("document.querySelector('[data-a=sub][data-v=stores]')||document.getElementById('setmore').click()");pg.click('[data-a=sub][data-v=stores]')
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':48.0,'longitude':11.0},permissions=['geolocation'])
    c.route('https://overpass-api.de/**',ov);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{gps:'ask',radius:100,geoAsked:true,greet:'off'}}))");pg.reload()
    stores(pg);print('home: edeka',pg.locator('[data-chain=Edeka]').count(),'migros',pg.locator('[data-chain=Migros]').count())
    pg.click('#hamb');pg.click('[data-a=nav][data-v=list]')
    pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1200)
    print('det',st(pg)['set'].get('ctryDet'),'toast',pg.inner_text('#toast')[:40] if pg.locator('#toast').count() else '')
    print('found',pg.inner_text('#app').count('EDEKA Huber')>0)
    stores(pg);print('DE: edeka',pg.locator('[data-chain=Edeka]').count(),'migros',pg.locator('[data-chain=Migros]').count())
    print('sel',pg.locator('[data-chg=ctry] option').count(),pg.locator('[data-chg=ctry] option').first.inner_text())
    pg.select_option('[data-chg=ctry]','US');pg.wait_for_timeout(200)
    print('US: walmart',pg.locator('[data-chain=Walmart]').count(),'edeka',pg.locator('[data-chain=Edeka]').count())
    pg.select_option('[data-chg=ctry]','SE');C['el']=[{'type':'node','lat':48.0,'lon':11.0,'tags':{'shop':'supermarket','name':'Africa Shop'}},{'type':'node','lat':48.0002,'lon':11.0,'tags':{'shop':'supermarket','name':'ICA Nära Hörnan'}}]
    pg.click('#hamb');pg.click('[data-a=nav][data-v=list]');pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1200)
    a=pg.inner_text('#app');print('SE: ica',a.count('ICA Nära')>0,'africa',a.count('Africa Shop')>0)
    stores(pg);pg.select_option('[data-chg=ctry]','auto');C['v']='CH';C['el']=None
    pg.click('#hamb');pg.click('[data-a=nav][data-v=list]');pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1200)
    print('back',st(pg)['set'].get('ctryDet'));stores(pg);print('CH: edeka',pg.locator('[data-chain=Edeka]').count())
    def cache(pg):return {x['name']:x['chain'] for x in st(pg).get('cache',[])}
    def refresh(pg):
        pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.cache=[];localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(300)
        pg.click('[data-a=gpsrefresh]');pg.wait_for_timeout(1200)
    # Schweiz: Namen mit kurzem Wort weiter erkannt (auch ohne Leerschlag)
    C['el']=[{'type':'node','lat':48.0,'lon':11.0,'tags':{'shop':'doityourself','name':'Do it + Garden Migros'}},{'type':'node','lat':48.0001,'lon':11.0,'tags':{'shop':'sports','name':'SportXX','brand':'SportXX'}}]
    refresh(pg);k=cache(pg);print('CH: Do it + Garden',k.get('Do it + Garden Migros')=='Do it + Garden','SportXX',k.get('SportXX')=='Sport XX')
    # Thailand: Land, Ketten mit Thai-Namen (brand / brand:en), Grossmarkt, «Big C» nicht bei «Big Camera»
    C['v']='TH';C['el']=[{'type':'node','lat':48.0,'lon':11.0,'tags':{'shop':'convenience','name':'เซเว่น อีเลฟเว่น','brand':'7-Eleven'}},
      {'type':'node','lat':48.0001,'lon':11.0,'tags':{'shop':'wholesale','name':'แม็คโคร','brand':'แม็คโคร','brand:en':'Makro'}},
      {'type':'node','lat':48.0002,'lon':11.0,'tags':{'shop':'electronics','name':'Big Camera'}},
      {'type':'node','lat':48.0003,'lon':11.0,'tags':{'shop':'supermarket','name':'บิ๊กซี','brand':'Big C'}},
      {'type':'node','lat':48.0004,'lon':11.0,'tags':{'shop':'convenience','name':'Mini Big C'}},
      {'type':'node','lat':48.0005,'lon':11.0,'tags':{'shop':'supermarket','name':"Lotus's go fresh"}},
      {'type':'node','lat':48.0006,'lon':11.0,'tags':{'shop':'convenience','name':'Tops Daily'}}]
    refresh(pg);k=cache(pg)
    print('TH: Land',st(pg)['set'].get('ctryDet')=='TH','Grossmärkte in der Abfrage','wholesale' in C.get('q',''))
    print('TH: 7-Eleven',k.get('เซเว่น อีเลฟเว่น')=='7-Eleven','Makro (brand:en)',k.get('แม็คโคร')=='Makro','Big C',k.get('บิ๊กซี')=='Big C','Mini Big C',k.get('Mini Big C')=='Big C')
    print("TH: Lotus's",k.get("Lotus's go fresh")=="Lotus's",'Tops',k.get('Tops Daily')=='Tops','Big Camera kein Big C','Big Camera' not in k)
    stores(pg);print('TH in Auswahl',pg.locator('[data-chg=ctry] option[value=TH]').count()==1,'TH-Ketten',pg.locator('[data-chain="7-Eleven"]').count()==1)
    b.close()
print(errs)
