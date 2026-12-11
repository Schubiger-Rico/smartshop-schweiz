# Übersichtlicher: nur ein ruhiger Hinweis auf der Liste (der nächste nach ✕), «Einzeln wählen» zugeklappt (Hilfe-Suche, Führung)
from playwright.sync_api import sync_playwright
import os,json
APP='file://'+os.getcwd()+'/index.html'
errs=[];OKS=[]
def ok(n,v):print(n,v);OKS.append((n,v))
def quiet(pg):return pg.evaluate("""()=>{var o=[];if(document.querySelector('[data-a=dealx]'))o.push('deal');if(document.querySelector('.remban'))o.push('rem');if(document.querySelector('[data-a=newsopen]'))o.push('news');if(document.querySelector('#tourban'))o.push('tour');return o}""")
SETUP="""(a)=>{var d=new Date(),e=new Date(Date.now()+5*864e5),f=function(x){return x.toISOString().slice(0,10)};
var s={ob:{done:true,name:'Rico',hq:1,tq:0,vq:1},set:{greet:'off',newsSeen:'n50',dm:'auto',rem:{open:true,start:false,end:false,always:a}},
items:[{id:'a',name:'Milch',qty:1,unit:'l',fire:true},{id:'c',name:'Mehl',qty:1,unit:'kg',stores:['Coop'],cat:'m3',rem:{open:true,start:false,end:false,always:a}}],
deals:[{product:'Milch',chain:'Migros',price:1,normal:2,from:f(d),to:f(e),own:true}]};localStorage.setItem('sebu.v1',JSON.stringify(s))}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate(SETUP,False);pg.reload();pg.wait_for_timeout(400)
    ok('Nur ein Hinweis: zuerst Aktion',quiet(pg)==['deal'])
    pg.click('[data-a=dealx]');pg.wait_for_timeout(150)
    ok('Nach ✕: Erinnerung',quiet(pg)==['rem'])
    pg.click('[data-a=remx]');pg.wait_for_timeout(150)
    ok('Nach ✕: Neuheiten',quiet(pg)==['news'])
    pg.click('[data-a=newsok]');pg.wait_for_timeout(150)
    ok('Nach ✕: Führung',quiet(pg)==['tour'])
    pg.click('[data-a=tourbanx]');pg.wait_for_timeout(150)
    ok('Danach ruhig',quiet(pg)==[])
    pg.reload();pg.wait_for_timeout(400)
    ok('Nächstes Öffnen: Aktion wieder (einzeln)',quiet(pg)==['deal'])
    # «Dauernd»-Erinnerung (ohne ✕) bleibt zusätzlich stehen
    pg.evaluate(SETUP,True);pg.reload();pg.wait_for_timeout(400)
    q=quiet(pg);ok('Dauernde Erinnerung bleibt, dazu ein Hinweis',q==['deal','rem'] and pg.locator('[data-a=remx]').count()==0)
    pg.click('[data-a=dealx]');pg.wait_for_timeout(150)
    ok('… nach ✕ kommt der nächste dazu',quiet(pg)==['rem','news'])
    c.close()
    # Hilfe-Suche: «Einzeln wählen» springt zum zugeklappten Knopf
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,view:'full'}}))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');pg.fill('#msq','einzeln');pg.wait_for_timeout(300)
    hits=pg.locator('#msres .hres').all_inner_texts();print(hits[:3])
    pg.click('#msres .hres >> nth=0');pg.wait_for_timeout(500)
    ok('Hilfe-Suche «einzeln» → Knopf hervorgehoben',pg.locator('#lione.hl').count()==1)
    # Ausgeblendeter Knopf (❗ aus): Hilfe-Suche öffnet «Einzeln wählen» beim Schalter
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.view='manual';s.set.show={urg:false};localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');pg.fill('#msq','Notfall');pg.wait_for_timeout(300)
    print(pg.locator('#msres .hres').all_inner_texts()[:3])
    pg.click('#msres .hres >> nth=0');pg.wait_for_timeout(600)
    ok('Ausgeblendet: Schalter sichtbar und markiert',pg.locator('[data-chk=v_urg]').count()==1 and pg.locator('.row.hl [data-chk=v_urg], .hl[data-chk=v_urg]').count()>=1)
    c.close()
    # Einstellungen-Führung: Schritt «❗ Notfall» klappt «Einzeln wählen» selbst auf
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP)
    seen={}
    for i in range(0,40):
        pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,t:{w:'set',i:%d}},set:{greet:'off',news:false,view:'full'}}))"%i);pg.reload();pg.wait_for_timeout(120)
        pg.evaluate("var x=document.createElement('button');x.dataset.a='tour';x.dataset.v='resume';x.id='rz';document.body.appendChild(x)");pg.click('#rz');pg.wait_for_timeout(150)
        tx=pg.inner_text('.tc .card') if pg.locator('.tc .card').count() else ''
        if '▸ Einzeln wählen' in tx:seen['lione']=pg.locator('#lione.hl').count()==1
        if '❗ Notfall: Dringende' in tx:seen['urg']=pg.locator('.row.hl [data-chk=v_urg]').count()==1
        if len(seen)==2:break
    ok('Führung: «Einzeln wählen» und Schalter darin',seen.get('lione') and seen.get('urg'))
    if not(seen.get('lione') and seen.get('urg')):print(seen)
    c.close()
    b.close()
bad=[n for n,v in OKS if not v]
print('FEHLER:',bad) if bad else None
print(errs if not bad else ['Fehler']+bad)
