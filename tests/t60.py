# Vibrieren beim Antippen (S.set.tapVib): Standard aus, Schalter unter Darstellung, Android navigator.vibrate,
# iPhone-Weg (kein navigator.vibrate) über verstecktes Schalter-Feld, das nichts in der App auslöst; Neuheit n50; Hilfe-Suche
from playwright.sync_api import sync_playwright
import os
errs=[]
ST="localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true,name:'Test'},set:{greet:'off',news:false},items:[{id:'a',name:'Milch',qty:1,unit:'l',stores:[]}]}))"
ANDR="""window.__vib=[];navigator.vibrate=function(x){window.__vib.push(x);return true};"""
IOS="""window.__hap=0;window.__leak=0;Object.defineProperty(Navigator.prototype,'vibrate',{value:undefined,configurable:true});
var oc=HTMLLabelElement.prototype.click;HTMLLabelElement.prototype.click=function(){var i=this.querySelector('input[switch]');if(i&&this.parentNode===document.head)window.__hap++;return oc.apply(this,arguments)};
document.addEventListener('click',function(e){if(e.target&&e.target.closest&&e.target.closest('head'))window.__leak++})"""
def page(b,init):
    c=b.new_context(viewport={'width':390,'height':800});c.add_init_script(init);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate(ST);pg.reload();pg.wait_for_timeout(700);return pg
def look(pg):
    pg.click('#hamb');pg.wait_for_timeout(200);pg.click('.menu [data-a=nav][data-v=settings]');pg.wait_for_timeout(300)
    pg.click('[data-a=sub][data-v=look]');pg.wait_for_timeout(300)
with sync_playwright() as p:
    b=p.chromium.launch()
    # Android
    pg=page(b,ANDR)
    pg.click('#hamb');pg.wait_for_timeout(200);pg.click('#hamb');pg.wait_for_timeout(200)
    print('Standard aus: kein Vibrieren',pg.evaluate('window.__vib.length')==0)
    look(pg)
    row=pg.locator('#app .row',has_text='Vibrieren beim Antippen')
    print('Schalter unter Darstellung',row.count()==1,'aus',not row.locator('[data-chk=tapVib]').is_checked())
    row.locator('[data-chk=tapVib]').click();pg.wait_for_timeout(200)
    n1=pg.evaluate('window.__vib.length')
    print('Einschalten vibriert sofort einmal',n1==1,'gespeichert',pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).set.tapVib")==True)
    pg.click('[data-a=nav][data-v=list]');pg.wait_for_timeout(300)
    n2=pg.evaluate('window.__vib.length')
    pg.click('#hamb');pg.wait_for_timeout(200)
    n3=pg.evaluate('window.__vib.length')
    print('Knopfdruck vibriert',n2==n1+1,n3==n2+1,'kurz',pg.evaluate('window.__vib[window.__vib.length-1]')<=20)
    pg.fill('#msq','vibrieren');pg.wait_for_timeout(300)
    print('Hilfe-Suche findet es',pg.locator('#msres').inner_text().find('Vibrieren')>-1)
    n4=pg.evaluate('window.__vib.length');pg.click('#msq');pg.wait_for_timeout(100)
    print('Textfeld antippen vibriert nicht',pg.evaluate('window.__vib.length')==n4)
    pg.click('#hamb');pg.wait_for_timeout(200)
    look(pg);pg.locator('#app .row',has_text='Vibrieren beim Antippen').locator('[data-chk=tapVib]').click();pg.wait_for_timeout(200)
    n5=pg.evaluate('window.__vib.length');pg.click('[data-a=nav][data-v=list]');pg.wait_for_timeout(300)
    print('Ausgeschaltet: kein Vibrieren mehr',pg.evaluate('window.__vib.length')==n5)
    # Neuheit
    pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.news=true;s.set.newsSeen='n49';localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(700)
    nb=pg.locator('[data-a=newsopen]').count()==1
    if nb:pg.click('[data-a=newsopen]');pg.wait_for_timeout(300)
    print('Neuheit n50 angezeigt',nb,pg.locator('.sheet').inner_text().find('Vibrieren beim Antippen')>-1)
    pg.context.close()
    # iPhone-Weg
    pg=page(b,IOS)
    pg.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.set.tapVib=true;localStorage.setItem('sebu.v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(700)
    pg.click('#hamb');pg.wait_for_timeout(200)
    print('iPhone: Schalter-Feld geklickt',pg.evaluate('window.__hap')==1,'Menü bleibt offen',pg.locator('.menu').count()==1)
    pg.click('.menu [data-a=nav][data-v=favs]');pg.wait_for_timeout(300)
    print('iPhone: zweiter Knopf',pg.evaluate('window.__hap')==2,'Ansicht gewechselt',pg.locator('.menu').count()==0)
    print('Feld wieder entfernt',pg.evaluate("document.querySelectorAll('input[switch]').length")==0,'kein Klick an die App',pg.evaluate('window.__leak')==0)
    pg.context.close()
    print(errs)
    b.close()
