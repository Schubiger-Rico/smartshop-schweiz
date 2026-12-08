# Sicherung laden: Teilen-Verknüpfung bleibt, Geräte-Kennung bleibt die eigene
from playwright.sync_api import sync_playwright
import os,json
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off'},share:{dev:'NEU'}}))");pg.reload()
    bak={'ob':{'done':True},'set':{'greet':'off','fbUrl':'https://x.firebasedatabase.app'},'items':[{'id':'a','name':'Milch','qty':1,'unit':'l'}],'share':{'code':'abc123','dev':'ALT','t':5}}
    pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.click('[data-a=sub][data-v=data]')
    pg.fill('#bk',json.dumps(bak));pg.click('[data-a=bkload]');pg.click('[data-a=doimport]');pg.wait_for_timeout(300)
    s=json.loads(pg.evaluate("localStorage.getItem('sebu.v1')"))
    print('code',s['share'].get('code'),'dev',s['share'].get('dev'),'fb',s['set'].get('fbUrl'),'items',len(s['items']))
    b.close()
print(errs)
