# Tippfeld sichtbar: in allen Ansichten, Einstellungs-Sparten und Fenstern (eine Stufe tief angetippt) wird jedes Eingabefeld bei offener iPhone-Tastatur
# (visualViewport nachgebaut, 300 px) fokussiert: Feld liegt über der Tastatur, wird von nichts verdeckt, Fenster endet über der Tastatur.
import os,sys,json,time,datetime
from playwright.sync_api import sync_playwright
APP='file://'+os.getcwd()+'/index.html'
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
CONF0={
 'A':dict(w=375,h=667,fs=32,set={'mode':'gross','contrast':'strong','hand':'right'}),
 'B':dict(w=393,h=852,fs=24,set={'hand':'left','depth':'3d'}),
 'C':dict(w=320,h=568,fs=40,set={'axThick':True,'axSee':True,'depth':'classic','hand':'both'}),
 'D':dict(w=430,h=932,fs=16,set={}),
}
SKIP={'parkok','parknosc','parkscnew','remind','fbsend','nav','sub','menu','shclose','hgo','undo','rmall','reset','wipe','doimport','bkload','greetx'}
CHK=r"""()=>{var W=document.documentElement.clientWidth,H=innerHeight,o=[];
function nm(e){return (e.dataset&&(e.dataset.a?e.dataset.a+(e.dataset.v?'='+e.dataset.v:''):'')||e.id||(typeof e.className==='string'?e.className:'')||e.tagName).toString().slice(0,40)}
function sx(p){var x=getComputedStyle(p).overflowX;return x==='auto'||x==='scroll'||x==='hidden'||x==='clip'}
function inScroll(e){for(var p=e.parentElement;p&&p!==document.body;p=p.parentElement){if(p.id==='app')return false;if(sx(p))return true}return false}
var INT='.wrow,.wheels,.wheel,#sug,.sugs,.abc,.seg,.hzs,.pal,.ncpal,.emo,.tiles';
document.querySelectorAll('#app *').forEach(function(e){if(e.offsetParent===null&&getComputedStyle(e).position!=='fixed')return;if(e.closest('#greet,.undo,#toast'))return;var b=e.getBoundingClientRect();if(!b.width||!b.height)return;
 if((b.right>W+1||b.left<-1)&&!inScroll(e))o.push('raus:'+nm(e));
 if(e.tagName==='BUTTON'&&e.id!=='hamb'&&getComputedStyle(e).textOverflow!=='ellipsis'&&![].some.call(e.querySelectorAll('*'),function(d){return getComputedStyle(d).textOverflow==='ellipsis'})){var r=document.createRange();r.selectNodeContents(e);var q=r.getBoundingClientRect();if(q.width&&(q.left<b.left-2||q.right>b.right+2))o.push('Text>Knopf:'+nm(e))}
 var cs=getComputedStyle(e);if(cs.textOverflow!=='ellipsis'&&(cs.overflowX==='hidden'||cs.overflowX==='auto'||cs.overflowX==='scroll'||cs.overflowX==='clip')&&e.id!=='app'&&e.scrollWidth>e.clientWidth+2&&!e.matches(INT)&&!e.closest(INT)&&e.tagName!=='INPUT'&&e.tagName!=='TEXTAREA'&&e.tagName!=='SELECT')o.push('abgeschnitten:'+nm(e)+'('+e.scrollWidth+'>'+e.clientWidth+')');
});
var sp=document.querySelector('.sheet>div');if(sp){var r=sp.getBoundingClientRect(),oy=getComputedStyle(sp).overflowY;if(r.left<-1||r.right>W+1)o.push('Fenster raus');if((r.top<-1||r.bottom>H+1)&&oy!=='auto'&&oy!=='scroll')o.push('Fenster zu hoch')}
var m=document.querySelector('.menu');if(m){var r2=m.getBoundingClientRect();if(r2.left<0||r2.right>W)o.push('Menü raus')}
if(document.documentElement.scrollWidth>W+1)o.push('waagrecht scrollbar');
return [...new Set(o)]}"""
LIST=r"""()=>{var out=[],seen={};document.querySelectorAll('#app [data-a],#app input[type=checkbox][data-chg]').forEach(function(e,i){
 if(e.tagName==='A')return;var b=e.getBoundingClientRect();if(!b.width||!b.height)return;var a=e.dataset.a||('chg:'+e.dataset.chg);var k=a+'|'+(e.dataset.v||'');if(seen[k])return;seen[k]=1;out.push([i,a,k,!!e.closest('.sheet'),!!e.closest('.menu')])});return out}"""
