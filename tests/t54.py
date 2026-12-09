# Einkauf mit grosser Schrift: 💳 🅿️ ⏹ werden nicht abgeschnitten (eigene Zeile unter dem Titel)
from playwright.sync_api import sync_playwright
import os,json,time
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for fs in (18,30,40):
        pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html')
        st={'ob':{'done':True},'set':{'greet':'off','fs':fs,'park':'easypark'},'cards':[{'id':'c1','name':'Cumulus','store':'Migros','code':'2099123456786'}],'shop':{'store':'Migros','chain':'Migros','t':int(time.time()*1000)},'items':[{'id':'a','name':'Milch','qty':1,'unit':'l'}]}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",st);pg.reload();pg.wait_for_timeout(600)
        r=pg.evaluate("""()=>{var W=document.documentElement.clientWidth,o=[];['[data-a=shopend]','.parkb','[data-a=card],[data-a=cardshow],.cardb','#hamb'].forEach(function(q){var e=document.querySelector(q);if(e){var b=e.getBoundingClientRect();o.push([q.slice(0,14),Math.round(b.right)<=W+1,Math.round(b.right)])}else o.push([q.slice(0,14),'fehlt'])});return [W,o,document.documentElement.scrollWidth<=W]}""")
        print('fs',fs,r)
        pg.close()
    b.close()
print(errs)
