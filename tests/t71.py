# Rezept: «Wie viel mal?» – Drehrad ½ … 10 rechnet alle Mengen um (rechte/linke Hand, Getipptes, auf die Liste, nicht bei Sprache, Neuheit, Hilfe-Suche, nichts ragt hinaus)
import os
from playwright.sync_api import sync_playwright
REZ="""Zutaten:
200 g Mehl
3 Eier
2,5 dl Milch
1 Zwiebel
125 g Butter
1 kg Kartoffeln
Salz und Pfeffer"""
QS="Array.from(document.querySelectorAll('input[data-f=n]')).map(function(e){var i=e.dataset.vi;return e.value+'|'+document.querySelector('input[data-vi=\"'+i+'\"][data-f=q]').value})"
def pick(pg,lbl):
    # Option auf dem Rad antippen (wie mit dem Finger), dann warten bis das Rad steht
    o=pg.locator('#wp .o',has_text=lbl).filter(has_text=lbl)
    for k in range(o.count()):
        if o.nth(k).inner_text()==lbl:o.nth(k).click();break
    pg.wait_for_timeout(700)
def swipe(pg,steps):
    # wie Wischen: Rad anfassen, dann seitlich verschieben
    pg.evaluate("n=>{var w=document.querySelector('#wp');w.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));var s=w.querySelector('.o').getBoundingClientRect().width;w.scrollLeft+=n*s}",steps);pg.wait_for_timeout(700)