CLICK=r"""(i)=>{var e=document.querySelectorAll('#app [data-a],#app input[type=checkbox][data-chg]')[i];if(!e)return false;e.click();return true}"""
today=datetime.date.today().isoformat()
def state(c):
    s={'ob':{'done':True,'hq':1,'tq':1,'vq':1,'name':'Rico'},
       'set':dict({'greet':'off','news':False,'fs':c['fs'],'view':'full','park':'easypark','quick':'lists','dm':'auto','gpsLive':False},**c['set']),
       'items':[{'id':'a','name':'Mandeln gemahlen','qty':1,'unit':'Stk','stores':['Migros']},{'id':'b','name':'Vollkorn-Toastbrot extra gross mit Kernen','qty':2,'unit':'Stk','urg':True},
                {'id':'c','name':'Eier','qty':6,'unit':'Stk','today':today,'stores':['Coop','Aligro Dietlikon']},{'id':'d','name':'Mehl','qty':3,'unit':'× 500 g','list':'L1'}],
       'favs':[{'id':'f1','name':'Milch','qty':1,'unit':'l'},{'id':'f2','name':'Zahnpasta sensitive extra frisch','qty':1,'unit':'Stk'}],
       'hist':[{'id':'h1','name':'Snickers','qty':1,'unit':'Stk','date':'2026-12-01T10:00:00Z','store':'Coop'},{'id':'h2','name':'Emmentaler','qty':2,'unit':'Stk','date':'2026-12-02T10:00:00Z','store':'Migros'}],
       'lists':[{'id':'L0','name':'Allgemein'},{'id':'L1','name':'Grosseinkauf Aligro Dietlikon Samstag','store':'Aligro Dietlikon'}],
       'cards':[{'id':'c1','name':'Cumulus','store':'Migros','code':'2099123456786'},{'id':'c2','name':'Supercard mit sehr langem Namen','store':'Coop','code':'ABC123456'}],
       'mine':[{'name':'Hofladen Müller Oberembrach','lat':47.48,'lon':8.62,'r':40}],
       'deals':[{'own':True,'chain':'Coop','product':'Eier Freiland 10 Stück','price':4.5,'normal':6.2,'qty':10,'unit':'Stk','from':today,'to':'2026-12-31'}],
       'prices':{'Eier':[{'p':4.5,'s':'Coop','d':'2026-12-01'}]}}
    return s
NAVV=['list','lists','favs','deals','shops','cards','teilen','recommend','settings','test','advice','ideas','events','stamm','kipro']
SUBS=['profil','easy','liste','lists','look','lang','cats','favs','gps','stores','learn','share','types','price','ai','plan','tour','data']
PAGES=[('v',v) for v in NAVV]+[('s',s) for s in SUBS]+[('menu',''),('menumore',''),('dn','')]
def inject(pg,a,v=''):
    pg.evaluate("([a,v])=>{var x=document.createElement('button');x.dataset.a=a;if(v)x.dataset.v=v;x.style.display='none';document.querySelector('#app').appendChild(x);x.click();x.remove()}",[a,v])
def goto(pg,kind,v):
    pg.goto(APP);pg.wait_for_selector('#app *',timeout=8000);pg.wait_for_timeout(150)
    if kind=='v' and v!='list':inject(pg,'nav',v)
    if kind=='s':
        inject(pg,'nav','settings');inject(pg,'sub',v)
        if v=='liste':
            for sel in ('#limore','#lione'):
                if pg.locator(sel).count():pg.evaluate("s=>document.querySelector(s).click()",sel)
    if kind=='v' and v=='settings' and pg.locator('#setmore').count():pg.evaluate("document.querySelector('#setmore').click()")
    if kind=='dn':
        pg.evaluate("(()=>{var d=document.querySelector('#dn');if(d){d.focus();d.dispatchEvent(new FocusEvent('focusin',{bubbles:true}))}})()")
    if kind in('menu','menumore'):
        pg.wait_for_selector('#hamb',timeout=8000)
        pg.evaluate("document.querySelector('#hamb').click()")
        if kind=='menumore':pg.evaluate("document.querySelector('[data-a=more]').click()")
    pg.wait_for_timeout(120)

