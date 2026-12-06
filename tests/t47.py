# Neue Eingabe: zu = «🎤 Sprechen» + Feld; Feld antippen öffnet grossen Bereich mit Kacheln; bleibt nach ＋ offen (Fokus im Feld); «Fertig» schliesst
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for fs in [18,26]:
    c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("f=>localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,fs:f,view:'full'}}))",fs);pg.reload();pg.wait_for_timeout(400)
    v=lambda s:pg.locator(s).first.is_visible()
    print(fs,'closed: mic',v('.micb'),'field',v('#dn'),'no tiles',not v('.addtiles'),'no plus',not v('[data-a=add]'),'no Fertig',not v('[data-a=addclose]'))
    pg.click('#dn');pg.wait_for_timeout(200)
    print(fs,'open: tiles',v('.addtiles'),'cat',v('#catb'),'qty',v('[data-a=qty][data-id=draft]'),'plus',v('[data-a=add]'),'Fertig',v('[data-a=addclose]'),'mic hidden',not v('.micb'))
    pg.keyboard.type('Brot');pg.click('[data-a=add]');pg.wait_for_timeout(300)
    n=pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).items.length")
    print(fs,'added',n==1,'still open',v('.addtiles'),'focus in field',pg.evaluate("document.activeElement&&document.activeElement.id")=='dn','field empty',pg.input_value('#dn')=='')
    pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(400);print(fs,'qty sheet',pg.locator('#wq').count()==1);pg.click('button[data-a=shclose]');pg.wait_for_timeout(200)
    print(fs,'open after sheet',v('.addtiles'))
    pg.click('[data-a=addclose]');pg.wait_for_timeout(200);print(fs,'closed again',not v('.addtiles'),v('.micb'))
    pg.click('.micb');pg.wait_for_timeout(300);print(fs,'voice sheet',pg.locator('.sheet').count()>0)
    c.close()
  print(errs)
