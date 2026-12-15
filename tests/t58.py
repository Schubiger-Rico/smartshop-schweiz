# Sicherheit: präparierte Daten (geteilte Liste, Kartendaten, Aktionen, Sicherung aus Datei) starten keinen Code und bringen sEBU nicht zum Absturz
from playwright.sync_api import sync_playwright
import os, json, datetime
def P(L): return "Z"+L+"</textarea></title><img src=x data-xss="+L+" onerror=__x.push(this.dataset.xss)>\" data-xss="+L+"a k=\"' data-xss="+L+"s k='"
def A(L): return "x"+L+"\" data-xss="+L+"a k=\"' data-xss="+L+"s k='"
today=datetime.date.today().isoformat()
errs=[]; found=[]
REMOTE={'by':'fremd','t':5,'items':{
 'a':{'id':A('ID'),'name':P('NAME'),'qty':2,'unit':P('UNIT'),'stores':[P('STORE'),7,None],'cat':A('CAT'),'sub':A('SUB'),'list':A('LIST'),'type':A('TYPE'),'rem':{'open':True,'x':'<b>'}},
 'b':{'id':'b1','name':'Milch','qty':{'a':1},'unit':['l'],'stores':'Coop'},
 'c':None,'d':['kaputt'],'e':{'id':'e1','name':'Brot','qty':'3','unit':'','stores':[]}}}
STORES=[{'type':'node','lat':47.0102,'lon':8.0,'tags':{'shop':'farm','name':P('OSM')}}]
def fb(route):
    r=route.request
    if r.method=='PUT': route.fulfill(status=200,body=r.post_data or '{}',content_type='application/json')
    else: route.fulfill(status=200,body=json.dumps(REMOTE),content_type='application/json')
def ov(route): route.fulfill(status=200,body=json.dumps({'elements':STORES}),content_type='application/json')
def check(pg,where):
    r=pg.evaluate("""()=>{var a=(window.__x||[]).slice();window.__x=[];var b=[];document.querySelectorAll('[data-xss]').forEach(function(e){b.push(e.getAttribute('data-xss'))});return a.concat(b)}""")
    if r: found.append((where,r))
def act(pg,a,**d):
    pg.evaluate("""([a,d])=>{var b=document.createElement('button');b.setAttribute('data-a',a);for(var k in d)b.setAttribute('data-'+k,d[k]);b.style.display='none';document.body.appendChild(b);b.click();b.remove()}""",[a,d])
    pg.wait_for_timeout(300)
