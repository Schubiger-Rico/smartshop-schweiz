# Rezept per Bildschirmfoto: Texterkennung (Tesseract.js lokal aus npm-Paket, falls vorhanden; sonst gemockt)
import os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
NM=os.environ.get('TZNM') or '/tmp/claude-0/run/tz/node_modules'
REAL=os.path.exists(NM+'/tesseract.js/dist/tesseract.min.js')
LINES=['Rahmsauce','Zutaten','15g Butter','25g kleine Schalotte, fein gehackt','10-15g kalte Butter','150g Rotwein','150g Vollrahm','5g Sojasauce','Salz & Pfeffer','Optional: 1 TL Maizena','Zubereitung','Butter erhitzen und Schalotten dünsten.']
img='/tmp/sebu_rezept_test.png'
fp=[f for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf'] if os.path.exists(f)]
fnt=ImageFont.truetype(fp[0],34) if fp else ImageFont.load_default()
im=Image.new('RGB',(900,60+52*len(LINES)),(0,0,0));d=ImageDraw.Draw(im)
for i,l in enumerate(LINES):d.text((30,30+52*i),l,fill=(235,235,235),font=fnt)
im.save(img)
def ff(path):
    def h(r):
        ct='application/javascript' if path.endswith('.js') else ('application/wasm' if path.endswith('.wasm') else 'application/octet-stream')
        r.fulfill(path=path,headers={'Access-Control-Allow-Origin':'*','Content-Type':ct})
    return h
def route(r):
    u=r.request.url
    if '/tesseract.js@5.1.1/dist/' in u:return ff(NM+'/tesseract.js/dist/'+u.split('/dist/')[1].split('?')[0])(r)
    if '/tesseract.js-core@5.1.1/' in u:return ff(NM+'/tesseract.js-core/'+u.split('@5.1.1/')[1].split('?')[0])(r)
    if '/@tesseract.js-data/deu@1.0.0/' in u:return ff(NM+'/@tesseract.js-data/deu/'+u.split('@1.0.0/')[1].split('?')[0])(r)
    r.continue_()
MOCK="window.Tesseract={createWorker:function(){return Promise.resolve({recognize:function(){return Promise.resolve({data:{text:%r}})},terminate:function(){}})}}"%'\n'.join(LINES)
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    c=b.new_context(**p.devices['iPhone 13'])
    if REAL:c.route('**/*',route)
    else:c.add_init_script(MOCK)
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html');pg.evaluate("localStorage.setItem('sebu.v1',JSON.stringify({ob:{done:true},set:{greet:'off',news:false}}))");pg.reload()
    pg.click('#hamb');pg.click('.menu [data-a=paste]');print('real' if REAL else 'mock','button',pg.locator('#ocrb').count())
    pg.set_input_files('#ocrb input',img);pg.wait_for_timeout(300);print('reading shown',pg.locator('#ocrst').count()>0 or pg.locator('input[data-f=n]').count()>0)
    pg.wait_for_selector('input[data-f=n]',timeout=120000)
    l=pg.evaluate("Array.from(document.querySelectorAll('input[data-f=n]')).map(function(e){var i=e.dataset.vi;return e.value+'|'+document.querySelector('input[data-vi=\"'+i+'\"][data-f=q]').value+'|'+document.querySelector('input[data-vi=\"'+i+'\"][data-f=u]').value})")
    print(l)
    pg.click('[data-a=voiceadd]');pg.wait_for_timeout(200);print('added',len(pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1')).items")))
    print(errs)
