# Kontrast einstellbar (S.set.contrast): Sanft / Normal (Standard) / Stark (mit Rahmen) unter Darstellung,
# Klassen html.ct-soft / html.ct-strong, Rahmen nur bei Stark, Dringend bleibt rot, «Sehen» geht vor, Neuheit n51, Hilfe-Suche
from playwright.sync_api import sync_playwright
import os
errs=[]
ST="localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,name:'Test'},set:{greet:'off',news:false},items:[{id:'a',name:'Milch',qty:1,unit:'l',stores:[],urg:true},{id:'b',name:'Brot',qty:1,unit:'',stores:[]}]}))"
BC="""s=>{var e=document.querySelector(s);if(!e)return null;var c=getComputedStyle(e);return c.borderTopColor+'|'+c.borderTopWidth}"""
def tr(v):return v is not None and (v.startswith('rgba(0, 0, 0, 0)') or 'transparent' in v)
def look(pg):
    pg.click('#hamb');pg.wait_for_timeout(200);pg.click('.menu [data-a=nav][data-v=settings]');pg.wait_for_timeout(300)
    pg.click('[data-a=sub][data-v=look]');pg.wait_for_timeout(300)
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ['light','dark']:
        c=b.new_context(viewport={'width':390,'height':800},color_scheme=scheme);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);pg.reload();pg.wait_for_timeout(700)
        cls=lambda:pg.evaluate("document.documentElement.className")
        normal=pg.evaluate(BC,'.card:not(.urg)')
        print(scheme,'Standard Normal: keine Klasse',('ct-' not in cls()),'Zeile ohne Rahmen',tr(normal),'Knopf ohne Rahmen',tr(pg.evaluate(BC,'#hamb')))
        look(pg)
        sel=pg.locator('[data-chg=contrast]')
        print(scheme,'Wahl unter Darstellung',sel.count()==1,'3 Stufen',sel.locator('option').count()==3,'Normal gewählt',sel.input_value()=='normal')
        sel.select_option('strong');pg.wait_for_timeout(300)
        print(scheme,'Stark: Klasse',('ct-strong' in cls()),'gespeichert',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.contrast")=='strong')
        pg.click('[data-a=nav][data-v=list]');pg.wait_for_timeout(300)
        st=pg.evaluate(BC,'.card:not(.urg)');ic=pg.evaluate(BC,'.card:not(.urg) .ic')
        print(scheme,'Stark: Zeile mit Rahmen',not tr(st),'Symbol mit Rahmen',not tr(ic),'Knopf mit Rahmen',not tr(pg.evaluate(BC,'#hamb')))
        urg=pg.evaluate(BC,'.card.urg')
        print(scheme,'Dringend bleibt rot',urg.split('|')[0] in ('rgb(200, 69, 59)','rgb(229, 118, 109)'),urg)
        pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.contrast='soft';localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(600)
        so=pg.evaluate("getComputedStyle(document.querySelector('.card:not(.urg)')).backgroundColor")
        pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.contrast='normal';localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(600)
        no=pg.evaluate("getComputedStyle(document.querySelector('.card:not(.urg)')).backgroundColor")
        print(scheme,'Sanft: andere (blassere) Fläche',so!=no,'ohne Rahmen',tr(pg.evaluate(BC,'.card:not(.urg)')))
        # Sehen geht vor
        pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.contrast='soft';s.set.axThick=true;localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(600)
        th=pg.evaluate(BC,'.card:not(.urg)')
        print(scheme,'Sehen geht vor: dicker Rahmen trotz Sanft',not tr(th) and th.endswith('3px'))
        c.close()
    # Neuheit + Hilfe-Suche
    c=b.new_context(viewport={'width':390,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.news=true;s.set.newsSeen='n50';localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(700)
    nb=pg.locator('[data-a=newsopen]').count()==1
    if nb:pg.click('[data-a=newsopen]');pg.wait_for_timeout(300)
    print('Neuheit n51',nb,pg.locator('.sheet').inner_text().find('Kontrast einstellbar')>-1)
    pg.reload();pg.wait_for_timeout(600);pg.click('#hamb');pg.wait_for_timeout(200);pg.fill('#msq','kontrast');pg.wait_for_timeout(300)
    print('Hilfe-Suche findet Kontrast',pg.locator('#msres').inner_text().find('Kontrast')>-1)
    c.close()
    print(errs)
    b.close()
