import os;ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import json,re,sys
from playwright.sync_api import sync_playwright
D=json.load(open(ROOT+'/build/data.json'))
def names(ch,race):
  s=set()
  for tr in D['TREES'][ch]['trees']:
    for t in tr['talents']: s.add(t['n'])
  for n,a in D['ABIL'].items():
    if a['cls']==ch: s.add(n)
    if a['cls']=='race' and a['l'].startswith(race): s.add(n)
  return s
P=names('pal','Human')|{'Seal','Judgement','Paladin','Human','Will to Survive','Ruthless','The Human Spirit','Perception','Bastion of Stormwind'}
W=names('war','Dwarf')|{'Warrior','Dwarf','Stoneform','Find Treasure',"Artisan's Precision",'Big Game Hunter','Charge','Rend','Rage'}
Mg=names('mag','Gnome')|{'Mage','Gnome','Gnomes','Escape Artist','Expansive Mind','Engineering Specialization','Eureka!','Coldridge','Coldridge Valley','Kharanos','Anvilmar','Bink','Glyphic Memorandum','Mage-tastic Gizmonitor'}
Dn=names('dru','Skyborne')|{'Druid','Skyborne','Zephras','Zephras Isle','High Order','Windshaper','Walk on Air','Read Leyline','Wind Blessed','Elemental Insight','Valanaar','Feral','Feral Cat','Moonglade','Lotheluum Starbreeze','Bear Form','Cat Form','Moonkin Form','Feralheart'}
NE={'Night Elf','Shadowmeld','Quickness','Wisp Spirit','Teldrassil','Shadowglen','Dolanaar','Gritroot Staff'}
common=(P&W)|(P&Dn)|(W&Dn)|(P&Mg)|(W&Mg)|(Dn&Mg)
import os.path as _op
_wf=ROOT+'/build/whitelist17.json'
WJ=json.load(open(_wf if _op.exists(_wf) else ROOT+'/build/whitelist14.json')) if len(sys.argv)>1 else {}
WL=set()
own={'pal':P,'war':W,'dru':Dn,'mag':Mg}
deny={'pal':sorted((((W|Dn|Mg)-P)-set(WJ.get('pal',[])))|NE,key=len,reverse=True),'war':sorted((((P|Dn|Mg)-W)-set(WJ.get('war',[])))|NE,key=len,reverse=True),'dru':sorted((((P|W|Mg)-Dn)-set(WJ.get('dru',[])))|NE,key=len,reverse=True),'mag':sorted((((P|W|Dn)-Mg)-set(WJ.get('mag',[])))|NE,key=len,reverse=True)}
print("common",sorted(common))
JS="""(()=>{const c=document.body.cloneNode(true);c.querySelectorAll('script,style,[data-scope-ui]').forEach(e=>e.remove());let t=c.textContent+'\\n';const tip=document.getElementById('tip');for(const a of document.querySelectorAll('.ab')){a.dispatchEvent(new MouseEvent('mouseover',{bubbles:true}));t+=tip.textContent+'\\n'}for(const n of document.querySelectorAll('.node')){n.dispatchEvent(new MouseEvent('mouseover',{bubbles:true}));t+=tip.textContent+'\\n'}return t})()"""
def scan(pg,ch):
  hits={}
  for i in range(1,9):
    pg.keyboard.press(str(i));pg.wait_for_timeout(150)
    txt=pg.evaluate(JS)
    if pg.evaluate("S.tab")=="prof":
      for pm in ["gold","class"]:
        pg.click(f'[data-pm="{pm}"]');pg.wait_for_timeout(100);txt+="\n"+pg.evaluate(JS)
    tab=pg.evaluate("S.tab")
    for w in sorted(own[ch],key=len,reverse=True): txt=re.sub(r'(?<![\w])'+re.escape(w)+r'(?![\w])',' ',txt)
    for w in deny[ch]:
      for m in re.finditer(r'(?<![\w])'+re.escape(w)+r'(?![\w])',txt):
        ctx=txt[max(0,m.start()-50):m.end()+50].replace('\n',' ')
        hits.setdefault((tab,w),ctx)
  return hits
TOT=[0]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page(viewport={"width":1360,"height":900})
  pg.goto("file://"+ROOT+"/index.html");pg.wait_for_timeout(400)
  for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
   for lv in ['1','25','60']:
    pg.keyboard.press(key);pg.locator('#slider').fill(lv);pg.wait_for_timeout(200)
    h=scan(pg,ch);print("==",ch,lv,len(h));TOT[0]+=len(h)
    for k,v in h.items(): print(k,"|",v)
  b.close()
print("TOTAL leak hits:",TOT[0]);raise SystemExit(1 if TOT[0] else 0)
