# Test & Feedback: «Rückmeldung senden» öffnet eine E-Mail (mailto) mit dem Text; leer -> Hinweis
import os,urllib.parse
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload();pg.wait_for_timeout(400)
  pg.evaluate("()=>{document.querySelector('[data-a=menu]').click()}");pg.wait_for_timeout(200)
  pg.evaluate("()=>{var m=document.querySelector('[data-a=more]');if(m)m.click()}");pg.wait_for_timeout(200)
  pg.evaluate("()=>{document.querySelector('[data-a=nav][data-v=test]').click()}");pg.wait_for_timeout(300)
  print('buttons',pg.locator('[data-a=fbsend]').count()==1,pg.locator('[data-a=fbcopy]').count()==1)
  pg.click('[data-a=fbsend]');pg.wait_for_timeout(300);print('empty hint',pg.locator('text=Bitte zuerst etwas schreiben').count()>0)
  urls=[];pg.on('request',lambda r:urls.append(r.url))
  pg.fill('#fb','Super App, Räder top');pg.click('[data-a=fbsend]');pg.wait_for_timeout(500)
  m=[u for u in urls if u.startswith('mailto:')];q=urllib.parse.unquote(m[0]) if m else ''
  print('mailto',bool(m),'subject','subject=sEBU Rückmeldung' in q,'body','Super App, Räder top' in q)
  print(errs)
