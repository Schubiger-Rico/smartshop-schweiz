# Stil 3D (S.set.depth): Flach (Standard) / 3D unter Darstellung, Klasse html.s3d, Knöpfe mit Verlauf + Kante,
# Zeilen mit Schatten, Kachel «Kategorie» gewölbt ohne Rahmen, Dringend bleibt rot, «Sehen» geht vor (flach), Neuheit n52, Hilfe-Suche
from playwright.sync_api import sync_playwright
import os
errs=[]
ST="localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,name:'Test'},set:{greet:'off',news:false},items:[{id:'a',name:'Milch',qty:1,unit:'l',stores:[],urg:true},{id:'b',name:'Brot',qty:1,unit:'',stores:[]}]}))"
BG="s=>{var e=document.querySelector(s);return e?getComputedStyle(e).backgroundImage:null}"
SH="s=>{var e=document.querySelector(s);return e?getComputedStyle(e).boxShadow:null}"
def setp(pg,**kw):
    pg.evaluate("kw=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));for(var k in kw)s.set[k]=kw[k];localStorage.setItem('sebu.v1',JSON.stringify(s))}",kw);pg.reload();pg.wait_for_timeout(600)
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ['light','dark']:
        c=b.new_context(viewport={'width':390,'height':800},color_scheme=scheme);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);pg.reload();pg.wait_for_timeout(700)
        cls=lambda:pg.evaluate("document.documentElement.className")
        print(scheme,'Standard flach',('s3d' not in cls()),'Knopf ohne Verlauf',pg.evaluate(BG,'#hamb')=='none')
        pg.click('#hamb');pg.wait_for_timeout(200);pg.click('.menu [data-a=nav][data-v=settings]');pg.wait_for_timeout(300);pg.click('[data-a=sub][data-v=look]');pg.wait_for_timeout(300)
        sel=pg.locator('[data-chg=depth]')
        print(scheme,'Wahl Stil unter Darstellung',sel.count()==1,'Flach gewählt',sel.input_value()=='flat')
        sel.select_option('3d');pg.wait_for_timeout(300)
        print(scheme,'3D: Klasse',('s3d' in cls()),'gespeichert',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.depth")=='3d')
        pg.click('[data-a=nav][data-v=list]');pg.wait_for_timeout(300)
        print(scheme,'Knopf gewölbt',('linear-gradient' in pg.evaluate(BG,'#hamb')),'Zeile mit Kante',pg.evaluate(SH,'.card:not(.urg)')!='none')
        pg.click('#dn');pg.wait_for_timeout(300)
        kb=pg.evaluate("()=>{var e=document.querySelector('#catb'),c=getComputedStyle(e);return [c.backgroundImage,c.borderTopColor]}")
        print(scheme,'Kachel Kategorie gewölbt ohne Rahmen',kb);assert 'linear-gradient' in kb[0] and kb[1]=='rgba(0, 0, 0, 0)'
        print(scheme,'Leeres Feld/Zeile gewölbt',('linear-gradient' in pg.evaluate(BG,'.card:not(.urg)')))
        pg.click('[data-a=addclose]');pg.wait_for_timeout(200)
        u=pg.evaluate("getComputedStyle(document.querySelector('.card.urg')).borderTopColor")
        print(scheme,'Dringend bleibt rot',u in ('rgb(200, 69, 59)','rgb(229, 118, 109)'))
        setp(pg,contrast='strong')
        print(scheme,'3D + Stark',('s3d' in cls() and 'ct-strong' in cls()),('linear-gradient' in pg.evaluate(BG,'#hamb')))
        setp(pg,contrast='normal',axThick=True,axHc=True)
        print(scheme,'Sehen geht vor: flach',pg.evaluate(BG,'#hamb')=='none')
        c.close()
    c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);setp(pg,news=True,newsSeen='n51')
    nb=pg.locator('[data-a=newsopen]').count()==1
    if nb:pg.click('[data-a=newsopen]');pg.wait_for_timeout(300)
    print('Neuheit n52',nb,pg.locator('.sheet').inner_text().find('3D-Optik')>-1)
    pg.reload();pg.wait_for_timeout(600);pg.click('#hamb');pg.wait_for_timeout(200);pg.fill('#msq','gewölbt');pg.wait_for_timeout(300)
    hs=pg.locator('#msres').inner_text().find('Stil')>-1;print('Hilfe-Suche findet Stil',hs);assert hs
    c.close()
    print(errs)
    b.close()