CONF={'A':dict(w=375,h=667,fs=32,set={'mode':'gross','hand':'right'}),'B':dict(w=390,h=844,fs=18,set={'hand':'left'}),'C':dict(w=320,h=568,fs=24,set={'hand':'both','depth':'3d'})}
FAKE="""(function(){var vv=new EventTarget();vv.height=window.innerHeight;vv.width=window.innerWidth;vv.offsetTop=0;vv.offsetLeft=0;vv.scale=1;vv.pageTop=0;vv.pageLeft=0;
Object.defineProperty(window,'visualViewport',{value:vv,configurable:true});
window.__kb=function(px){vv.height=window.innerHeight-px;vv.offsetTop=0;vv.dispatchEvent(new Event('resize'));vv.dispatchEvent(new Event('scroll'))}})()"""
FIELDS=r"""()=>{return [].slice.call(document.querySelectorAll(document.querySelector('.sheet')?'.sheet input,.sheet textarea':'#app input,#app textarea')).filter(function(e){var t=(e.type||'').toLowerCase();if(['checkbox','radio','hidden','file','range','color','button','submit'].indexOf(t)>-1)return false;
  if(e.disabled||e.readOnly)return false;var b=e.getBoundingClientRect();if(!b.width||!b.height)return false;var cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none'||cs.opacity==='0'||cs.pointerEvents==='none')return false;return true}).map(function(e){return (e.id||e.dataset.chg||e.dataset.f||e.name||(Object.keys(e.dataset)[0]||'')||e.type||'?')})}"""
FOCUS=r"""([k,n])=>{var all=[].slice.call(document.querySelectorAll(document.querySelector('.sheet')?'.sheet input,.sheet textarea':'#app input,#app textarea')).filter(function(e){var t=(e.type||'').toLowerCase();if(['checkbox','radio','hidden','file','range','color','button','submit'].indexOf(t)>-1)return false;if(e.disabled||e.readOnly)return false;var b=e.getBoundingClientRect();return b.width&&b.height&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).pointerEvents!=='none'});
  var e=all.filter(function(x){return (x.id||x.dataset.chg||x.dataset.f||x.name||x.type||'?')===k})[n];if(!e)return false;window.__kb(KB);e.focus();return true}""".replace('KB','300')
MEAS=r"""([k,n])=>{var vv=window.visualViewport,W=document.documentElement.clientWidth,all=[].slice.call(document.querySelectorAll(document.querySelector('.sheet')?'.sheet input,.sheet textarea':'#app input,#app textarea')).filter(function(e){var t=(e.type||'').toLowerCase();if(['checkbox','radio','hidden','file','range','color','button','submit'].indexOf(t)>-1)return false;if(e.disabled||e.readOnly)return false;var b=e.getBoundingClientRect();return b.width&&b.height&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).pointerEvents!=='none'});
  var e=document.activeElement&&all.indexOf(document.activeElement)>-1?document.activeElement:all.filter(function(x){return (x.id||x.dataset.chg||x.dataset.f||x.name||x.type||'?')===k})[n];if(!e)return ['weg'];
  var o=[],vvB=vv.height+vv.offsetTop,fixed=false,sh=e.closest('.sheet');for(var p=e;p&&p!==document.documentElement;p=p.parentElement)if(getComputedStyle(p).position==='fixed'){fixed=true;break}
  var r=e.getBoundingClientRect();
  if(!fixed){ /* Safari schiebt die Seite so, dass das Feld über der Tastatur liegt */ var d=r.bottom-(vvB-8);if(d>0)window.scrollBy(0,d);r=e.getBoundingClientRect();if(r.top<0){window.scrollBy(0,r.top-8);r=e.getBoundingClientRect()}}
  if(fixed&&r.bottom>vvB+1)o.push('unter der Tastatur '+Math.round(r.bottom)+'>'+Math.round(vvB));
  if(r.top<-1)o.push('oben abgeschnitten '+Math.round(r.top));
  if(r.left<-1||r.right>W+1)o.push('seitlich raus');
  if(sh){var sd=sh.querySelector(':scope>div').getBoundingClientRect();if(sd.bottom>vvB+1)o.push('Fenster reicht unter die Tastatur '+Math.round(sd.bottom)+'>'+Math.round(vvB));
    var cl=e.getBoundingClientRect(),sc=sh.querySelector(':scope>div').getBoundingClientRect();if(cl.top<sc.top-1||cl.bottom>sc.bottom+1)o.push('im Fenster nicht im Bild')}
  var cy=Math.min(Math.max(r.top+r.height/2,1),vvB-1),top=document.elementFromPoint(r.left+r.width/2,cy);
  if(r.bottom<=vvB&&top&&!(top===e||e.contains(top)||(top.tagName==='LABEL'&&top.contains(e))||(top.contains(e)&&!/^(HTML|BODY)$/.test(top.tagName)&&!sh&&top.id!=='app')))o.push('verdeckt von '+top.tagName+'.'+(top.id||(typeof top.className==='string'?top.className:'svg')).toString().slice(0,24)+' '+top.outerHTML.replace(/\s+/g,' ').slice(0,60)+' | Feld '+e.outerHTML.replace(/\s+/g,' ').slice(0,90)+' @'+Math.round(r.left)+','+Math.round(r.top)+','+Math.round(r.width)+'x'+Math.round(r.height)+' pe='+getComputedStyle(e).pointerEvents);
  return o}"""
