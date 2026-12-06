# Rezept: Zutaten einfügen (Menü, Erkennen, mehrere Zeilen ins Feld einfügen)
import os
from playwright.sync_api import sync_playwright
REZ="""Zutaten für 4 Personen:
• 200 g Mehl
• 3 Eier
• 2,5 dl Milch
• 1/2 TL Salz
• 1 Prise Muskat
• 2 EL Olivenöl
• 1 Zwiebel, fein gehackt
• 1–2 Knoblauchzehen
• ½ l Rahm
• 25 cl Weisswein
• Salz und Pfeffer
• 1 Dose Tomaten (400 g)"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload()
    pg.click('#hamb');pg.click('.menu [data-a=paste]');print('sheet',pg.locator('#pastetx').count())
    pg.click('[data-a=pastego]');print('empty stays',pg.locator('#pastetx').count())
    pg.fill('#pastetx',REZ);pg.click('[data-a=pastego]')
    l=pg.evaluate("Array.from(document.querySelectorAll('input[data-f=n]')).map(function(e){var i=e.dataset.vi;return e.value+'|'+document.querySelector('input[data-vi=\"'+i+'\"][data-f=q]').value+'|'+document.querySelector('input[data-vi=\"'+i+'\"][data-f=u]').value})")
    print(l)
    pg.click('[data-a=pasteedit]');print('back to text',pg.input_value('#pastetx')[:12]);pg.click('[data-a=pastego]')
    pg.click('[data-a=vdel][data-v="0"]')
    pg.click('[data-a=voiceadd]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).items.map(function(i){return i.name+' '+(i.qty||'')+' '+(i.unit||'')})");print(len(st),st[:4])
    # mehrere Zeilen direkt ins Feld einfügen
    pg.click('#dn');pg.evaluate("t=>{var d=document.querySelector('#dn');var dt=new DataTransfer();dt.setData('text/plain',t);d.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}))}","Butter 250 g\n2 Zitronen")
    pg.wait_for_timeout(200);print('paste sheet',pg.locator('input[data-f=n]').count(),pg.input_value('input[data-vi="0"][data-f=n]'),pg.input_value('input[data-vi="1"][data-f=n]'),pg.input_value('input[data-vi="0"][data-f=q]'),pg.input_value('input[data-vi="0"][data-f=u]'))
    # Text bleibt beim Neuzeichnen (z. B. Ladenerkennung nach Rückkehr)
    pg.mouse.click(5,5);pg.wait_for_timeout(200)
    pg.click('#hamb');pg.click('.menu [data-a=paste]');pg.fill('#pastetx','Butter\nMehl');pg.evaluate("window.scrollTo(0,0)")
    pg.evaluate("var b=document.createElement('button');b.dataset.a='ltab';b.dataset.v='food';b.id='zzb';document.querySelector('.sheet').appendChild(b)");pg.click('#zzb');pg.wait_for_timeout(200);print('redrawn',pg.locator('#zzb').count()==0)
    print('kept after redraw',repr(pg.input_value('#pastetx')))
    # Knopf «Einfügen»: Zwischenablage nur mit formatiertem Text (HTML, wie aus einem PDF)
    pg.evaluate('''()=>{navigator.clipboard.read=function(){return Promise.resolve([{types:['text/html'],getType:function(){return Promise.resolve(new Blob(['<p>250 g Butter</p><p>2 Zitronen<br>1 Bund Petersilie</p>'],{type:'text/html'}))}}])};navigator.clipboard.readText=function(){return Promise.resolve('')}}''')
    pg.click('[data-a=pasteclip]');pg.wait_for_timeout(300);print('html clip',repr(pg.input_value('#pastetx')))
    pg.evaluate('''()=>{navigator.clipboard.read=function(){return Promise.resolve([{types:['image/png'],getType:function(){}}])}}''')
    pg.fill('#pastetx','');pg.click('[data-a=pasteclip]');pg.wait_for_timeout(300);print('image hint',pg.locator('text=ein Bild, kein Text').count())
    # Einsetzen ins Textfeld: RTF und leere Zwischenablage
    pg.fill('#pastetx','');pg.evaluate('''()=>{var d=document.querySelector('#pastetx');var dt=new DataTransfer();dt.setData('text/rtf','{\\\\rtf1\\\\ansi{\\\\fonttbl\\\\f0 Helvetica;}\\\\f0 15g Butter\\\\par 25g Schalotte\\\\par}');d.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}))}''')
    print('rtf paste',repr(pg.input_value('#pastetx')))
    pg.fill('#pastetx','');pg.evaluate('''()=>{var d=document.querySelector('#pastetx');var dt=new DataTransfer();dt.setData('application/x-recipe','x');d.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}))}''')
    pg.wait_for_timeout(100);print('no text hint',pg.locator('text=kein lesbarer Text').count())
    print(errs)
