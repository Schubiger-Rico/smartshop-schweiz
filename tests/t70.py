# Nichts ragt hinaus, nichts wird abgeschnitten – in allen Ansichten, Einstellungs-Sparten, im Menü (auch «Im Bau»), in der offenen Eingabe
# und (bei 375 px / Schrift 32 / Menü «Gross») in allen Fenstern, die sich per Knopf öffnen (eine Stufe tief). Gewollte «…» zählen nicht.
# Grössen: 375/32 (Klicks), 393/24, 320/40 (Sehen, Klassisch), 430/16. iPhone-Kennung, dunkel. Netz gesperrt, window.open/alert/confirm stumm.
import os,sys,json,time,datetime
from playwright.sync_api import sync_playwright
APP='file://'+os.getcwd()+'/index.html'
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
CONF={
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
    pg.goto(APP);pg.wait_for_timeout(120)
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
        pg.evaluate("document.querySelector('#hamb').click()")
        if kind=='menumore':pg.evaluate("document.querySelector('[data-a=more]').click()")
    pg.wait_for_timeout(120)
res={}
def rep(where,lst):
    for x in lst:res.setdefault(x,set()).add(where)
errs=[]
def run(b,CFG,MODE):
    c=CONF[CFG]
    ctx=b.new_context(viewport={'width':c['w'],'height':c['h']},user_agent=IOS,color_scheme='dark')
    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
    ctx.add_init_script("window.open=function(){return null};window.alert=function(){};window.confirm=function(){return true};window.prompt=function(){return null};")
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP);pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c))
    done=set();n=0;tag='%d/%d '%(c['w'],c['fs'])
    for kind,v in PAGES:
        where=tag+kind+':'+v
        goto(pg,kind,v);rep(where,pg.evaluate(CHK))
        if MODE!='click':continue
        for i,a,k,insh,inm in pg.evaluate(LIST):
            if a in SKIP or (k in done and not insh):continue
            done.add(k)
            try:
                pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c));goto(pg,kind,v)
                if not pg.evaluate(CLICK,i):continue
                pg.wait_for_timeout(150);n+=1
                if not pg.url.startswith(APP):pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));continue
                w2=where+' › '+k;rep(w2,pg.evaluate(CHK))
                if pg.locator('.sheet').count() and not insh:
                    for j,a2,k2,_,_ in [x for x in pg.evaluate(LIST) if x[3] and x[1] not in SKIP][:25]:
                        pg.evaluate("s=>localStorage.setItem('sebu.v1',JSON.stringify(s))",state(c));goto(pg,kind,v);pg.evaluate(CLICK,i);pg.wait_for_timeout(120)
                        if not pg.evaluate(CLICK,j):continue
                        pg.wait_for_timeout(150);n+=1
                        if not pg.url.startswith(APP):pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));continue
                        rep(w2+' › '+k2,pg.evaluate(CHK))
            except Exception as ex:
                rep(where+' › '+k,['FEHLER '+str(ex)[:80]])
                pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    ctx.close();return n
with sync_playwright() as p:
    b=p.chromium.launch()
    n=run(b,'A','click')
    print('Klicks bei 375/32:',n,'(erwartet > 150)')
    for cf in ('B','C','D'):run(b,cf,'static')
    b.close()
for x,ws in sorted(res.items()):
    ws=sorted(ws);print(x,'|',len(ws),'x |',' ; '.join(ws[:4]))
bad=list(res)+([] if n>150 else ['zu wenige Klicks'])
print(sorted(set(errs))[:10] if not bad else ['Darstellungsfehler']+bad[:5])
