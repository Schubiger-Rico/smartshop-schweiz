# Kundenkarte aus Bild (Bildschirmfoto), Park-App 🅿️
from playwright.sync_api import sync_playwright
import os,barcode
from barcode.writer import ImageWriter
errs=[]
ZXP=os.environ.get('ZXJS') or ('/tmp/claude-0/run/zxpkg/package/umd/index.min.js' if os.path.exists('/tmp/claude-0/run/zxpkg/package/umd/index.min.js') else '')
img='/tmp/sebu_card_test'
barcode.get('ean13','209912345678',writer=ImageWriter()).save(img)
def st(pg):return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/@zxing/**',lambda r:r.fulfill(path=ZXP) if ZXP else r.continue_())
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{newsSeen:'n31',greet:'off'}}))");pg.reload()
    pg.click('#hamb');pg.click('.menu [data-v=cards]');pg.fill('#cdn','Cumulus')
    pg.set_input_files('[data-chg=cardimg]',img+'.png');pg.wait_for_timeout(4000)
    print('code from image',pg.locator('#cdc').input_value() if pg.locator('#cdc').count() else None)
    # Park
    pg.click('#hamb');pg.click('.menu [data-v=settings]');pg.click('[data-a=sub][data-v=liste]')
    pg.select_option('[data-chg=park]','easypark');print('sc field',pg.locator('[data-chg=parkSc]').count())
    pg.click('#hamb');pg.click('.menu [data-v=list]');print('no 🅿️ at home',pg.locator('.parkb').count()==0)
    pg.click('[data-a=storepick]');pg.fill('#stq','Coop');pg.click('#stres [data-n=Coop]');print('🅿️ at store',pg.locator('.parkb').count())
    pg.evaluate("window.__nav=null;");
    b.close()
print(errs)
