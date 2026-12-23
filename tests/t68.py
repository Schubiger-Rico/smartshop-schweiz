# Geteilte Einkaufslisten 1:1 gespiegelt (Firebase nachgebaut): Listen-Namen/Laden im Datensatz «ls», Beitreten legt gleich benannte
# Listen zusammen, leere Liste, Umbenennen, Löschen, neue Liste, offene Liste bleibt pro Gerät, alte Regeln ohne «ls» (Rückfall),
# präparierte Listen (Sicherheit), Neuheit n55, Hinweis in den Einstellungen
from playwright.sync_api import sync_playwright
import os,json,re
FB='https://fake-rtdb.firebasedatabase.app'
DEF='https://sebu-64701-default-rtdb.europe-west1.firebasedatabase.app'
store={};puts=[];OLD={'on':False}
def handler(route):
    r=route.request
    if 'text/event-stream' in (r.headers.get('accept') or ''):route.abort();return
    k=r.url.split('/lists/')[1].split('?')[0]
    if r.method=='PUT':
        body=r.post_data;puts.append((k,'"ls"' in body))
        if OLD['on'] and '"ls"' in body:route.fulfill(status=401,body='{"error":"Permission denied"}',content_type='application/json');return
        store[k]=body;route.fulfill(status=200,body=body,content_type='application/json')
    else:route.fulfill(status=200,body=store.get(k,'null'),content_type='application/json')
