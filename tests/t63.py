# Stil «Klassisch» (S.set.depth='classic'): Aussehen wie vor dem 09.12. (Rahmen, weisse/Karten-Fläche, grüne Symbol-Rahmen),
# Wahl Klassisch/Modern/Modern 3D, Kontrast bei Klassisch ausgegraut, Dringend rot, Neuheit n53
from playwright.sync_api import sync_playwright
import os
errs=[]
ST="localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,name:'Test'},set:{greet:'off',news:false},items:[{id:'a',name:'Milch',qty:1,unit:'l',stores:[],urg:true},{id:'b',name:'Brot',qty:1,unit:'',stores:[]}]}))"
ST1="([s,p])=>{var e=document.querySelector(s);return e?getComputedStyle(e)[p]:null}"
def tr(v):return v is None or v.startswith('rgba(0, 0, 0, 0)')
def setp(pg,**kw):
    pg.evaluate("kw=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));for(var k in kw)s.set[k]=kw[k];localStorage.setItem('sebu.v1',JSON.stringify(s))}",kw);pg.reload();pg.wait_for_timeout(600)
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ['light','dark']:
        c=b.new_context(viewport={'width':390,'height':800},color_scheme=scheme);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);pg.reload();pg.wait_for_timeout(700)
        cls=lambda:pg.evaluate("document.documentElement.className")
        card=pg.evaluate("getComputedStyle(document.body).getPropertyValue('--card')").strip()
        pg.click('#hamb');pg.wait_for_timeout(200);pg.click('.menu [data-a=nav][data-v=settings]');pg.wait_for_timeout(300);pg.click('[data-a=sub][data-v=look]');pg.wait_for_timeout(300)
        sel=pg.locator('[data-chg=depth]')
        opts=sel.locator('option').all_inner_texts()
        print(scheme,'Stil mit 3 Werten',opts==['Klassisch (wie früher)','Modern','Modern 3D'],'Modern gewählt',sel.input_value()=='flat')
        print(scheme,'Kontrast aktiv bei Modern',not pg.locator('[data-chg=contrast]').is_disabled())
        sel.select_option('classic');pg.wait_for_timeout(300)
        print(scheme,'Klassisch: Klasse',('classic' in cls()),'gespeichert',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.depth")=='classic')
        print(scheme,'Kontrast ausgegraut',pg.locator('[data-chg=contrast]').is_disabled(),'Hinweis',pg.locator('#app .row',has_text='Kontrast').inner_text().find('nur bei Modern')>-1)
        pg.click('[data-a=nav][data-v=list]');pg.wait_for_timeout(300)
        bc=pg.evaluate(ST1,['#hamb','borderTopColor']);bg=pg.evaluate(ST1,['#hamb','backgroundColor'])
        print(scheme,'Knopf mit Rahmen',not tr(bc),'Fläche wie Karte',bg,pg.evaluate(ST1,['#hamb','borderTopLeftRadius']))
        print(scheme,'Zeile mit Rahmen',not tr(pg.evaluate(ST1,['.card:not(.urg)','borderTopColor'])),'Symbol mit grünem Rahmen',not tr(pg.evaluate(ST1,['.card:not(.urg) .ic','borderTopColor'])),'Symbol ohne Fläche',tr(pg.evaluate(ST1,['.card:not(.urg) .ic','backgroundColor'])))
        u=pg.evaluate(ST1,['.card.urg','borderTopColor'])
        print(scheme,'Dringend bleibt rot',u in ('rgb(200, 69, 59)','rgb(229, 118, 109)'))
        setp(pg,contrast='strong')
        print(scheme,'Stark ändert Klassisch nicht',pg.evaluate(ST1,['#hamb','borderTopColor'])==bc and pg.evaluate(ST1,['#hamb','backgroundColor'])==bg)
        setp(pg,depth='flat',contrast='normal')
        print(scheme,'zurück zu Modern: ohne Rahmen',tr(pg.evaluate(ST1,['#hamb','borderTopColor'])),'classic weg',('classic' not in cls()))
        c.close()
    c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);setp(pg,news=True,newsSeen='n52')
    nb=pg.locator('[data-a=newsopen]').count()==1
    if nb:pg.click('[data-a=newsopen]');pg.wait_for_timeout(300)
    print('Neuheit n53',nb,pg.locator('.sheet').inner_text().find('Klassisch')>-1)
    pg.reload();pg.wait_for_timeout(600);pg.click('#hamb');pg.wait_for_timeout(200);pg.fill('#msq','klassisch');pg.wait_for_timeout(300)
    print('Hilfe-Suche findet Klassisch',pg.locator('#msres').inner_text().find('Stil')>-1)
    c.close()
    print(errs)
    b.close()
