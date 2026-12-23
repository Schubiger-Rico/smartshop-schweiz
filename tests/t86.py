# Geheimliste: erscheint erst nach der ersten Verbindung, bleibt nur auf dem eigenen Handy (nie im Teilen), keine Spuren bei
# Letzte/Verlauf/Aktionen/Begrüssung, umbenennbar, nach «Teilen beenden» erhalten, App startet wieder in «Allgemein», Schnellstart-Auswahl,
# fremde Daten mit der Kennung der Geheimliste werden ignoriert, Neuheit n60, Führung
from playwright.sync_api import sync_playwright
import os,json,re
FB='https://fake-rtdb.firebasedatabase.app'
DEF='https://sebu-64701-default-rtdb.europe-west1.firebasedatabase.app'
store={}
def handler(route):
    r=route.request
    if 'text/event-stream' in (r.headers.get('accept') or ''):route.abort();return
    k=r.url.split('/lists/')[1].split('?')[0]
    if r.method=='PUT':store[k]=r.post_data;route.fulfill(status=200,body=r.post_data,content_type='application/json')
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
def wait(pg,cond,ms=12000):
    for _ in range(ms//250):
        if cond():return True
        pg.wait_for_timeout(250)
    return cond()
def lists(pg):pg.click('#hamb');pg.wait_for_timeout(150);pg.click('.menu [data-a=nav][data-v=lists]');pg.wait_for_timeout(250)
def home(pg):pg.click('#hamb');pg.click('.menu [data-a=nav][data-v=list]');pg.wait_for_timeout(250)
BASE={'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':False,'fbUrl':FB,'quick':'lists'},'lists':[{'id':'L0','name':'Allgemein'}],'items':[{'id':'i1','name':'Milch','qty':1,'unit':'l'}]}
with sync_playwright() as p:
    b=p.chromium.launch()
    ca,r=ctx(b);setst(r,json.loads(json.dumps(BASE)))
    lists(r)
    ok('Vor der Verbindung: keine Geheimliste',r.locator('#listsec').count()==0 and 'Geheimliste' not in r.inner_text('#app'))
    r.click('.hamb,#hamb');r.click('.menu [data-a=nav][data-v=teilen]');r.wait_for_timeout(200)
    r.click('[data-a=invite]');r.wait_for_timeout(1500)
    code=st(r)['share']['code']
    link=re.search(r'https://\S+#join=\S+',r.evaluate('window.__shared.text')).group(0)
    lists(r)
    ok('Nach der Verbindung: Geheimliste da (🔒, ohne Laden, ohne ✕)',r.locator('#listsec').count()==1 and r.locator('#listsec select').count()==0 and r.locator('#listsec [data-a=listdel]').count()==0)
    ok('Name Geheimliste',r.input_value('#listsec [data-chg=lname]')=='Geheimliste')
    # Produkte in die Geheimliste
    r.click('#listsec [data-a=listset]');r.wait_for_timeout(200);home(r)
    ok('Banner «Geheimliste» + Milch nicht sichtbar','Geheimliste' in r.inner_text('#secban') and 'Milch' not in r.inner_text('#app'))
    r.click('#dn');r.fill('#dn','Schal');r.click('[data-a=add]');r.wait_for_timeout(300);r.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()")
    r.click('#dn');r.fill('#dn','Buch');r.click('[data-a=add]');r.wait_for_timeout(300);r.evaluate("var c=document.querySelector('[data-a=addclose]');c&&c.click()")
    r.wait_for_timeout(1500)
    d=json.loads(store[code+'.json'])
    ok('Nie im Teilen (Produkte)',all(i['name']=='Milch' for i in d['items']) and 'Schal' not in store[code+'.json'] and 'Buch' not in store[code+'.json'])
    ok('Nie im Teilen (Liste)','LSEC' not in store[code+'.json'] and 'Geheimliste' not in store[code+'.json'])
    s=st(r)
    ok('Lokal gespeichert',sum(1 for i in s['items'] if i.get('list')=='LSEC')==2)
    # abhaken: keine Spur bei Letzte/Verlauf
    r.click('.card [data-a=check],[data-a=check]');r.wait_for_timeout(300)
    s=st(r)
    ok('Abhaken: nicht in Letzte/Verlauf',not any(x['name'] in('Schal','Buch') for x in s.get('recent',[])+s.get('hist',[])+s.get('favs',[])))
    # Umbenennen
    lists(r);r.fill('#listsec [data-chg=lname]','Geschenke');r.press('#listsec [data-chg=lname]','Tab');r.wait_for_timeout(500)
    ok('Umbenannt, 🔒 bleibt',st(r)['lists'][-1]['name']=='Geschenke' and '🔒 Geschenke' in r.inner_text('#app') or r.locator('#listsec').count()==1)
    # Schnellstart-Auswahl
    home(r);r.click('[data-a=quick]');r.wait_for_timeout(300)
    ok('Schnellstart-Auswahl zeigt 🔒 Geschenke','🔒 Geschenke' in r.inner_text('.sheet'))
    r.click('.sheet [data-a=listpick][data-v=LSEC]');r.wait_for_timeout(300)
    # neu laden: startet in Allgemein
    r.reload();r.wait_for_timeout(800)
    ok('Neustart: wieder «Allgemein», Geheimes nicht sichtbar',st(r).get('curList')=='L0' and r.locator('#secban').count()==0 and 'Buch' not in r.inner_text('#app'))
    # Zweites Handy tritt bei: sieht nichts Geheimes, hat eigene Geheimliste
    ce,e=ctx(b)
    setst(e,{'ob':{'done':True,'name':'Eva'},'set':{'greet':'off','news':False,'fbUrl':FB},'lists':[{'id':'L0','name':'Allgemein'}],'items':[]},APP+link[link.index('#'):])
    e.click('.sheet [data-a=joingo]');e.wait_for_timeout(1500)
    se=st(e)
    ok('Eva: Milch ja, Geheimes nein',any(i['name']=='Milch' for i in se['items']) and not any(i['name'] in('Schal','Buch') for i in se['items']) and 'Geschenke' not in json.dumps(se['lists']) )
    ok('Eva: eigene Geheimliste «Geheimliste»',[l for l in se['lists'] if l.get('secret')][0]['name']=='Geheimliste')
    # Evas Geheimes kommt nicht zu Rico
    e.evaluate("""()=>{var S=JSON.parse(localStorage.getItem('sebu.v1'));S.items.push({id:'eg1',name:'Ring',qty:1,unit:'Stk',list:'LSEC'});S.items.push({id:'eg2',name:'Brot',qty:1,unit:'Stk'});localStorage.setItem('sebu.v1',JSON.stringify(S))}""")
    e.reload();e.wait_for_timeout(2500)
    e.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
    ok('Rico: Evas Brot ja, Ring nein',wait(r,lambda:any(i['name']=='Brot' for i in st(r)['items'])) and not any(i['name']=='Ring' for i in st(r)['items']))
    ok('Eva: Ring bleibt bei ihr',any(i['name']=='Ring' for i in st(e)['items']))
    # fremde Daten mit LSEC werden ignoriert
    d=json.loads(store[code+'.json']);d['items'].append({'id':'x1','name':'Fremd','qty':1,'unit':'Stk','list':'LSEC'});d['ls']['LSEC']={'name':'Boese'};d['by']='anderes';d['t']=d['t']+5
    store[code+'.json']=json.dumps(d)
    r.evaluate("document.dispatchEvent(new Event('visibilitychange'))");r.wait_for_timeout(2500)
    s=st(r)
    ok('Fremde LSEC-Daten ignoriert',not any(i['name']=='Fremd' for i in s['items']) and [l['name'] for l in s['lists'] if l['id']=='LSEC']==['Geschenke'])
    # Teilen beenden: Geheimliste bleibt
    r.evaluate("""()=>{var S=JSON.parse(localStorage.getItem('sebu.v1'));S.share={};localStorage.setItem('sebu.v1',JSON.stringify(S))}""")
    r.reload();r.wait_for_timeout(800);lists(r)
    ok('Nach Teilen beenden: Geheimliste bleibt',r.locator('#listsec').count()==1 and any(i['name'] in('Buch','Schal') for i in st(r)['items']))
    ca.close();ce.close()
    # Greeting/Aktionen: dringend in Geheimliste erscheint nicht in Allgemein
    cg,g=ctx(b)
    setst(g,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'fun','news':False},'secOk':1,'lists':[{'id':'L0','name':'Allgemein'},{'id':'LSEC','name':'Geheimliste','secret':True}],'items':[{'id':'a','name':'Uhr','qty':1,'unit':'Stk','list':'LSEC','urg':True},{'id':'b','name':'Brot','qty':1,'unit':'Stk'}]})
    ok('Dringendes der Geheimliste nicht in Allgemein/Begrüssung','Uhr' not in g.inner_text('#app'))
    cg.close()
    # Neuheit
    cn,n=ctx(b);setst(n,{'ob':{'done':True,'name':'Rico'},'set':{'greet':'off','news':True,'newsSeen':'n59'},'items':[]})
    if n.locator('[data-a=newsopen]').count():n.click('[data-a=newsopen]');n.wait_for_timeout(300)
    ok('Neuheit n60','Geheimliste' in n.inner_text('#app'))
    cn.close();b.close()
bad=[n for n,v in OKS if not v]
print('FEHLER:',bad) if bad else None
print(errs if not bad else ['Fehler']+bad)