def defh(route):route.fulfill(status=200,body='null',content_type='application/json')
SHARE="navigator.share=function(d){window.__shared=d;return Promise.resolve()}"
APP='file://'+os.getcwd()+'/index.html'
errs=[];OKS=[]
def ok(n,v):print(n,v);OKS.append((n,v))
def ctx(b):
    c=b.new_context(viewport={'width':390,'height':800});c.add_init_script(SHARE)
    c.route(FB+'/**',handler);c.route(DEF+'/**',defh);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));return c,pg
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('sebu.v1')") or '{}')
def setst(pg,s,url=APP):pg.goto(APP);pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",s);pg.goto('about:blank');pg.goto(url);pg.wait_for_timeout(700)
def names(pg):return sorted(l['name'] for l in st(pg).get('lists',[]) if not l.get('secret'))
def wait(pg,cond,ms=12000):
    for _ in range(ms//250):
        if cond():return True
        pg.wait_for_timeout(250)
    return cond()
def lists(pg):pg.click('#hamb');pg.wait_for_timeout(150);pg.click('.menu [data-a=nav][data-v=lists]');pg.wait_for_timeout(250)
with sync_playwright() as p:
    b=p.chromium.launch()
    # 1) Rico teilt: drei Listen (eine leer, eine mit Laden)
    ca,r=ctx(b)
    setst(r,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':False,'fbUrl':FB},'curList':'L0',
        'lists':[{'id':'L0','name':'Allgemein'},{'id':'Lalg','name':'Aligro','store':'Aligro Bern'},{'id':'Lpty','name':'Party'}],
        'items':[{'id':'i1','name':'Mehl','qty':1,'unit':'kg','list':'Lalg'},{'id':'i2','name':'Milch','qty':1,'unit':'l'}]})
    r.click('#hamb');r.click('.menu [data-a=nav][data-v=teilen]');r.wait_for_timeout(200)
    ok('Text: dieselben Listen','dieselben' in r.inner_text('#app'))
    r.click('[data-a=invite]');r.wait_for_timeout(1200)
    code=st(r)['share']['code'];d=json.loads(store[code+'.json'])
    ok('Datensatz mit Listen (Name, Laden, leere Liste)',d.get('ls',{}).get('Lalg')=={'name':'Aligro','store':'Aligro Bern'} and d['ls'].get('Lpty')=={'name':'Party'} and 'L0' in d['ls'])
    link=re.search(r'https://\S+#join=\S+',r.evaluate('window.__shared.text')).group(0)
    # 2) Eva tritt bei: eigene «aligro» wird zusammengelegt, «Coop» kommt dazu
    ce,e=ctx(b)
    setst(e,{'ob':{'done':True,'name':'Eva'},'set':{'greet':'off','news':False,'fbUrl':FB},'curList':'Lev',
        'lists':[{'id':'L0','name':'Allgemein'},{'id':'Lev','name':'aligro'},{'id':'Lcp','name':'Coop'}],
        'items':[{'id':'e1','name':'Käse','qty':1,'unit':'Stk','list':'Lev'},{'id':'e2','name':'Brot','qty':1,'unit':'Stk','list':'Lcp'}]},APP+link[link.index('#'):])
    ok('Einladung: Listen kommen dazu','Einkaufslisten bleiben' in e.inner_text('.sheet'))
    e.click('.sheet [data-a=joingo]');e.wait_for_timeout(1200)
    se=st(e);ids={l['id']:l['name'] for l in se['lists'] if not l.get('secret')};li={i['name']:i.get('list') for i in se['items']}
    ok('Eva: gleiche Listen, eigene dazu, gleich benannte zusammengelegt',sorted(ids.values())==['Aligro','Allgemein','Coop','Party'] and 'Lev' not in ids and ids.get('Lalg')=='Aligro')
    ok('Eva: Produkte in der richtigen Liste',li.get('Käse')=='Lalg' and li.get('Mehl')=='Lalg' and li.get('Brot')=='Lcp' and li.get('Milch') in (None,'L0'))
    ok('Eva: Laden der Liste mitgekommen',[l for l in se['lists'] if l['id']=='Lalg'][0].get('store')=='Aligro Bern')
    ok('Eva: offene Liste zeigt auf zusammengelegte Aligro',se.get('curList')=='Lalg')
    ok('Rico: bekommt «Coop» und Käse',wait(r,lambda:names(r)==['Aligro','Allgemein','Coop','Party'] and any(i['name']=='Käse' and i.get('list')=='Lalg' for i in st(r)['items'])))
    ok('Rico: offene Liste bleibt «Allgemein»',st(r).get('curList')=='L0')
    # 3) Umbenennen (Rico) → Eva
    lists(r);ok('Hinweis «Du teilst deine Listen»',r.locator('#listshared').count()==1)
    r.fill('[data-chg=lname][data-id=Lpty]','Fest');r.press('[data-chg=lname][data-id=Lpty]','Tab');r.wait_for_timeout(1200)
    ok('Eva: «Party» heisst «Fest»',wait(e,lambda:names(e)==['Aligro','Allgemein','Coop','Fest']))
    # 4) Neue Liste (Eva) → Rico, Löschen (Eva) → Rico
    lists(e);e.fill('#lnn','Getränke');e.click('[data-a=listadd]');e.wait_for_timeout(300)
    e.click('[data-a=listdel][data-id=Lpty]');e.click('.sheet [data-a=listdelgo]');e.wait_for_timeout(1200)
    ok('Rico: neue Liste «Getränke», «Fest» gelöscht',wait(r,lambda:names(r)==['Aligro','Allgemein','Coop','Getränke']))
    ok('Keine Warnung «nicht gesendet»',r.locator('#sharewarn').count()==0 and e.locator('#sharewarn').count()==0)
    ca.close();ce.close()
    # 5) Alte Firebase-Regeln (ls verboten): einmal abgelehnt, dann ohne Listen – Produkte kommen trotzdem an
    OLD['on']=True;store.clear();puts.clear()
    ca,r=ctx(b);setst(r,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':False,'fbUrl':FB},'lists':[{'id':'L0','name':'Allgemein'},{'id':'Lx','name':'Aligro'}],'items':[{'id':'i1','name':'Mehl','qty':1,'unit':'kg','list':'Lx'}]})
    r.click('#hamb');r.click('.menu [data-a=nav][data-v=teilen]');r.wait_for_timeout(200);r.click('[data-a=invite]');r.wait_for_timeout(1500)
    code=st(r)['share']['code']
    ok('Alte Regeln: Produkte gespeichert (ohne Listen)',code+'.json' in store and 'Mehl' in store[code+'.json'] and '"ls"' not in store[code+'.json'])
    r.click('#hamb');r.click('.menu [data-a=nav][data-v=list]');r.wait_for_timeout(200);r.click('#dn');r.fill('#dn','Zucker');r.click('[data-a=add]');r.wait_for_timeout(1800)
    ok('Alte Regeln: weitere Änderung ohne neue Ablehnung',sum(1 for k,h in puts if h)==1 and 'Zucker' in store.get(code+'.json','') and r.locator('#sharewarn').count()==0)
    ca.close();OLD['on']=False
    # 6) Präparierte Listen von aussen: kein Code, unsinnige Kennungen weg
    evil={'items':[{'id':'x1','name':'Eier','qty':1,'unit':'Stk','list':'Lev1'}],'t':5,'by':'fremd',
          'ls':{'Lev1':{'name':'<img src=x onerror="window.__x=1">'},'"><b>':{'name':'kaputt'},'Lok':{'name':'A'*200,'store':5},'Lzz':'text'}}
    store['evilevilevil.json']=json.dumps(evil)
    cx,x=ctx(b);setst(x,{'ob':{'done':True,'name':'Ich'},'set':{'greet':'off','news':False,'fbUrl':FB},'share':{'code':'evilevilevil','t':1,'dev':'ich'},'items':[]})
    x.wait_for_timeout(1500);sx=st(x);lid=[l['id'] for l in sx.get('lists',[]) if not l.get('secret')]
    ok('Präparierte Listen: nur gültige Kennungen',sorted(lid)==['L0','Lev1','Lok'])
    ok('Präparierte Listen: Name gekürzt, Laden nur Text',[l for l in sx['lists'] if l['id']=='Lok'][0]['name']=='A'*60 and 'store' not in [l for l in sx['lists'] if l['id']=='Lok'][0])
    lists(x);x.wait_for_timeout(200)
    ok('Präparierte Listen: kein Code ausgeführt',x.locator('#app img').count()==0 and x.evaluate('window.__x') is None)
    x.evaluate("()=>{var s=JSON.parse(localStorage.getItem('sebu.v1'));s.share.t=1;localStorage.setItem('sebu.v1',JSON.stringify(s))}")
    store['evilevilevil.json']=json.dumps({'items':[],'t':6,'by':'fremd','ls':['L0']});x.reload();x.wait_for_timeout(1500)
    ok('ls als Liste/Text: kein Absturz, Listen bleiben','L0' in [l['id'] for l in st(x)['lists']])
    cx.close()
    # 7) Neuheit n55
    cn,n=ctx(b);setst(n,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':True,'newsSeen':'n54'},'items':[]})
    if n.locator('[data-a=newsopen]').count():n.click('[data-a=newsopen]');n.wait_for_timeout(300)
    ok('Neuheit n55','dieselben Einkaufslisten' in n.inner_text('#app'))
    cn.close()
    b.close()
bad=[n for n,v in OKS if not v]
print('FEHLER:',bad) if bad else None
print(errs if not bad else ['Fehler']+bad)
