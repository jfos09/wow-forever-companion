# ======================= v19.4: biweekly refresh (Fri Jan 1, 2027) =======================
# Reads the frozen v19.3 data (data1930.json), writes data.json. Idempotent.
import json, os, re, hashlib
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data1930.json'))
V=24
TF={c:f'https://talentsforever.com/export/{c}.json' for c in ['paladin','warrior','druid','mage']}
def A(scope,date,status,title,text,url): return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=V)

CLS={'pal':'paladin','war':'warrior','dru':'druid','mag':'mage'}
changed={}
for c,cls in CLS.items():
  p=ROOT+f'/build/exports194/{cls}.json';raw=open(p,'rb').read();X=json.loads(raw)
  byname={t['name']:t for tr in X['talents']['trees'] for t in tr['talents']}
  for tr in D['TREES'][c]['trees']:
    for t in tr['talents']:
      x=byname.get(t['n'])
      if not x:continue
      nd=x['desc'] if isinstance(x['desc'],list) else [x['desc']]
      if nd!=t['desc']:t['desc']=nd;changed.setdefault(c,[]).append(t['n'])
      if x.get('max') and x['max']!=t['max']:t['max']=x['max'];changed.setdefault(c,[]).append(t['n']+' (max)')
  D['TREES'][c]['generated']=X['generated']
  for k,v in X['spell_desc'].items():
    _,name,rank=k.split('|')
    a=D['ABIL'].get(name)
    if not a or a['cls']!=c or not v.get('d'):continue
    if name in ('Polymorph Pig','Polymorph'):continue   # Polymorph variants: wording only
    m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
    dd=v['d'] if isinstance(v['d'],str) else '\n'.join(v['d'])
    if r==a['rk'] and dd!=a['d']:a['d']=dd;changed.setdefault(c,[]).append(name+' (spell)')
  au=D['AUDIT'].setdefault(cls,{})
  au.update(prev_generated=au.get('generated'),prev_sha256=au.get('sha256'),prev_retrieved=au.get('retrieved'),generated=X['generated'],sha256=hashlib.sha256(raw).hexdigest(),retrieved='2027-01-01',url=TF[cls])

assert set(changed)=={'mag'},changed
assert set(changed['mag'])=={'Arcane Blast','Arcane Blast (spell)','Arcane Wrath','Arcane Wrath (spell)','Pyroblast','Pyroblast (spell)','Arcane Missiles (spell)','Fire Blast (spell)','Fireball (spell)','Scorch (spell)'},changed
P=json.load(open(ROOT+'/build/exports194/paladin.json'))
assert P['spell_desc']['Paladin|Oath of Light|'+next(k.split('|')[2] for k in P['spell_desc'] if k.startswith('Paladin|Oath of Light|'))]['d']==D['ABIL']['Oath of Light']['d']

# ---------- how spells are learned ----------
def route(c,start,old,new):
  row=next(r for r in D[c] if r['min']==start)
  assert old in row['train'],(c,start,row['train'])
  row['train']=row['train'].replace(old,new,1)

route('PAL',16,'20: Blessing of Kings, Consecration, Exorcism, Flash of Light','20: Blessing of Kings, Consecration, Exorcism, Flash of Light; Sense Undead (quest: The Tome of Valor)')
route('PAL',56,'60: Greater Blessing of Kings; top ranks','60: Greater Blessing of Kings; top ranks. From books: Blessing of Wisdom rank 6, Holy Light rank 9, Blessing of Might rank 7')
route('WAR',6,'10: Bloodrage, Defensive Stance, Sunder Armor, Taunt','10: Bloodrage; from quests: Defensive Stance, Sunder Armor, Taunt')
route('WAR',26,'30: Berserker Rage, Berserker Stance (quest), Intercept','30: Berserker Rage, Berserker Stance (quest), Intercept (quest)')
route('WAR',56,'Top ranks','Top ranks. From books: Heroic Strike rank 9, Battle Shout rank 7, Revenge rank 6')
route('DRU',46,'50: Gift of the Wild','50: Gift of the Wild (book)')
route('DRU',56,'','60: from books: Starfire rank 7, Ferocious Bite rank 6, Gift of the Wild rank 2, Healing Touch rank 11, Rejuvenation rank 11')
route('MAG',56,'58: Conjure Mana Ruby','58: Conjure Mana Ruby, Cone of Cold rank 5')

D['ABIL']['Sense Undead']['lv']='Learned from the quest The Tome of Valor, from level 20'
for n in ['Defensive Stance','Sunder Armor','Taunt','Intercept']:
  D['ABIL'][n]['lv']=D['ABIL'][n]['lv']+' (quest)'
D['ABIL']['Gift of the Wild']['lv']='Learned at level 50 (book)'

