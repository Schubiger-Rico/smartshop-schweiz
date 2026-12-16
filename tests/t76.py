# Produkte des Ladens zuoberst: im erkannten Laden stehen Produkte mit diesem Laden zuoberst (unter Dringend), Schalter, Hilfe-Suche, Neuheit n59
from playwright.sync_api import sync_playwright
import os, json
errs=[]
def names(pg): return pg.evaluate("()=>[].map.call(document.querySelectorAll('.card:not(.done) .nm'),e=>e.textContent.trim())")
def setst(pg,**kw):
    d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':dict({'greet':'off','news':False,'gps':'auto','gpsLive':False,'view':'full'},**kw.get('set',{})),
       'mine':[{'name':'Landi','chain':'Landi','lat':47.0101,'lon':8.0,'r':80}],
       'items':[{'id':'a','name':'Äpfel','qty':1,'unit':'Stk','cat':'m0','sub':'m0s0'},
                {'id':'b','name':'Abdeckvlies','qty':1,'unit':'Stk','stores':['Landi'],'cat':'m17','sub':'m17s0'},
                {'id':'c','name':'Brot','qty':1,'unit':'Stk','cat':'m3'},
                {'id':'d','name':'Milch','qty':1,'unit':'l','stores':['Coop'],'cat':'m1'},
                {'id':'e','name':'Medikament','qty':1,'unit':'Stk','urg':True,'cat':'m12'}]}
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(1500)
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':47.0101,'longitude':8.0,'accuracy':10},permissions=['geolocation'])
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.wait_for_timeout(500)
    setst(pg)
    pg.evaluate("document.querySelector('[data-a=gpsrefresh]')&&document.querySelector('[data-a=gpsrefresh]').click()");pg.wait_for_timeout(2500)
    n=names(pg);print('Landi erkannt:',pg.evaluate("document.body.innerText.indexOf('Landi')>-1"),n)
    print('  Dringend zuoberst',n[:1]==['Medikament'],'· Abdeckvlies direkt danach',n[1].startswith('Abdeckvlies'),'· Milch (Coop) nicht sichtbar','Milch' not in n)
    # Schalter aus: nach Kategorie
    setst(pg,set={'shopFirst':False})
    pg.evaluate("document.querySelector('[data-a=gpsrefresh]')&&document.querySelector('[data-a=gpsrefresh]').click()");pg.wait_for_timeout(2500)
    n=names(pg);print('Schalter aus:',n,'Abdeckvlies nicht zuoberst',not n[1].startswith('Abdeckvlies'))
    # Einstellungen: Schalter da, Hilfe-Suche, Neuheit
    setst(pg)
    pg.evaluate("document.querySelector('[data-a=nav][data-v=settings]')&&0")
    s=pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
    pg.evaluate("()=>{var b=document.createElement('button');b.setAttribute('data-a','nav');b.setAttribute('data-v','settings');document.body.appendChild(b);b.click();b.remove()}");pg.wait_for_timeout(300)
    pg.evaluate("()=>{var b=document.createElement('button');b.setAttribute('data-a','sub');b.setAttribute('data-v','liste');document.body.appendChild(b);b.click();b.remove()}");pg.wait_for_timeout(300)
    print('Schalter in Einstellungen:',pg.locator('[data-chk=shopFirst]').count()==1,'an',pg.locator('[data-chk=shopFirst]').is_checked())
    pg.locator('[data-chk=shopFirst]').click();pg.wait_for_timeout(200)
    print('  ausgeschaltet gespeichert',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.shopFirst")==False)
    print('Neuheit n59:',pg.evaluate("document.documentElement.innerHTML.indexOf('n59')>-1"))
    print(errs)
