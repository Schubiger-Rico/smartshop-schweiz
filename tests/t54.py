# Grosse/kleine Schrift und schmale/breite Handys: im Kopf, beim Einkauf (💳 🅿️ ⏹), Liste, Menü und Einstellungen ragt nichts aus dem Bild,
# keine Kopf-Knöpfe überlappen, Beschriftungen bleiben in ihren Knöpfen
from playwright.sync_api import sync_playwright
import os,time
errs=[];bad=[]
CHK="""()=>{var W=document.documentElement.clientWidth,o=[];
function inScroll(e){for(var p=e.parentElement;p&&p!==document.body;p=p.parentElement){var x=getComputedStyle(p).overflowX;if(x==='auto'||x==='scroll'||x==='hidden')return true}return false}
document.querySelectorAll('body *').forEach(function(e){if(e.offsetParent===null||e.closest('#greet'))return;var b=e.getBoundingClientRect();if(!b.width)return;
 if((b.right>W+1||b.left<-1)&&!inScroll(e))o.push('raus:'+(e.dataset.a||e.id||e.className||e.tagName).toString().slice(0,30));
 if(e.tagName==='BUTTON'&&e.id!=='hamb'&&getComputedStyle(e).textOverflow!=='ellipsis'){var r=document.createRange();r.selectNodeContents(e);var q=r.getBoundingClientRect();if(q.width&&(q.left<b.left-2||q.right>b.right+2))o.push('Text>Knopf:'+(e.dataset.a||e.textContent).slice(0,20))}});
var bs=[].slice.call(document.querySelectorAll('header button,.hrow button,.topbar button')).filter(function(e){return e.offsetParent!==null&&!e.closest('.menu')});
for(var i=0;i<bs.length;i++)for(var j=i+1;j<bs.length;j++){var a=bs[i].getBoundingClientRect(),c=bs[j].getBoundingClientRect();if(a.left<c.right-2&&c.left<a.right-2&&a.top<c.bottom-2&&c.top<a.bottom-2&&!bs[i].contains(bs[j])&&!bs[j].contains(bs[i]))o.push('überlappt')}
if(document.documentElement.scrollWidth>W)o.push('waagrecht scrollbar');
var h=document.querySelector('#hamb');if(!h||!h.getBoundingClientRect().width)o.push('⋮ fehlt');
return [...new Set(o)]}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (320,390,430):
      for fs in (10,16,22,28,34,40):
        for var in ('shop','normal'):
          pg=b.new_page(viewport={'width':w,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
          pg.goto('file://'+os.getcwd()+'/index.html')
          st={'ob':{'done':True},'set':{'greet':'off','fs':fs,'park':'easypark'},'cards':[{'id':'c1','name':'Cumulus','store':'Migros','code':'2099123456786'}],
              'items':[{'id':'a','name':'Milch','qty':1,'unit':'l'},{'id':'b','name':'Vollkorn-Toastbrot extra gross','qty':2,'unit':'Stk','urg':1}]}
          if var=='shop': st['shop']={'store':'Migros Hauptbahnhof','chain':'Migros','t':int(time.time()*1000)}
          pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",st);pg.reload();pg.wait_for_timeout(300)
          for x in pg.evaluate(CHK): bad.append((w,fs,var,'Liste',x))
          pg.click('#hamb');pg.wait_for_timeout(150)
          for x in pg.evaluate(CHK): bad.append((w,fs,var,'Menü',x))
          pg.locator('[data-v=settings]').first.click();pg.wait_for_timeout(250)
          for x in pg.evaluate(CHK): bad.append((w,fs,var,'Einstellungen',x))
          pg.close()
    b.close()
for x in bad: print(x)
print('Fälle mit Fehler:',len(bad))
print(errs if not bad else ['Darstellungsfehler'])
