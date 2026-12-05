# Drehrad: die Zahl im grünen Band wird gespeichert – bei allen Schriftgrössen und beiden Händen (Rundungsfehler bei ungeraden Breiten)
from playwright.sync_api import sync_playwright
import os
errs=[];bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for hand in ['right','left','both']:
      for fs in [14,16,17,18,19,21,22,23,25,27]:
        c=b.new_context(**p.devices['iPhone 13']);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("a=>localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false,hand:a[0],fs:a[1]}}))",[hand,fs]);pg.reload();pg.wait_for_timeout(300)
        for n in [1,2,3,7,12]:
            pg.fill('#dn','Brot');pg.click('[data-a=qty][data-id=draft]');pg.wait_for_timeout(250)
            # Option n genau unter das Band scrollen (wie Snap), dann OK
            got=pg.evaluate("""n=>{var w=document.getElementById('wq'),band=w.parentNode.querySelector('.bsel');w.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));
              var o=[...w.querySelectorAll('.o')].find(x=>x.textContent==String(n));var br=band.getBoundingClientRect(),orr=o.getBoundingClientRect();
              w.scrollLeft+= (orr.left+orr.width/2)-(br.left+br.width/2);
              var r=band.getBoundingClientRect(),cx=r.left+r.width/2,under=[...w.querySelectorAll('.o')].find(x=>{var q=x.getBoundingClientRect();return q.left<=cx&&q.right>cx});
              return under?under.textContent:'?'}""",n)
            pg.wait_for_timeout(250);bold=pg.locator('#wq .o.on').inner_text();pg.click('[data-a=qtyok]');pg.wait_for_timeout(100)
            saved=pg.inner_text('[data-a=qty][data-id=draft]').split()[0]
            if not(got==str(n)==saved==bold):bad.append((hand,fs,n,got,bold,saved))
            pg.fill('#dn','')
        c.close()
    b.close()
print('bad',bad[:8],len(bad))
print(errs)
