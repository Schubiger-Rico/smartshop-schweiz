# Mengen-Rad: bei g und ml 50er-Schritte bis 2000, bei Stk. 0–99; Wechsel der Einheit baut das Rad um
from playwright.sync_api import sync_playwright
import os
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for hand in ['right','left','both']:
        c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("h=>localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,hand:h},items:[{id:'a',name:'Spaghetti',qty:400,unit:'g'},{id:'b',name:'Milch',qty:2,unit:'Stk.'}]}))",hand);pg.reload();pg.wait_for_timeout(400)
        pg.locator('.card[data-swk=i]',has_text='Spaghetti').locator('[data-a=qty]').click();pg.wait_for_timeout(500)
        n=pg.locator('#wq .o').count();on=pg.inner_text('#wq .o.on')
        # einen Schritt weiter (450) und sofort OK
        pg.evaluate("""()=>{var w=document.getElementById('wq');w.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));var o=w.querySelector('.o'),r=o.getBoundingClientRect().width,rv=w.classList.contains('rev');w.scrollLeft=w.scrollLeft+(rv?-r:r);document.querySelector('[data-a=qtyok]').click()}""")
        pg.wait_for_timeout(300)
        q=pg.evaluate("()=>JSON.parse(localStorage.getItem('sebu.v1')).items.find(x=>x.name==='Spaghetti').qty")
        # Milch: Einheit von Hand auf ml -> Rad 50er
        pg.locator('.card[data-swk=i]',has_text='Milch').locator('[data-a=qty]').click();pg.wait_for_timeout(500)
        n0=pg.locator('#wq .o').count()
        pg.evaluate("""()=>{var w=document.getElementById('wu');w.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));var os=[...w.querySelectorAll('.o')],i=os.findIndex(o=>o.textContent==='g'),r=os[0].getBoundingClientRect().width;w.scrollLeft=i*r}""");pg.wait_for_timeout(800);nw=pg.locator('#wq .o').count();uw=pg.input_value('#um')
        pg.fill('#um','ml');pg.wait_for_timeout(200);n1=pg.locator('#wq .o').count()
        pg.fill('#qm','500');pg.click('[data-a=qtyok]');pg.wait_for_timeout(200)
        m=pg.evaluate("()=>{var i=JSON.parse(localStorage.getItem('sebu.v1')).items.find(x=>x.name==='Milch');return i.qty+' '+i.unit}")
        print(hand,'g options 41',n==41,'shows 400',on=='400','step 450',q==450,'Stk 100',n0==100,'wheel g 41',nw==41 and uw=='g','ml 41',n1==41,'Milch',m=='500 ml')
        c.close()
    b.close()
print(errs)
