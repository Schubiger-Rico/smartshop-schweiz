# Als App auf den Startbildschirm: erster Schritt der Begrüssung nur im Browser auf iPhone/Android (nicht als App, nicht am Computer),
# iPhone-Schritte, «Gemacht», «Weiter ohne»; Android mit Chrome-Angebot «Installieren» (gemockt) oder Schritte über ⋮; Einstellungen → Einführung
import os,json
from playwright.sync_api import sync_playwright
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
AND='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36'
errs=[]
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('sebu.v1')") or '{}')
def page(b,ua=None,app=False,w=390,fs=None):
    c=b.new_context(user_agent=ua,viewport={'width':w,'height':844}) if ua else b.new_context(viewport={'width':w,'height':844})
    if app:c.add_init_script("Object.defineProperty(navigator,'standalone',{get:function(){return true}})")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    if fs:pg.evaluate("f=>{localStorage.setItem('sebu.v1',JSON.stringify({set:{fs:f}}))}",fs);pg.reload()
    pg.wait_for_timeout(500);return c,pg
with sync_playwright() as p:
    b=p.chromium.launch()
    # iPhone im Browser
    c,pg=page(b,IOS);tx=pg.inner_text('#app')
    print('iPhone: Frage zuerst','Home-Bildschirm?' in tx,'Schritte','Zum Home-Bildschirm' in tx and 'Hinzufügen' in tx,'Teilen-Symbol',pg.locator('#app svg').count()>=2,'eigener Speicher','eigenen Speicher' in tx,'noch kein Name-Feld',pg.locator('#onn').count()==0)
    pg.click('[data-a=homeok]');pg.wait_for_timeout(200);tx=pg.inner_text('#app')
    print('Gemacht: Hinweis neues Symbol','über das neue Symbol' in tx,'Knopf trotzdem weiter','Trotzdem hier weiter' in tx)
    pg.click('[data-a=homenext]');pg.wait_for_timeout(200)
    print('dann Name',pg.locator('#onn').count()==1,'gemerkt',st(pg).get('ob',{}).get('home')==1)
    pg.reload();pg.wait_for_timeout(400);print('nach Neuladen nicht nochmals',pg.locator('#onn').count()==1)
    c.close()
    # iPhone als App (Home-Bildschirm): keine Frage
    c,pg=page(b,IOS,app=True);print('iPhone-App: direkt Name',pg.locator('#onn').count()==1,'keine Frage','Home-Bildschirm?' not in pg.inner_text('#app'));c.close()
    # Computer: keine Frage
    c,pg=page(b);print('Computer: direkt Name',pg.locator('#onn').count()==1);c.close()
    # Android ohne Chrome-Angebot: Schritte über ⋮
    c,pg=page(b,AND);tx=pg.inner_text('#app')
    print('Android: Frage','Startbildschirm?' in tx,'Schritte ⋮','App installieren' in tx,'kein Installieren-Knopf',pg.locator('[data-a=homeinst]').count()==0)
    # Chrome-Angebot (gemockt)
    pg.evaluate("""()=>{window.__pr=0;var e=new Event('beforeinstallprompt');e.prompt=function(){window.__pr++};e.userChoice=Promise.resolve({outcome:'accepted'});window.dispatchEvent(e)}""");pg.wait_for_timeout(200)
    print('Android: Installieren-Knopf',pg.locator('[data-a=homeinst]').count()==1)
    pg.click('[data-a=homeinst]');pg.wait_for_timeout(400)
    print('Installieren: Angebot gezeigt',pg.evaluate('window.__pr')==1,'weiter zum Namen',pg.locator('#onn').count()==1,'Meldung','installiert' in pg.inner_text('#toast'))
    c.close()
    # Android: «Weiter ohne»
    c,pg=page(b,AND);pg.click('[data-a=homenext]');pg.wait_for_timeout(200);print('Android: Weiter ohne -> Name',pg.locator('#onn').count()==1);c.close()
    # Einstellungen → Einführung (bestehende Nutzerin, iPhone)
    c,pg=page(b,IOS);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload();pg.wait_for_timeout(400)
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.click('[data-a=sub][data-v=tour]');pg.wait_for_timeout(200)
    pg.click('[data-a=homehelp]');pg.wait_for_timeout(200);tx=pg.inner_text('.sheet')
    print('Einführung: Anleitung','Zum Home-Bildschirm' in tx,'Schliessen',pg.locator('.sheet [data-a=shclose].btn').count()==1)
    pg.click('.sheet [data-a=shclose].btn');pg.wait_for_timeout(200);print('zu',pg.locator('.sheet').count()==0)
    c.close()
    c,pg=page(b,IOS,app=True);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload();pg.wait_for_timeout(400)
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.click('[data-a=sub][data-v=tour]');pg.click('[data-a=homehelp]');pg.wait_for_timeout(200)
    print('als App: läuft bereits','läuft bereits als App' in pg.inner_text('.sheet'));c.close()
    # Grosse Schrift, schmales iPhone: nichts ragt hinaus
    c,pg=page(b,IOS,w=320,fs=40)
    r=pg.evaluate("()=>{var W=document.documentElement.clientWidth,o=[];document.querySelectorAll('#app *').forEach(function(e){var b=e.getBoundingClientRect();if(b.width&&(b.right>W+1||b.left<-1))o.push(e.className||e.tagName)});return o}")
    print('Schrift 40: nichts ragt hinaus',r==[],r[:3]);pg.screenshot(path='/tmp/claude-0/run/home40.png');c.close()
    b.close()
print(errs)
