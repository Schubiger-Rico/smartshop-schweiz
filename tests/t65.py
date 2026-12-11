# Kurzer Einstieg: Name + Schrift auf einem Bildschirm, «Mühe mit Sehen oder Koordination?» als Knopf, dann direkt zur Liste (Ansicht Einfach).
# Später: Führung als ruhige Zeile, Hand-Frage beim ersten Mengen-Fenster, «Mehr Funktionen?» ab dem 3. Öffnen. Bestehende Nutzer sehen nichts davon.
from playwright.sync_api import sync_playwright
import os,json,time
APP='file://'+os.getcwd()+'/index.html'
errs=[];OKS=[]
def ok(n,v):print(n,v);OKS.append((n,v))
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('sebu.v1')") or '{}')
def put(pg,f):pg.evaluate("f=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));(new Function('s',f))(s);localStorage.setItem('sebu.v1',JSON.stringify(s))}",f)
def nogreet(pg):
    if pg.locator('#greet').count():pg.click('#greet');pg.wait_for_timeout(100)
with sync_playwright() as p:
    b=p.chromium.launch()
    def fresh():
        c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(APP);pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300);return c,pg
    # 1) ein Bildschirm: Name + Schrift + Knopf Leichter bedienen
    c,pg=fresh()
    tx=pg.inner_text('#app')
    ok('Name und Schrift zusammen',pg.locator('#onn').count()==1 and pg.locator('[data-a=fsup]').count()==1 and 'Schriftgrösse' in tx)
    ok('Keine Hand-/Ansicht-/Führungsfrage',pg.locator('[data-a=onhand],[data-a=onview],[data-a=ontour]').count()==0)
    pg.fill('#onn','Eva');pg.click('[data-a=fsup]');pg.click('[data-a=fsup]');pg.wait_for_timeout(100)
    ok('Schrift grösser, Name bleibt',st(pg)['set']['fs']==20 and pg.input_value('#onn')=='Eva')
    pg.click('[data-a=onacc][data-v="1"]');ok('Leichter bedienen: Auswahl',pg.locator('[data-chk^=ax]').count()>=2)
    pg.click('[data-a=onaccok]');ok('Zurück zur Begrüssung',pg.input_value('#onn')=='Eva')
    pg.click('[data-a=onname]');pg.wait_for_timeout(200);nogreet(pg)
    s=st(pg);ok('Direkt zur Liste',s['ob']['done'] and pg.locator('#dn').count()==1)
    ok('Ansicht Einfach',s['set']['view']=='simple' and s['ob'].get('hq')==0 and s['ob'].get('vq')==0 and s['ob'].get('tq')==0)
    ok('Zeile Führung',pg.locator('#tourban').count()==1 and pg.locator('#viewban').count()==0)
    pg.click('[data-a=tourban]');pg.wait_for_timeout(300)
    ok('Führung startet',st(pg)['ob']['tq']==1 and pg.locator('.tc').count()>0)
    pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    ok('Zeile Führung danach weg',pg.locator('#tourban').count()==0)
    # 2) Hand-Frage beim ersten Mengen-Fenster
    pg.click('#dn');pg.fill('#dn','Mehl');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(200)
    ok('Hand-Frage im Mengen-Fenster',pg.locator('#qhand').count()==1)
    pg.fill('#qm','3');pg.click('[data-a=qhand][data-v=left]');pg.wait_for_timeout(200)
    s=st(pg);ok('Linke Hand gespeichert, Räder links, Menge bleibt',s['set']['hand']=='left' and s['ob']['hq']==1 and pg.locator('.wheels.left').count()>=1 and pg.input_value('#qm')=='3' and pg.locator('#qhand').count()==0)
    pg.click('[data-a=qtyok]');pg.wait_for_timeout(150);pg.click('[data-a=add]');pg.wait_for_timeout(150)
    pg.click('#dn');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(150)
    ok('Nur einmal gefragt',pg.locator('.sheet #qm').count()==1 and pg.locator('#qhand').count()==0)
    c.close()
    # 3) ✕ bei Führung und Hand-Frage
    c,pg=fresh();pg.click('[data-a=onname]');pg.wait_for_timeout(200);nogreet(pg)
    pg.click('[data-a=tourbanx]');pg.wait_for_timeout(150)
    ok('Führung ✕: Hinweis auf Einstellungen','Einführung' in pg.inner_text('#toast') and pg.locator('#tourban').count()==0)
    pg.click('#dn');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(150);pg.click('[data-a=qhandx]');pg.wait_for_timeout(150)
    s=st(pg);ok('Hand ✕: rechts bleibt, nicht mehr fragen',s['set']['hand']=='right' and s['ob']['hq']==1 and pg.locator('#qhand').count()==0)
    # 4) «Mehr Funktionen?» erst ab dem 3. Öffnen (Neuladen innert 10 Min. zählt nicht)
    pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    ok('Neuladen gleich danach zählt nicht',st(pg)['ob']['opens']==1 and pg.locator('#viewban').count()==0)
    put(pg,"s.ob.lastOpen=Date.now()-11*60000");pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    ok('2. Öffnen: noch nichts',st(pg)['ob']['opens']==2 and pg.locator('#viewban').count()==0)
    put(pg,"s.ob.lastOpen=Date.now()-11*60000");pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    ok('3. Öffnen: Angebot',st(pg)['ob']['opens']==3 and pg.locator('#viewban').count()==1)
    pg.click('[data-a=viewpick]');pg.wait_for_timeout(200)
    ok('Selbst wählen: Einstellungen Einkaufsliste',pg.locator('[data-a=viewmode]').count()==3 and st(pg)['ob']['vq']==1)
    c.close()
    c,pg=fresh();pg.click('[data-a=onname]');pg.wait_for_timeout(200);nogreet(pg);pg.click('[data-a=tourbanx]')
    put(pg,"s.ob.opens=2;s.ob.lastOpen=Date.now()-11*60000");pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    pg.click('[data-a=viewmore]');pg.wait_for_timeout(200)
    s=st(pg);ok('Mehr zeigen: Umfänglich',s['set']['view']=='full' and s['ob']['vq']==1 and pg.locator('#viewban').count()==0 and 'Einfach' in pg.inner_text('#toast'))
    c.close()
    c,pg=fresh();pg.click('[data-a=onname]');pg.wait_for_timeout(200);nogreet(pg);pg.click('[data-a=tourbanx]')
    put(pg,"s.ob.opens=2;s.ob.lastOpen=Date.now()-11*60000");pg.reload();pg.wait_for_timeout(300);nogreet(pg)
    pg.click('[data-a=viewbanx]');pg.wait_for_timeout(150)
    ok('Mehr Funktionen ✕',st(pg)['ob']['vq']==1 and st(pg)['set']['view']=='simple' and pg.locator('#viewban').count()==0)
    c.close()
    # 5) bestehende Nutzer: keine neuen Hinweise, Ansicht bleibt; Begrüssung wiederholen ändert die Ansicht nicht
    c,pg=fresh();pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,name:'Rico'},set:{greet:'off',news:false,view:'full'},items:[]}))");pg.reload();pg.wait_for_timeout(300)
    s=st(pg);ok('Bestehend: nichts Neues',s['ob'].get('hq')==1 and s['ob'].get('tq')==1 and s['ob'].get('vq')==1 and pg.locator('#tourban,#viewban').count()==0)
    pg.click('#dn');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(150);ok('Bestehend: keine Hand-Frage',pg.locator('#qhand').count()==0)
    pg.click('[data-a=shclose]');pg.click('#hamb');pg.click('[data-a=nav][data-v=settings]');pg.click('#setmore') if pg.locator('[data-a=sub][data-v=tour]').count()==0 else None
    pg.click('[data-a=sub][data-v=tour]');pg.click('[data-a=ob]');pg.wait_for_timeout(200)
    ok('Begrüssung wiederholen: kurzer Bildschirm',pg.input_value('#onn')=='Rico' and pg.locator('[data-a=fsup]').count()==1)
    pg.click('[data-a=onname]');pg.wait_for_timeout(200)
    ok('Wiederholen: Ansicht bleibt, Führungszeile',st(pg)['set']['view']=='full' and pg.locator('#tourban').count()==1)
    c.close()
    # 6) alter halber Einstieg (z. B. bei «Ansicht» stehen geblieben) → kurzer Bildschirm
    c,pg=fresh();pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:false,ph:'view'}}))");pg.reload();pg.wait_for_timeout(300)
    ok('Alter Zwischenstand: Name-Bildschirm',pg.locator('#onn').count()==1 and pg.locator('[data-a=onview]').count()==0)
    c.close()
    b.close()
bad=[n for n,v in OKS if not v]
print('FEHLER:',bad) if bad else None
print(errs if not bad else ['Fehler']+bad)
