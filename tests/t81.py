# Einkauf mit langem Laden-Namen und grosser Schrift: der Untertitel bricht nicht mitten im Titel um,
# 🅿️ + ⏹ Laden + ⋮ stehen in einer Zeile unter dem Titel (18.12., Rico: «Müller», Schrift 24, 393 px)
import os, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
errs=[]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
class T(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
srv=T(('127.0.0.1',0),functools.partial(Q,directory=os.getcwd()));port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
JS="""()=>{var q=s=>document.querySelector(s),r=e=>{if(!e)return null;var b=e.getBoundingClientRect();return{l:Math.round(b.left),t:Math.round(b.top),r:Math.round(b.right),b:Math.round(b.bottom)}};
 var sb=q('.sub'),rg=document.createRange();rg.selectNodeContents(sb);var tops={};[].forEach.call(rg.getClientRects(),function(x){tops[Math.round(x.top)]=1});
 return{shoprow:!!q('.shoprow'),subLines:Object.keys(tops).length,stop:r(q('.btn.stop')),hamb:r(q('#hamb')),park:r(q('.parkb')),sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}}"""
ok=True
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,fs,store in [(393,24,'Müller'),(393,24,'Coop'),(393,22,'Müller'),(393,20,'Müller Drogerie'),(393,18,'Metzgerei Betschart'),(375,26,'Müller'),(430,20,'Müller'),(393,18,'Müller')]:
        c=b.new_context(viewport={'width':w,'height':850},user_agent=IOS,color_scheme='dark');pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:%d/index.html'%port)
        d={'ob':{'done':True,'hq':1,'tq':1,'vq':1},'set':{'greet':'off','news':False,'fs':fs,'park':'easypark','parkOk':True,'gpsLive':False},'items':[{'id':'a','name':'Mandeln','qty':1,'unit':'Stk'}],'shop':{'store':store,'start':'2026-12-18T08:00:00Z'}}
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",d);pg.reload();pg.wait_for_timeout(1500)
        r=pg.evaluate(JS)
        one=r['subLines']==1
        row=r['hamb']['t']<=r['stop']['b'] and r['hamb']['b']>=r['stop']['t']
        inb=r['stop']['r']<=w+1 and r['hamb']['r']<=w+1 and r['park']['l']>=-1 and r['sw']<=r['cw']+1
        print(w,fs,store,'· Untertitel in einer Zeile',one,'· ⋮ in der Zeile von ⏹',row,'· nichts ragt hinaus',inb)
        ok=ok and one and row and inb
        c.close()
print('alles ok',ok)
print(errs)
