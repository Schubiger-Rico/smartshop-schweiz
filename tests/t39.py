# Kommende Aktionen: «ab Datum», kein 🔥-Hinweis vor Beginn
import json,datetime,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
d=datetime.date.today();iso=lambda x:(d+datetime.timedelta(days=x)).isoformat()
deals={"updated":iso(0),"deals":[{"chain":"Migros","product":"Rauchlachs","price":8.95,"normal":13.5,"qty":300,"unit":"g","from":iso(5),"to":iso(10)},
 {"chain":"Coop","product":"Butter","price":2,"normal":3,"qty":250,"unit":"g","from":iso(-1),"to":iso(3)}]}
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.getcwd()));threading.Thread(target=srv.serve_forever,daemon=True).start()
port=srv.server_address[1];E=[]
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:E.append(str(e)))
  pg.route('**/deals.json',lambda r:r.fulfill(body=json.dumps(deals),content_type='application/json'))
  st={"ob":{"done":True},"set":{"dm":"always","alim":"3","greet":"off","news":False},"items":[{"id":"a","name":"Rauchlachs","qty":1,"unit":"Stk.","done":False,"fire":True},{"id":"b","name":"Butter","qty":1,"unit":"Stk.","done":False,"fire":True}]}
  pg.add_init_script("localStorage.setItem('sebu.v1',JSON.stringify(%s))"%json.dumps(st))
  pg.goto('http://127.0.0.1:%d/index.html'%port);pg.wait_for_timeout(1200)
  ban=pg.locator('[data-a=dealsopen]').inner_text()
  assert 'Butter' in ban and 'Rauchlachs' not in ban,ban
  pg.click('#hamb');pg.click('.menu [data-v=deals]')
  pg.wait_for_timeout(400);html=pg.locator('#app').inner_text()
  assert 'Rauchlachs' in html and 'ab ' in html and 'beginnt in 5 Tagen' in html,html[:600]
  i1=html.index('Butter');i2=html.index('Rauchlachs · Migros');assert i1<i2
  print('ok')
  b.close()
print(E)
