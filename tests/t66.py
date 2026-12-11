# Menü in Gruppen: Einkaufen / Unterwegs / Gemeinsam / Einstellungen + Test & Feedback, «Im Bau» zugeklappt
from playwright.sync_api import sync_playwright
import os,json
APP='file://'+os.getcwd()+'/index.html'
errs=[];OKS=[]
def ok(n,v):print(n,v);OKS.append((n,v))
def menu_items(pg):return pg.evaluate("""()=>Array.from(document.querySelectorAll('.menu > .mgh, .menu > .msep, .menu > button')).map(e=>e.classList.contains('mgh')?'#'+e.textContent:e.classList.contains('msep')?'—':(e.dataset.a==='more'?'more':e.dataset.v))""")
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ('light','dark'):
        c=b.new_context(viewport={'width':390,'height':844},color_scheme=scheme);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,dm:'auto'}}))");pg.reload();pg.wait_for_timeout(300)
        pg.click('#hamb');pg.wait_for_timeout(150)
        m=menu_items(pg)
        if scheme=='light':
            want=['#Einkaufen','list','lists','favs','deals','#Unterwegs','shops','cards','#Gemeinsam','teilen','recommend','—','settings','test','—','more']
            ok('Reihenfolge und Gruppen',m==want)
            if m!=want:print(m)
            pg.wait_for_timeout(500)
            ok('Menü ganz sichtbar (nicht abgeschnitten)',pg.evaluate("(()=>{var m=document.querySelector('.menu [data-a=more]');var r=m.getBoundingClientRect();var e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!e&&m.contains(e)})()"))
            ok('Im Bau zugeklappt',pg.locator('.menu [data-v=ideas]').count()==0 and '▸' in pg.inner_text('.menu [data-a=more]') and 'Im Bau' in pg.inner_text('.menu [data-a=more]'))
            pg.click('.menu [data-a=more]');pg.wait_for_timeout(100)
            ok('Im Bau aufgeklappt',[x for x in menu_items(pg) if x in('advice','ideas','events','stamm','kipro')]==['advice','ideas','events','stamm','kipro'] and '▾' in pg.inner_text('.menu [data-a=more]'))
            pg.click('.menu [data-v=ideas]');pg.wait_for_timeout(150)
            ok('Ideen öffnen',pg.locator('.menu').count()==0)
            pg.click('#hamb');pg.click('.menu [data-v=test]');pg.wait_for_timeout(150)
            ok('Test & Feedback direkt im Menü',pg.locator('[data-a=fbsend]').count()==1)
        # Kontrast der Überschrift (lesbar)
        col=pg.evaluate("()=>{var e=document.querySelector('.menu .mgh');return e?getComputedStyle(e).color:''}") if pg.locator('.menu .mgh').count() else ''
        if not col:
            pg.click('#hamb');pg.wait_for_timeout(100);col=pg.evaluate("getComputedStyle(document.querySelector('.menu .mgh')).color")
        ok('Überschrift sichtbar ('+scheme+')',col not in ('','rgba(0, 0, 0, 0)'))
        pg.screenshot(path='/tmp/claude-0/menu-'+scheme+'.png')
        c.close()
    # Aktionen aus und Favoriten aus: keine leere Überschrift, Rest bleibt
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,dm:'off'}}))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');m=menu_items(pg)
    ok('Aktionen aus: Gruppe ohne Aktionen',m[:4]==['#Einkaufen','list','lists','favs'] and 'deals' not in m)
    # Menü «minimal»: keine Überschriften
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.mode='minimal';localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');ok('Minimal: Überschriften versteckt',pg.locator('.menu .mgh').count()>0 and not pg.locator('.menu .mgh >> nth=0').is_visible())
    # Hilfe-Suche findet «Ideen» (unter «Im Bau») und klappt auf
    pg.evaluate("var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.mode='normal';localStorage.setItem('sebu.v1',JSON.stringify(s))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');pg.fill('#msq','Ideen');pg.wait_for_timeout(300)
    ok('Hilfe-Suche: Ideen',pg.locator('#msres [data-a=hgo]').count()>0)
    c.close()
    # iPhone-Höhe (Safari-Leisten): «Im Bau» antippen → neue Einträge sofort sichtbar, Menü endet im Bild
    for vh in (664,844):
        c=b.new_context(viewport={'width':390,'height':vh});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,dm:'auto'}}))");pg.reload();pg.wait_for_timeout(300)
        pg.click('#hamb');pg.wait_for_timeout(500)
        ok('Menü endet im Bild ('+str(vh)+')',pg.evaluate("document.querySelector('.menu').getBoundingClientRect().bottom<=innerHeight"))
        pg.click('.menu [data-a=more]');pg.wait_for_timeout(900)
        vis=pg.evaluate("""()=>{var m=document.querySelector('.menu').getBoundingClientRect();return ['advice','kipro'].map(function(v){var r=document.querySelector('.menu [data-v='+v+']').getBoundingClientRect();return r.top>=m.top-1&&r.bottom<=m.bottom+1&&r.bottom<=innerHeight})}""")
        ok('Im Bau: Ratgeber bis Premium-KI sofort sichtbar ('+str(vh)+')',vis==[True,True])
        ok('… Menü endet im Bild ('+str(vh)+')',pg.evaluate("document.querySelector('.menu').getBoundingClientRect().bottom<=innerHeight"))
        c.close()
    # Menü bleibt im Bild (iPhone, grosse Schrift, Menü «Gross»): rechtsbündig unter ⋮, auch wenn ⋮ danach verrutscht; beim Einkauf (⋮ links) nicht über den linken Rand
    IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
    INB="(()=>{var m=document.querySelector('.menu').getBoundingClientRect(),W=document.documentElement.clientWidth;return m.left>=0&&m.right<=W})()"
    for w,fs in ((393,24),(375,32),(430,28)):
        c=b.new_context(viewport={'width':w,'height':852},user_agent=IOS,color_scheme='dark');pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(APP);pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True},'set':{'greet':'off','news':False,'fs':fs,'mode':'gross','quick':'lists'},'items':[{'id':'a','name':'Mandeln gemahlen','qty':1,'unit':'Stk'}]});pg.reload();pg.wait_for_timeout(300)
        pg.click('#hamb');pg.wait_for_timeout(300)
        ok('Menü rechtsbündig unter ⋮ (%d/%d)'%(w,fs),pg.evaluate("(()=>{var m=document.querySelector('.menu').getBoundingClientRect(),h=document.querySelector('#hamb').getBoundingClientRect();return Math.abs(m.right-h.right)<=1&&Math.abs(m.top-h.bottom)<=1})()") and pg.evaluate(INB))
        pg.evaluate("document.querySelector('#hamb').parentElement.style.left='190px'");pg.wait_for_timeout(100)
        ok('… bleibt im Bild, wenn ⋮ verrutscht (%d/%d)'%(w,fs),pg.evaluate(INB))
        pg.evaluate("window.scrollTo(0,0);document.body.style.paddingBottom='2000px';window.scrollTo(0,40)");pg.wait_for_timeout(200)
        ok('… scrollt mit (%d/%d)'%(w,fs),pg.evaluate("Math.abs(document.querySelector('.menu').getBoundingClientRect().top-Math.max(8,document.querySelector('#hamb').getBoundingClientRect().bottom))<=1") and pg.evaluate(INB))
        c.close()
    c=b.new_context(viewport={'width':375,'height':760},user_agent=IOS);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},shop:{store:'Coop Bahnhof',t:Date.now()},set:{greet:'off',news:false,fs:30}}))");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hamb');pg.wait_for_timeout(300)
    ok('Einkauf: Menü im Bild',pg.evaluate("(()=>{var m=document.querySelector('.menu').getBoundingClientRect(),W=document.documentElement.clientWidth;return m.left>=7&&m.right<=W-7})()"))
    c.close()
    # Führung: Schritt «Ideen» klappt «Im Bau» auf, «Test» im Hauptmenü
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,dm:'auto'}}))");pg.reload();pg.wait_for_timeout(300)
    seen={}
    for i in range(18,42):
        pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,t:{w:'app',i:%d}},set:{greet:'off',news:false,dm:'auto'}}))"%i);pg.reload();pg.wait_for_timeout(150)
        pg.evaluate("var x=document.createElement('button');x.dataset.a='tour';x.dataset.v='resume';x.id='rz';document.body.appendChild(x)");pg.click('#rz');pg.wait_for_timeout(150)
        tx=pg.inner_text('.tc .card') if pg.locator('.tc .card').count() else ''
        line=tx.split('\n')[2] if tx.count('\n')>=2 else tx
        if line.startswith('Test und Feedback'):seen['test']=pg.locator('.menu [data-v=test].hl').count()==1 and pg.locator('.menu [data-v=advice]').count()==0
        if line.startswith('Im Bau'):seen['more']=pg.locator('.menu [data-a=more].hl').count()==1 and pg.locator('.menu [data-v=advice]').count()==0
        if line.startswith('Ideen:'):seen['ideas']=pg.locator('.menu [data-v=ideas].hl').count()==1
    ok('Führung: Test im Hauptmenü, Im Bau, Ideen darunter',seen.get('test') and seen.get('more') and seen.get('ideas'))
    if not (seen.get('test') and seen.get('more') and seen.get('ideas')):print(seen)
    c.close()
    b.close()
bad=[n for n,v in OKS if not v]
print('FEHLER:',bad) if bad else None
print(errs if not bad else ['Fehler']+bad)