def run(hand,errs,p,b,W=390,fs=None):
    c=b.new_context(**p.devices['iPhone 13']) if not fs else b.new_context(viewport={'width':W,'height':800},has_touch=True,is_mobile=True)
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    st={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'hand':hand}}
    if fs:st['set']['fs']=fs
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",st);pg.reload()
    return c,pg
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    c,pg=run('right',errs,p,b)
    pg.click('.recb');pg.fill('#pastetx',REZ);pg.click('[data-a=pastego]');pg.wait_for_timeout(300)
    print('wheel',pg.locator('#wp').count(),'value',pg.inner_text('#wpv'),'on',pg.inner_text('#wp .o.on'))
    print('start',pg.evaluate(QS))
    pick(pg,'2');print('x2',pg.inner_text('#wpv'),pg.evaluate(QS))
    pick(pg,'1½');print('x1.5',pg.inner_text('#wpv'),pg.evaluate(QS))
    pick(pg,'½');print('x0.5',pg.inner_text('#wpv'),pg.evaluate(QS))
    swipe(pg,3);print('swipe +3',pg.inner_text('#wpv'),pg.inner_text('#wp .o.on'))
    pick(pg,'10');print('x10',pg.inner_text('#wpv'),pg.evaluate(QS)[0])
    pick(pg,'1');print('back x1',pg.evaluate(QS))
    # getippte Menge gilt als neue Menge beim aktuellen Faktor
    pick(pg,'2');pg.fill('input[data-vi="0"][data-f=q]','500');pick(pg,'1');print('typed 500 at x2 -> x1',pg.input_value('input[data-vi="0"][data-f=q]'))
    # Neuzeichnen (Zeile entfernen): Rad bleibt beim Faktor
    pick(pg,'3');pg.click('[data-a=vdel][data-v="6"]');pg.wait_for_timeout(300)
    print('after vdel',pg.inner_text('#wpv'),pg.inner_text('#wp .o.on'),len(pg.evaluate(QS)))
    # Text ändern + Erkennen behält den Faktor
    pg.click('[data-a=pasteedit]');pg.click('[data-a=pastego]');pg.wait_for_timeout(300)
    print('re-recognize',pg.inner_text('#wpv'),pg.inner_text('#wp .o.on'),pg.evaluate(QS)[0])
    # Auswahlfeld sitzt auf der gewählten Zahl (rechte Hand: links)
    print('sel matches',pg.evaluate("()=>{var s=document.querySelector('#wp').parentNode.querySelector('.bsel').getBoundingClientRect(),o=document.querySelector('#wp .o.on').getBoundingClientRect();return Math.abs(s.left-o.left)<3&&Math.abs(s.right-o.right)<3}"))
    pg.click('[data-a=voiceadd]');pg.wait_for_timeout(200)
    print('added',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).items.map(function(i){return i.name+' '+(i.qty||'')+' '+(i.unit||'')}).sort()"))
    # neues Rezept beginnt wieder bei 1
    pg.click('.recb');pg.fill('#pastetx','200 g Mehl');pg.click('[data-a=pastego]');pg.wait_for_timeout(300);print('new recipe',pg.inner_text('#wpv'),pg.evaluate(QS))
    pg.click('.vhd .bk')
    # Sprache: kein Rad
    pg.evaluate("()=>{window.SpeechRecognition=window.webkitSpeechRecognition=function(){var r=this;r.start=function(){setTimeout(function(){r.onresult({results:[[{transcript:'Milch und 2 kg Mehl stopp'}]]})},50)};r.stop=function(){};r.abort=function(){}}}")
    pg.click('.micb');pg.wait_for_timeout(400);print('voice wheel',pg.locator('[data-vi]').count()>0,pg.locator('#wp').count())
    pg.click('.vhd .bk')
    # Hilfe-Suche
    for q in ['Portionen','verdoppeln','halbieren','Rezept umrechnen','wie viel mal']:
        pg.click('#hamb');pg.fill('#msq',q);pg.wait_for_timeout(150);print('help',q,pg.locator('#msres .hres').count()>0 and any('Rezept' in x for x in pg.locator('#msres .hres').all_inner_texts()));pg.click('#hamb')
    c.close()
    # Neuheit n58
    c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,hq:1,tq:1,vq:1},set:{greet:'off',news:true,newsSeen:'n57'},items:[]}))");pg.reload();pg.wait_for_timeout(300)
    if pg.locator('[data-a=newsopen]').count():pg.click('[data-a=newsopen]');pg.wait_for_timeout(300)
    print('news','Wie viel mal' in pg.inner_text('#app'))
    c.close()
    # linke Hand: gespiegelt, Auswahlfeld rechts
    c,pg=run('left',errs,p,b)
    pg.click('.recb');pg.fill('#pastetx',REZ);pg.click('[data-a=pastego]');pg.wait_for_timeout(300)
    print('left start',pg.inner_text('#wpv'),pg.inner_text('#wp .o.on'),pg.evaluate("document.querySelector('#wp').classList.contains('rev')"))
    pick(pg,'2');print('left x2',pg.inner_text('#wpv'),pg.evaluate(QS)[:2])
    print('left sel matches',pg.evaluate("()=>{var s=document.querySelector('#wp').parentNode.querySelector('.bsel').getBoundingClientRect(),o=document.querySelector('#wp .o.on').getBoundingClientRect();return Math.abs(s.left-o.left)<3&&Math.abs(s.right-o.right)<3}"))
    c.close()
    # beide Daumen wie rechts
    c,pg=run('both',errs,p,b)
    pg.click('.recb');pg.fill('#pastetx',REZ);pg.click('[data-a=pastego]');pg.wait_for_timeout(300)
    pick(pg,'1½');print('both x1.5',pg.inner_text('#wpv'),pg.evaluate(QS)[1])
    c.close()
    # nichts ragt hinaus bei grosser Schrift / schmal
    for W,fs,hand in [(320,40,'right'),(375,32,'left'),(430,16,'right')]:
        c,pg=run(hand,errs,p,b,W,fs)
        pg.click('.recb');pg.fill('#pastetx',REZ);pg.click('[data-a=pastego]');pg.wait_for_timeout(400)
        r=pg.evaluate("()=>{var W=document.documentElement.clientWidth,bad=[];document.querySelectorAll('.port *').forEach(function(e){if(e.closest('.wheel'))return;var r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.className||e.tagName)});var sh=document.querySelector('.sheet>div');return {bad:bad,hs:sh.scrollWidth>sh.clientWidth+1}}")
        pick(pg,'2')
        print('fit',W,fs,r,pg.inner_text('#wpv'),pg.evaluate(QS)[0])
        c.close()
    b.close()
    print(errs)
