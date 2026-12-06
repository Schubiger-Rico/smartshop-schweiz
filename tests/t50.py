# UX 06.12.: grössere Tippflächen, Wort nicht mitten getrennt, Link-Farbe, Grammatik, leere «Letzte Produkte»
from playwright.sync_api import sync_playwright
import os,json
errs=[]
ST={'ob':{'done':True},'set':{'greet':'off','news':False,'newsSeen':'n99'},'items':[{'id':'a','name':'Milch','qty':2,'unit':'l','stores':['Coop']},{'id':'b','name':'Brot','qty':1,'unit':'Stk.'},{'id':'c','name':'Tomaten','qty':4,'unit':'Stk.','urg':True}]}
HIT="""sel=>{var e=document.querySelector(sel);if(!e)return 'fehlt';var r=e.getBoundingClientRect(),cx=r.left+r.width/2,res=[];
 [[cx,r.top-4],[cx,r.bottom+4]].forEach(function(p){var h=document.elementFromPoint(p[0],p[1]);res.push(!!h&&(h===e||e.contains(h)))});return res}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for fs in [18,26]:
        st=json.loads(json.dumps(ST));st['set']['fs']=fs
        c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",st);pg.reload();pg.wait_for_timeout(400)
        print(fs,'✓ Tippfläche grösser',pg.evaluate(HIT,'.card [data-a=check]'),'☆',pg.evaluate(HIT,'.card [data-a=fav]'),'🛒',pg.evaluate(HIT,'.topbar [data-a=shopstart]'),'⋮',pg.evaluate(HIT,'#hamb'))
        print(fs,'Grammatik','1 Produkt wartet auf seinen Laden' in pg.inner_text('#app') or '2 Produkte warten' in pg.inner_text('#app'))
        print(fs,'leere Letzte ohne Box',pg.locator('.empty').count()==0)
        pg.click('.card [data-a=check] >> nth=-1');pg.wait_for_timeout(300);pg.click('.card [data-a=check] >> nth=0') if False else None
        c.close()
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",ST);pg.reload()
    pg.click('#hamb');pg.click('.menu [data-v=deals]');print('Link dunkelgrün',pg.eval_on_selector('#dlinks + .seg a','e=>getComputedStyle(e).color'))
    b.close()
print(errs)
