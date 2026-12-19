# Hinweis «Produkt wartet auf seinen Laden»: ✕ blendet ihn dauerhaft aus, Schalter unter Darstellung, Hilfe-Suche (19.12.)
from playwright.sync_api import sync_playwright
import os
errs=[]
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':850});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,hq:1,tq:1,vq:1},set:{greet:'off',news:false,gps:'off'},items:[{id:'a',name:'Batterie',qty:1,unit:'',stores:['Migros']},{id:'b',name:'Milch',qty:1,unit:''}]}))");pg.reload();pg.wait_for_timeout(700)
    t0=pg.inner_text('#app');print('1 Hinweis da',('wartet auf seinen Laden' in t0),'✕ da',pg.locator('[data-a=waitoff]').count())
    pg.click('[data-a=waitoff]');pg.wait_for_timeout(300)
    print('2 nach ✕ weg','wartet auf seinen Laden' not in pg.inner_text('#app'),'gespeichert',st(pg)['set'].get('waitHint'))
    pg.reload();pg.wait_for_timeout(600);print('3 nach Neuladen bleibt weg','wartet auf seinen Laden' not in pg.inner_text('#app'))
    # Schalter in Einstellungen → Darstellung
    pg.click('#hamb');pg.fill('#msq','wartet auf Laden');pg.wait_for_timeout(400)
    print('4 Hilfe-Suche Treffer',pg.locator('#msres [data-a=hgo]').count())
    pg.locator('#msres [data-a=hgo]').first.click();pg.wait_for_timeout(900)
    print('  Schalter da',pg.locator('[data-chk=waitHint]').count(),'aus',not pg.locator('[data-chk=waitHint]').is_checked())
    pg.click('[data-chk=waitHint]');pg.wait_for_timeout(200);print('5 wieder an gespeichert',st(pg)['set'].get('waitHint'))
    pg.evaluate("document.querySelector('[data-a=nav][data-v=list]')&&document.querySelector('[data-a=nav][data-v=list]').click()");pg.wait_for_timeout(300)
    pg.reload();pg.wait_for_timeout(600);print('  Hinweis wieder da','wartet auf seinen Laden' in pg.inner_text('#app'))
print(errs)
