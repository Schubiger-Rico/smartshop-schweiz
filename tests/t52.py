# Ketten im Ausland: Land automatisch per Overpass (gemockt), Auswahl in Einstellungen, kurze Namen nur als ganzes Wort
from playwright.sync_api import sync_playwright
import os,json
errs=[];C={'v':'DE','el':None}
def ov(route):
    q=route.request.post_data or ''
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
    b.close()
print(errs)
