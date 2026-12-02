# Aktionen aus Prospekten (deals.json, gemockt)
from playwright.sync_api import sync_playwright
import os,json,threading,http.server,functools,socketserver
errs=[]
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=os.getcwd())
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=socketserver.TCPServer(('127.0.0.1',0),functools.partial(Q,directory=os.getcwd()));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
D={'updated':'2026-12-01','deals':[{'chain':'Migros','product':'Rapsöl','price':3.95,'normal':5.5,'qty':1,'unit':'lt','from':'2026-11-01','to':'2099-12-31'},{'chain':"Otto's",'product':'De Cecco Teigwaren Spaghetti, Penne oder Farfalle 1 kg','price':3.5,'normal':5.9,'qty':1,'unit':'kg','from':'2026-11-01','to':'2099-12-31'},{'chain':'Tela','product':'Tela Toilettenpapier 24 Rollen','price':9.9,'normal':14.9,'qty':24,'unit':'Stk.','from':'2026-11-01','to':'2099-12-31'},{'chain':'Coop','product':'Butter','price':2.2,'normal':3.1,'qty':250,'unit':'g','from':'2026-01-01','to':'2026-01-02'}]}
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/deals.json',lambda r:r.fulfill(status=200,content_type='application/json',body=json.dumps(D)))
    pg.goto('http://127.0.0.1:%d/index.html'%port);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{newsSeen:'n25',greet:'off',dm:'manual'},items:[{id:'a',name:'Rapsöl',qty:1,unit:'lt',fire:true},{id:'b',name:'Pasta',qty:1,unit:'Stk.',fire:true},{id:'c',name:'WC-Papier',qty:1,unit:'Stk.',fire:true}]}))");pg.reload();pg.wait_for_timeout(600)
    a0=pg.inner_text('#app');print('fire hint/banner','Rapsöl' in a0,'pasta→teigwaren','Pasta' in a0 and '41%' in a0)
    pg.click('[data-a=dealsopen]');print('banner opens details','3.50' in pg.inner_text('.sheet') and 'Otto' in pg.inner_text('.sheet'));pg.click('.sheet [data-a=shclose] >> nth=-1')
    pg.click('.card [data-fire] >> nth=1');print('fire opens details',pg.locator('.sheet [data-a=dealwatch]').count());pg.click('.sheet [data-a=shclose] >> nth=-1')
    pg.click('#hamb');pg.click('.menu [data-v=deals]');a=pg.inner_text('#app')
    print('ext shown','aus Prospekt' in a,'expired hidden','Butter · Coop' not in a,'stand','Stand' in a,'no demo','Beispieldaten' not in a)
    c.close();b.close()
srv.shutdown()
print(errs)