RESET="()=>{window.__kb(0);if(document.activeElement&&document.activeElement.blur)document.activeElement.blur()}"
bad={};total=[0];SKIPW=('tour|','newsall','newsshow')
errs=[]
def fields(pg,where):
    if any(x in where for x in SKIPW):return
    ks=pg.evaluate(FIELDS);seen={}
    if pg.locator('.menu').count():ks=[k for k in ks if k=='msq']
    if 'more' in where:ks=[k for k in ks if k!='msq']
    if where.split(' ',1)[-1].startswith('menu'):ks=[k for k in ks if k=='msq']
    for k in ks:
        n=seen.get(k,0);seen[k]=n+1
        try:
            if not pg.evaluate(FOCUS,[k,n]):continue
            pg.wait_for_timeout(450);total[0]+=1
            for m in pg.evaluate(MEAS,[k,n]):bad.setdefault((k,m),set()).add(where)
        except Exception as ex:
            bad.setdefault((k,'FEHLER '+str(ex)[:60]),set()).add(where)
        finally:
            try:pg.evaluate(RESET);pg.wait_for_timeout(120)
            except Exception:pass
def run(b,CFG,MODE):
    c=CONF[CFG]
    ctx=b.new_context(viewport={'width':c['w'],'height':c['h']},user_agent=IOS,color_scheme='dark',has_touch=True,is_mobile=True)
    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
    ctx.add_init_script("window.open=function(){return null};window.alert=function(){};window.confirm=function(){return true};window.prompt=function(){return null};")
    ctx.add_init_script(FAKE)
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c))
    done=set();n=0;tag='%d/%d '%(c['w'],c['fs'])
    # Einstieg (Name) ohne fertige Begrüssung
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",{'set':{'fs':c['fs']}});pg.goto(APP);pg.wait_for_timeout(300);fields(pg,tag+'Einstieg')
    pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c))
    for kind,v in PAGES:
        where=tag+kind+':'+v
        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c));goto(pg,kind,v);fields(pg,where)
        if MODE!='click':continue
        for i,a,k,insh,inm in pg.evaluate(LIST):
            if a in SKIP or (k in done and not insh):continue
            done.add(k)
            try:
                pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c));goto(pg,kind,v)
                if not pg.evaluate(CLICK,i):continue
                pg.wait_for_timeout(150);n+=1
                if not pg.url.startswith(APP):pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));continue
                w2=where+' › '+k;fields(pg,w2)
                if pg.locator('.sheet').count() and not insh:
                    for j,a2,k2,_,_ in [x for x in pg.evaluate(LIST) if x[3] and x[1] not in SKIP][:25]:
                        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c));goto(pg,kind,v);pg.evaluate(CLICK,i);pg.wait_for_timeout(120)
                        if not pg.evaluate(CLICK,j):continue
                        pg.wait_for_timeout(150);n+=1
                        if not pg.url.startswith(APP):pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));continue
                        fields(pg,w2+' › '+k2)
            except Exception as ex:
                bad.setdefault(('?','FEHLER '+str(ex)[:60]),set()).add(where+' › '+k)
                pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    ctx.close();return n
# Schnelllauf (Standard): nur Seiten mit Eingabefeldern, mit allen Knöpfen/Fenstern; FULL=1 = alle Seiten (~10 Min.); PG=v:lists,s:cats = Auswahl
SHORT='v:list,v:favs,v:lists,v:cards,v:teilen,v:test,v:advice,s:profil,s:liste,s:lists,s:cats,s:stores,s:types,s:data,s:share,s:ai,s:price,menu:,dn:'
if os.environ.get('PG') or not os.environ.get('FULL'):PAGES=[x for x in PAGES if x[0]+':'+x[1] in (os.environ.get('PG') or SHORT).split(',')]
with sync_playwright() as p:
    b=p.chromium.launch()
    n=run(b,'A','click')
    print('Klicks bei 375/32:',n,'Felder geprüft:',total[0])
    for cf in ('B','C'):run(b,cf,'static')
    print('Felder insgesamt geprüft:',total[0],'(erwartet > 60)')
    b.close()
for (k,m),ws in sorted(bad.items()):
    ws=sorted(ws);print(k,'|',m,'|',len(ws),'x |',' ; '.join(ws[:3]))
print(sorted(set(errs))[:10] if not bad and total[0]>60 else ['Tippfeld-Fehler']+[str(x) for x in list(bad)[:5]]+([] if total[0]>60 else ['zu wenige Felder']))