def closeall(pg): pg.evaluate("()=>{document.querySelectorAll('button[data-a=shclose]').forEach(function(x){x.click()})}");pg.wait_for_timeout(200)
def st(pg): return pg.evaluate("JSON.parse(localStorage.getItem('sebu.v1'))")
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':47.0101,'longitude':8.0,'accuracy':10},permissions=['geolocation'])
    c.route('https://fake-rtdb.firebasedatabase.app/**',fb)
    for h in ['overpass-api.de','overpass.kumi.systems','overpass.private.coffee']: c.route('https://'+h+'/**',ov)
    c.add_init_script("window.__x=[];")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html')
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'ob':{'done':True},'share':{'code':'abcdefghjkmnpq','dev':'ich','t':1},
      'set':{'fbUrl':'https://fake-rtdb.firebasedatabase.app','greet':'off','news':False,'gps':'auto','radius':'auto','dm':'auto'},
      'deals':[{'chain':P('DEAL'),'product':'Milch','price':1,'normal':2,'qty':1,'unit':'l','from':today,'to':today}]})
    pg.reload();pg.wait_for_timeout(3000);check(pg,'Liste nach Abgleich')
    s=st(pg);its=s['items']
    print('1 geteilte Liste übernommen:',sorted(i['name'][:6] for i in its)==['Brot','Milch','ZNAME<'])
    print('  Kennungen sicher',all(all(ch.isalnum() or ch in '_-' for ch in i['id']) for i in its),'fremde Kategorie/Liste weg',not any(k in i for i in its for k in ('cat','sub','list','type')))
    m=[i for i in its if i['name']=='Milch'][0];e=[i for i in its if i['name']=='Brot'][0];z=[i for i in its if i['name'].startswith('Z')][0]
    print('  Felder repariert',m['stores']==[] and m['qty']==0 and m['unit']=='' and e['qty']==3,'Läden nur Text',z['stores']==[P('STORE')],'Erinnerung nur ja/nein',z.get('rem')=={'open':True})
    for i in its:
        for a in ['shopsel','catpick','edit']:
            act(pg,a,id=i['id']);check(pg,a+' '+i['name'][:5]);closeall(pg);act(pg,'del') if a=='edit' else None
    for v in ['list','favs','shops','deals','settings']: act(pg,'nav',v=v);check(pg,'Ansicht '+v)
    act(pg,'nav',v='list')
    # Kartendaten: Laden mit präpariertem Namen antippen → gemerkt → «Wo kaufst du das?»
    btn=pg.locator('#nearban [data-a=nearset]').first
    print('2 In der Nähe mit Kartenladen',btn.count()==1)
    if btn.count(): btn.click();pg.wait_for_timeout(400)
    print('  gemerkt',any(x['name']==P('OSM') for x in st(pg).get('mine',[])))
    act(pg,'shopsel',id=its[0]['id']);check(pg,'Wo kaufst du das (Kartenladen)');closeall(pg)
    act(pg,'storepick');act(pg,'storeall');check(pg,'Laden wählen');closeall(pg)
    # Sicherung aus Datei mit präparierten Kennungen und Farben
    bad={'v':1,'items':[{'id':A('BID'),'name':'Apfel','qty':1,'unit':'','stores':[],'list':A('BL')}],'lists':[{'id':'L0','name':'Allgemein'},{'id':A('LID'),'name':P('LNAME')}],
         'cats':[{'id':A('CID'),'name':P('CNAME'),'parentId':None,'icon':'📦','color':'#fff" data-xss=COL k="','sortOrder':99,'custom':True,'hidden':False}],
         'cards':[{'id':A('KID'),'name':P('KNAME'),'store':'Coop','code':'123'}],'set':{'accent':'#000" data-xss=ACC k="','fs':'18" data-xss=FS k="','greet':'off','news':False}}
    path='/tmp/claude-0/run/t58-bad.json';os.makedirs('/tmp/claude-0/run',exist_ok=True);json.dump(bad,open(path,'w'))
    act(pg,'nav',v='settings');act(pg,'sub',v='data')
    pg.set_input_files('#bkfin',path);pg.wait_for_timeout(400)
    if pg.locator('[data-a=doimport]').count(): pg.click('[data-a=doimport]');pg.wait_for_timeout(500)
    s=st(pg);print('3 Sicherung geladen',[i['name'] for i in s['items']]==['Apfel'],'Farbe/Schrift sicher',s['set']['accent']=='#39FF14' and s['set']['fs']==18)
    act(pg,'nav',v='list');check(pg,'Liste nach Sicherung');act(pg,'quick');check(pg,'Listen-Auswahl');closeall(pg)
    for v in ['lists','cards','settings']: act(pg,'nav',v=v);check(pg,'Ansicht '+v+' (Sicherung)')
    act(pg,'nav',v='settings')
    for sb in ['lists','cats','look']: act(pg,'sub',v=sb);check(pg,'Einstellungen '+sb)
    act(pg,'cardshow',id=s['cards'][0]['id']);check(pg,'Kundenkarte');closeall(pg)
    print('4 nichts ausgeführt, nichts eingeschleust',found==[], found[:3])
    # 5 Rezept aus Zwischenablage als HTML (präparierte Webseite): kein Code, Text kommt an
    closeall(pg)
    if pg.locator('[data-a=onname]').count():act(pg,'onname')
    act(pg,'nav',v='list');act(pg,'paste');pg.wait_for_selector('#pastetx')
    def paste(sel,h):
        pg.evaluate('''([sel,h])=>{window.pwn=0;var dt=new DataTransfer();dt.setData('text/html',h);var e=new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true});var el=document.querySelector(sel);el.focus();el.dispatchEvent(e)}''',[sel,h]);pg.wait_for_timeout(700)
    H='<img src=x onerror="window.pwn=1"><svg><image href=x onerror="window.pwn=2"></svg><p>200 g Mehl</p><p>3 Eier</p><iframe srcdoc="<script>parent.pwn=3</script>"></iframe>'
    paste('#pastetx',H);v=pg.input_value('#pastetx')
    print('5 HTML ins Rezeptfeld: kein Code',pg.evaluate('window.pwn')==0,'Text da','200 g Mehl' in v and '3 Eier' in v)
    pg.click('.vhd .bk');pg.wait_for_timeout(200)
    paste('#dn',H);print('5 HTML ins Produktfeld: kein Code',pg.evaluate('window.pwn')==0,'Rezept offen',pg.locator('input[data-f=n]').count()>=2)
    closeall(pg)
    print(errs)
    b.close()
