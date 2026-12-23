# Drehrad: «OK» sofort nach dem Drehen übernimmt den Rad-Wert; Getipptes hat Vorrang (iPhone-Grösse)
from playwright.sync_api import sync_playwright
import os
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for hand in ['right','left']:
        c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("h=>localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,hand:h},items:[{id:'a',name:'Milch',qty:1,unit:'Stk.'}]}))",hand);pg.reload();pg.wait_for_timeout(400)
        # Neues Produkt: Rad drehen, sofort OK (kein Warten auf das Nachlaufen)
        pg.fill('#dn','Brot');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(400)
        pg.evaluate("""()=>{var w=document.getElementById('wq');w.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));var o=w.querySelector('.o');var i=w.classList.contains('rev')?99-4:4;w.scrollLeft=i*o.offsetWidth;document.querySelector('[data-a=qtyok]').click()}""")
        pg.wait_for_timeout(200);d1=pg.inner_text('[data-a=qty][data-id=draft]')
        pg.click('[data-a=add]');pg.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()");pg.wait_for_timeout(200)
        q=pg.evaluate("()=>JSON.parse(localStorage.getItem('sebu.v1')).items.find(x=>x.name==='Brot').qty")
        # Bestehendes Produkt: getippter Wert hat Vorrang, auch wenn das Rad danach scrollt (Tastatur verschiebt Ansicht)
        pg.locator('.card[data-swk=i]',has_text='Milch').locator('[data-a=qty]').click();pg.wait_for_timeout(400)
        pg.fill('#qm','7');pg.evaluate("()=>{var w=document.getElementById('wq');w.scrollLeft=w.scrollLeft+300}");pg.wait_for_timeout(700);pg.click('[data-a=qtyok]');pg.wait_for_timeout(200)
        q2=pg.evaluate("()=>JSON.parse(localStorage.getItem('sebu.v1')).items.find(x=>x.name==='Milch').qty")
        print(hand,'draft',d1,'Brot',q,'Milch typed',q2,'ok',q==4 and q2==7)
        c.close()
    b.close()
print(errs)
