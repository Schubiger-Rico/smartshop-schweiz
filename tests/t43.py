# Kategorien verschieben am Griff: nach unten und nach oben um eins (Touch)
import os
from playwright.sync_api import sync_playwright
def drag(c,pg,src,dst,dy,cancel=False):
  a=pg.locator('[data-drag="%s"]'%src).bounding_box();t=pg.locator('[data-ord="%s"]'%dst).bounding_box()
  cdp=c.new_cdp_session(pg);x,y=a['x']+a['width']/2,a['y']+a['height']/2;ty=t['y']+dy
  cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
  for i in range(1,9):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+(ty-y)*i/8}]});pg.wait_for_timeout(20)
    if cancel and i==2: pg.evaluate("document.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true}))")
  cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(300)
with sync_playwright() as p:
  b=p.chromium.launch();d=dict(p.devices['iPhone 13']);d['viewport']={'width':390,'height':1400}
  c=b.new_context(**d);pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload();pg.wait_for_timeout(400)
  pg.evaluate("""()=>{document.querySelector('[data-a=menu]').click()}""");pg.wait_for_timeout(200)
  pg.evaluate("""()=>{[...document.querySelectorAll('[data-a]')].find(x=>/Einstellungen/.test(x.textContent)).click()}""");pg.wait_for_timeout(300)
  pg.evaluate("""()=>{[...document.querySelectorAll('[data-a=sub]')].find(x=>/Kategorien/.test(x.textContent)).click()}""");pg.wait_for_timeout(300)
  o=lambda: pg.evaluate("[...document.querySelectorAll('[data-ord]')].slice(0,4).map(e=>e.dataset.ord).join(',')")
  print('start',o())
  drag(c,pg,'m0','m1',30);print('down one m1,m0',o()=='m1,m0,m2,m3')
  drag(c,pg,'m2','m0',30);print('up one m1,m2,m0',o()=='m1,m2,m0,m3')
  drag(c,pg,'m1','m2',30,True);print('pointercancel (iPhone) m2,m1',o()=='m2,m1,m0,m3')
  print(errs)
