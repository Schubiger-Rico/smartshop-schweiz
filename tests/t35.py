# Mehrfachpackungen «3x500g»: Produktfeld, Mengenfeld, Sprache
from playwright.sync_api import sync_playwright
import os
errs=[]
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{newsSeen:'n28',greet:'off'}}))");pg.reload()
    pg.fill('#dn','Mehl 3x500g');pg.click('[data-a=add]')
    pg.fill('#dn','Cola 6 x 1,5 l');pg.click('[data-a=add]')
    it={i['name']:(i['qty'],i['unit']) for i in st(pg)['items']};print('field',it)
    print('shown','3 × 500 g' in pg.inner_text('#app'))
    pg.fill('#dn','Reis');pg.click('[data-a=qty][data-id=draft]');pg.fill('#qm','4x250');pg.fill('#um','g');pg.click('[data-a=qtyok]');pg.click('[data-a=add]')
    print('qty field',[(i['name'],i['qty'],i['unit']) for i in st(pg)['items'] if i['name']=='Reis'])
    print('voice',pg.evaluate("1") and '')
    c=pg.evaluate("(function(){try{return document.querySelector('#app')?1:0}catch(e){return 0}})()")
    b.close()
print(errs)
