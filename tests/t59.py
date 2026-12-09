# Schriften lokal: Atkinson Hyperlegible, Quicksand, Baloo 2 kommen aus fonts/, keine Anfrage an Google (index.html und antwort.html)
from playwright.sync_api import sync_playwright
import os
errs=[];ext=[]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800})
    c.on('request',lambda r:ext.append(r.url) if ('googleapis' in r.url or 'gstatic' in r.url) else None)
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload()
    pg.evaluate("document.fonts.ready");pg.wait_for_timeout(800)
    st=pg.evaluate("""()=>{var r={};document.fonts.forEach(function(f){var k=f.family.replace(/["']/g,'')+' '+f.weight;if(f.status==='loaded')r[k]=1});return Object.keys(r).sort()}""")
    print('geladen:',st)
    print('Fliesstext Atkinson',pg.evaluate("document.fonts.check('400 16px \"Atkinson Hyperlegible\"')") and any(k.startswith('Atkinson Hyperlegible 400') for k in st))
    print('Titel Baloo 2',any(k.startswith('Baloo 2') for k in st),'Überschrift Quicksand',pg.evaluate("()=>{var h=document.createElement('h2');h.textContent='Äpfel';document.body.appendChild(h);return document.fonts.load('700 20px Quicksand','Äpfel').then(function(l){h.remove();return l.length>0})}"))
    p2=c.new_page();p2.on('pageerror',lambda e:errs.append(str(e)));p2.goto('file://'+os.getcwd()+'/antwort.html?an=Migros');p2.evaluate("document.fonts.ready");p2.wait_for_timeout(500)
    print('Antwort-Seite Atkinson',p2.evaluate("document.fonts.check('400 18px \"Atkinson Hyperlegible\"')"))
    print('keine Anfrage an Google',ext==[],ext[:2])
    print('Lizenz vorhanden',os.path.exists('fonts/OFL.txt'),'Dienst-Arbeiter speichert Schriften',"fonts/fonts.css" in open('sw.js').read())
    print(errs)
    b.close()