# ---------- builds counts, Jan 1 ----------
R=[('counted Dec 26','counted Jan 1'),
   ('43,761','45,343'),('30,445','31,649'),('22,589','24,455'),('41,342','42,461'),
   ('Feral Combat 48%, Balance 27%, Restoration 25%','Feral Combat 49%, Balance 26%, Restoration 25%'),
   ('Feral leads 48%','Feral leads 49%'),
   ('Dec 26 count','Jan 1 count'),('Dec 26 builds count','Jan 1 builds count'),
   ('Dec 26 level-60 tree split','Jan 1 level-60 tree split'),
   ('builds count (Dec 26, since Nov 25)','builds count (Jan 1, since Nov 25)'),
   ('then Frost 18/0/33, then Arcane 36/12/3','then Arcane 36/12/3, then Frost 18/0/33')]
def walk(o):
  if isinstance(o,dict):return {k:walk(v) for k,v in o.items()}
  if isinstance(o,list):return [walk(v) for v in o]
  if isinstance(o,str):
    for a,b in R:o=o.replace(a,b)
    return o
  return o
for k in list(D.keys()):
  if k in ('NEWS','GOLD','LOG','ADDONS'):continue
  D[k]=walk(D[k])

# ---------- expired event banners ----------
D['DEADLINES']=[x for x in D['DEADLINES'] if x['id'] not in ('stv-fishing-2026-12-27','wsg-cta-2026-12')]

N=[
 A('paladin','2027-01-01','Leveling','Seal of Fury, Sense Undead and spells learned from books',
   'Judging Seal of Fury deals 71 to 77 Holy damage at rank 4 (level 34), 91 to 99 at rank 5 (42), 115 to 123 at rank 6 (50), and 126 to 136 at rank 7 (58). This mainly matters for Prot B. Sense Undead comes from The Tome of Valor quest, from level 20. At level 60, Blessing of Wisdom rank 6, Holy Light rank 9 and Blessing of Might rank 7 come from books rather than trainers. Ret A 12/8/31 stays the default; Prot B stays the alternative.',TF['paladin']),
 A('warrior','2027-01-01','Leveling','Which abilities come from quests or books',
   'Defensive Stance, Sunder Armor and Taunt (level 10), plus Berserker Stance and Intercept (level 30), come from quests. At level 60, Heroic Strike rank 9, Battle Shout rank 7 and Revenge rank 6 come from books rather than trainers. Arms stays the recommended two-hander leveling spec; two-handed Fury stays your option.',TF['warrior']),
 A('druid','2027-01-01','Leveling','Gift of the Wild and other ranks learned from books',
   'Gift of the Wild rank 1 at level 50 comes from a book, not a trainer. At level 60, Gift of the Wild rank 2, Starfire rank 7, Ferocious Bite rank 6, Healing Touch rank 11 and Rejuvenation rank 11 also come from books. Feral Cat 9/32/10 stays the default; Balance 38/0/13 stays the alternative.',TF['druid']),
 A('mage','2026-12-22','Spell update','Fire and Arcane tooltips now show the Dec 22 damage',
   'The tooltips for Pyroblast, Fire Blast, Fireball, Scorch, Arcane Missiles, Arcane Blast and the Arcane talent in row 5 of the Arcane tree now include the Dec 22 base damage increases. For example, Fireball rank 1 deals 16 to 24 Fire damage (was 14 to 22) plus 2 more over 4 sec. Frost 5/0/46 stays the default; Arcane 38/10/3 stays the alternative.',TF['mage']),
 A('mage','2027-01-01','Leveling','Cone of Cold rank 5 at level 58',
   'Cone of Cold rank 5 is learned at level 58. It costs 555 Mana and is instant, with a 10 sec cooldown. Targets in front of you take 328 to 358 Frost damage and are slowed by 40% for 6 sec; the first 4 targets hit are slowed by an additional 10% for an additional 3 sec.',TF['mage']),
]
D['NEWS']=N+D['NEWS']

L=[
 ['v19.4 — Seal of Fury ranks 4–7 Judgement damage corrected; Sense Undead comes from The Tome of Valor; level 60 book ranks added.','Updated',TF['paladin'],'paladin'],
 ['v19.4 — Quest-learned and book-learned abilities marked in the leveling route.','Updated',TF['warrior'],'warrior'],
 ['v19.4 — Book-learned abilities marked in the leveling route.','Updated',TF['druid'],'druid'],
 ['v19.4 — Dec 22 Fire and Arcane damage now applied to spell and talent tooltips; Cone of Cold rank 5 added at level 58.','Updated',TF['mage'],'mage'],
 ['v19.4 — Builds counts refreshed to Jan 1; expired Dec 27 fishing and Dec 22–29 Warsong Gulch banners removed.','Updated','https://talentsforever.com/popular','shared'],
]
D['LOG']=L+D['LOG']

_s=json.dumps({k:v for k,v in D.items() if k not in ('NEWS','GOLD','LOG','ADDONS')},ensure_ascii=False)
_left=[_s[max(0,m.start()-80):m.end()+40] for m in re.finditer('Dec 26',_s)]
assert all(('New since Dec 26' in x) for x in _left),_left

D['CHECKED_PREV']=D['CHECKED']
D['CHECKED']='2027-01-01'
D['DATA_V']=V
D['NEW_LABEL']='New since Jan 1'
D['NEW_LABELS']=dict(D.get('NEW_LABELS') or {}, **{'24':'New since Jan 1'})
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v19.4 data ready',changed)
