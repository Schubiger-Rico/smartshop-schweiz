# Geteiltes Liste: gleichzeitige Änderungen gehen nicht verloren, Hinweis bei Sendefehler (Firebase gemockt)
from playwright.sync_api import sync_playwright
import os,json
store={};fail={'B':False}
def mk(who):
    def handler(route):
        r=route.request;k=r.url.split('/lists/')[1]
        if r.method=='PUT':
            if fail.get(who):route.fulfill(status=500,body='{}');return
            store[k]=r.post_data;route.fulfill(status=200,body=r.post_data,content_type='application/json')
        else:route.fulfill(status=200,body=store.get(k,'null'),content_type='application/json')
    return handler
errs=[]
def qty(pg,name):
    return pg.evaluate("n=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));var i=s.items.find(x=>x.name===n);return i?i.qty:null}",name)
def names(pg):
    return sorted(pg.evaluate("()=>JSON.parse(localStorage.getItem('sebu.v1')).items.map(x=>x.name)"))
def setq(pg,name,q):
    pg.locator('.card[data-swk=i]',has_text=name).locator('[data-a=qty]').click();pg.wait_for_timeout(300);pg.fill('#qm',str(q));pg.click('[data-a=qtyok]')
def toshare(pg):
    pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.evaluate("document.querySelector('[data-a=sub][data-v=share]')||document.getElementById('setmore').click()");pg.click('[data-a=sub][data-v=share]')
def tolist(pg):
    pg.click('#hamb');pg.click('[data-a=nav][data-v=list]')
with sync_playwright() as p:
    b=p.chromium.launch();pgs=[]
    for who in 'AB':
        c=b.new_context(viewport={'width':390,'height':760});c.route('https://fake-rtdb.firebasedatabase.app/**',mk(who));pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pgs.append(pg)
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{fbUrl:'https://fake-rtdb.firebasedatabase.app',greet:'off',news:false}}))");pg.reload()
    a,bb=pgs
    a.fill('#dn','Milch');a.click('[data-a=add]');a.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()");a.fill('#dn','Eier');a.click('[data-a=add]');a.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()")
    toshare(a);a.click('[data-a=sharenew]');a.wait_for_timeout(1500);code=a.inner_text('.ban div[style*=font-size]')
    toshare(bb);bb.fill('#shc',code);bb.click('[data-a=sharejoin]');bb.wait_for_timeout(1500);tolist(bb);tolist(a)
    # gleichzeitig: A ändert Menge Milch, B fügt Brot hinzu
    setq(a,'Milch',2);bb.fill('#dn','Brot');bb.click('[data-a=add]');bb.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()");a.wait_for_timeout(7000);bb.wait_for_timeout(500)
    print('A',names(a),qty(a,'Milch'),'B',names(bb),qty(bb,'Milch'))
    ok1=names(a)==names(bb)==['Brot','Eier','Milch'] and qty(a,'Milch')==2 and qty(bb,'Milch')==2
    # B kann nicht senden, ändert Menge Eier; A ändert inzwischen Milch
    fail['B']=True;setq(bb,'Eier',6);bb.wait_for_timeout(1500);setq(a,'Milch',5);bb.wait_for_timeout(7000)
    warn=bb.locator('#sharewarn').count();print('B warn',warn,'B eier',qty(bb,'Eier'),'B milch',qty(bb,'Milch'))
    ok2=warn==1 and qty(bb,'Eier')==6 and qty(bb,'Milch')==5
    fail['B']=False;bb.wait_for_timeout(7000);a.wait_for_timeout(6000)
    print('after reconnect A eier',qty(a,'Eier'),'A milch',qty(a,'Milch'),'B warn',bb.locator('#sharewarn').count())
    ok3=qty(a,'Eier')==6 and qty(a,'Milch')==5 and bb.locator('#sharewarn').count()==0
    print('ok',ok1,ok2,ok3)
    b.close()
print(errs)
