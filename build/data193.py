# ======================= v19.3: weekly refresh (Sat Dec 26, 2026) =======================
# Reads the frozen v19.2 data (data1920.json), writes data.json. Idempotent.
import json, os, re, hashlib
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data1920.json'))
V=23

MAGEPOST='https://us.forums.blizzard.com/en/wow/t/mage-tuning-incoming-december-22/2457893'
BUILD='https://foreverdb.net/changelog/1.60.1.71619'
BUILDART='https://foreverdb.net/news/wow-forever-live-build-71619-datamine'
SHAPER='https://www.wowhead.com/news=384321/another-mage-gold-farm-removed-shapers-terrace-hotfixed-in-wow-forever'
CHILI='https://www.wowhead.com/news=384329/nerfs-to-dragonbreath-chili-and-oil-consumables-in-wow-forever'
ARCANUM='https://www.wowhead.com/news=384328/arcanum-of-rapidity-enchant-buffed-for-casters-in-wow-forever-hotfix'
GQ='https://www.wowhead.com/news=384325/complete-stratholme-and-scholomance-for-this-weeks-gold-quest-in-wow-forever'
EV='https://foreverdb.net/events'
FARM='https://foreverdb.net/auction-house/us-normal-alliance/farming'
MKT='https://foreverdb.net/auction-house/us-normal-alliance/market'
FA='https://github.com/neroxrw/foreverauras/releases'
TFB={c:f'https://talentsforever.com/{c}/builds' for c in ['paladin','warrior','druid','mage']}
def A(scope,date,status,title,text,url): return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=V)

# ---------- tooltips: Talents Forever exports regenerated Dec 21 ----------
CLS={'pal':'paladin','war':'warrior','dru':'druid','mag':'mage'}
changed={}
oath_spell=oath_talent=None
for c,cls in CLS.items():
  p=ROOT+f'/build/exports193/{cls}.json';raw=open(p,'rb').read();X=json.loads(raw)
  byname={t['name']:t for tr in X['talents']['trees'] for t in tr['talents']}
  for tr in D['TREES'][c]['trees']:
    for t in tr['talents']:
      x=byname.get(t['n'])
      if not x:continue
      if t['n']=='Oath of Light':oath_talent=x['desc'][0]
      nd=x['desc'] if isinstance(x['desc'],list) else [x['desc']]
      if nd!=t['desc']:t['desc']=nd;changed.setdefault(c,[]).append(t['n'])
      if x.get('max') and x['max']!=t['max']:t['max']=x['max'];changed.setdefault(c,[]).append(t['n']+' (max)')   # Iron Will is now 3 ranks
  D['TREES'][c]['generated']=X['generated']
  for k,v in X['spell_desc'].items():
    _,name,rank=k.split('|')
    a=D['ABIL'].get(name)
    if not a or a['cls']!=c or not v.get('d'):continue
    if name=='Oath of Light':oath_spell=v['d']
    if name in ('Polymorph Pig','Polymorph'):continue   # Polymorph variants (Pig/Turtle) share the name; wording only
    m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
    dd=v['d'] if isinstance(v['d'],str) else '\n'.join(v['d'])
    if r==a['rk'] and dd!=a['d']:a['d']=dd;changed.setdefault(c,[]).append(name+' (spell)')
  au=D['AUDIT'].setdefault(cls,{})
  au.update(prev_generated=au.get('generated'),prev_sha256=au.get('sha256'),prev_retrieved=au.get('retrieved'),generated=X['generated'],sha256=hashlib.sha256(raw).hexdigest(),retrieved='2026-12-26',url=f'https://talentsforever.com/export/{cls}.json')
# Oath of Light: the Dec 21 spellbook entry now matches the talent entry (600/350/600), so no special case is needed.
assert oath_spell and oath_spell==oath_talent==D['ABIL']['Oath of Light']['d'],(oath_spell,oath_talent)
# cost line from the same export
D['ABIL']["Light's Vigil"]['l']=D['ABIL']["Light's Vigil"]['l'].replace('584 Mana','585 Mana')
assert sorted(changed)==['mag','pal','war'],changed
assert set(changed['war'])>={'Bastion','Iron Will','Iron Will (max)','Mortal Strike','Mortal Strike (spell)','Spearing Strike','Enrage'},changed
assert set(changed['mag'])>={"Winter's Chill",'Ice Barrier','Mana Shield (spell)','Fire Ward (spell)','Frost Ward (spell)'},changed
assert 'Infusion of Light' in changed['pal'],changed
assert 'Polymorph' not in changed['mag'] and 'turtle' in D['ABIL']['Polymorph']['d']

# ---------- Talents Forever builds counts, Dec 26 ----------
R=[('counted Dec 19','counted Dec 26'),
   ('42,125','43,761'),('31,044','30,445'),('20,233','22,589'),('39,657','41,342'),
   ('Fury 40%, Protection 37%, Arms 23%','Fury 40%, Protection 36%, Arms 24%'),
   ('Protection 42%, Retribution 35%, Holy 23%','Protection 42%, Retribution 34%, Holy 24%'),
   ('Protection leads the tree 42%, Retribution 35% and Holy 23%','Protection leads the tree 42%, Retribution 34% and Holy 24%'),
   ('Feral Combat 47%, Balance 28%, Restoration 25%','Feral Combat 48%, Balance 27%, Restoration 25%'),
   ('Feral leads 47%','Feral leads 48%'),
   ('The #1 single build is Protection 7/5/39, then Fury 17/33/0, then Arms 32/18/1.','The #1 single build is Protection 7/5/39, then Arms 32/18/1, then Fury 17/33/0.'),
   ('Dec 19 count','Dec 26 count'),('Dec 19 builds count','Dec 26 builds count'),('Dec 19 level-60 tree split','Dec 26 level-60 tree split'),
   ('builds page counted Dec 19','builds page counted Dec 26'),('builds count (Dec 19, since Nov 25)','builds count (Dec 26, since Nov 25)'),('builds count (Dec 19','builds count (Dec 26'),
   ('It is the #4 single Druid build on Talents Forever’s Dec 26 count (38/0/13).','It is the #5 single Druid build on Talents Forever’s Dec 26 count (38/0/13).'),
   ('It is the #4 single build on the Dec 26 count.','It is the #5 single build on the Dec 26 count.'),]
def rep(s):
  for a,b in R: s=s.replace(a,b)
  return s
def walk(o):
  if isinstance(o,dict):return {k:walk(v) for k,v in o.items()}
  if isinstance(o,list):return [walk(v) for v in o]
  if isinstance(o,str):return rep(o)
  return o
for k in list(D.keys()):
  if k in ('NEWS','GOLD','LOG'):continue
  D[k]=walk(D[k])

# ---------- deadlines / banners: drop expired Dec 20 fishing and Dec 15–22 Arathi Basin, add this week's ----------
D['DEADLINES']=[x for x in D['DEADLINES'] if x['id'] not in ('stv-fishing-2026-12-20','ab-cta-2026-12')]
D['DEADLINES']+=[
 dict(id='stv-fishing-2026-12-27',scope='shared',until='2026-12-28T00:00:00Z',title='Stranglethorn Fishing Extravaganza: Sun Dec 27, 2–4 PM realm time',
      text='Weekly fishing contest in Stranglethorn Vale, 2:00–4:00 PM realm time. Optional.',url=EV),
 dict(id='ab-cta-2027-01',scope='shared',until='2027-01-12T16:00:00Z',title='Next Arathi Basin Call to Arms: Jan 5 – 12',
      text='Battleground bonus week, Tue Jan 5, 8:00 AM to Tue Jan 12, 8:00 AM realm time. Optional.',url=EV),
]

# ---------- news ----------
N=[
 A('mage','2026-12-22','Blizzard (posted Dec 21; live Tue Dec 22 US / Wed Dec 23 EU)','Dec 22 Mage tuning is live: Fire and Arcane damage up','Blizzard raised the base damage of several Fire and Arcane spells: Pyroblast (non-periodic) +11%, Fire Blast +9%, Fireball (non-periodic) +13%, Scorch +12%, Arcane Missiles +13%, Arcane Blast +14%, and the Arcane talent in row 5 of the Arcane tree +19%. Frost was not changed. Blizzard expects to make additional class changes in January. Your defaults stay the same: Frost 5/0/46 default, Arcane 38/10/3 alternative.',MAGEPOST),
 A('mage','2026-12-21','Wowhead Forever (Dec 21)','Shaper’s Terrace Lashers now cast Poison Bolt','Wowhead reports that the Lashers in Shaper’s Terrace now cast Poison Bolt, which nerfs the Mage gold farm there that used the terrain to keep mobs at range. Only matters for that level 58–60 farm.',SHAPER),
 A('mage','2026-12-26','Talents Forever builds (counted Dec 26)','Frost still leads Mage builds','Talents Forever’s builds page (41,342 plans with 41 or more points since the Oct 28 hotfixes, counted Dec 26): Frost 48%, Arcane 27%, Fire 25%, unchanged. The #1 single build is still Arcane 34/8/9. Frost 5/0/46 stays the default; Arcane 38/10/3 stays the alternative.',TFB['mage']),
 A('warrior','2026-12-21','Talents Forever (hotfix Dec 21)','Bastion now increases Physical damage only','Bastion ranks 1–5 now read “Increases all Physical damage you deal” by 2/4/6/8/10% while a shield is equipped, instead of “all damage”. The tooltip in the app is updated. Protection talent; your Arms and two-handed Fury plans do not use a shield.',TFB['warrior'].replace('/builds','/changes')),
 A('warrior','2026-12-24','Live build 1.60.1.71619 via ForeverDB (Dec 24)','Reckless Swings now uses a 1.5 sec global cooldown','The Fury talent Reckless Swings now triggers a 1.5 sec global cooldown instead of 1 sec. Its effect is unchanged: your next 4 melee attacks generate 5 additional Rage. Only matters if you take it.',BUILDART),
 A('warrior','2026-12-26','Talents Forever builds (counted Dec 26)','Prot 7/5/39 still #1; Arms 32/18/1 now #2','Talents Forever’s builds page (30,445 plans with 41 or more points since the Nov 3 hotfixes, counted Dec 26): Fury 40%, Protection 36%, Arms 24%. The #1 single build is still Protection 7/5/39; Arms 32/18/1 moved up to #2, and Fury 17/33/0 is #3. Arms stays the recommended two-hander leveling spec; current guides treat Fury as dual-wield. Two-handed Fury stays your option.',TFB['warrior']),
 A('paladin','2026-12-22','Wowhead Forever (Dec 22)','Dragonbreath Chili, Shadow Oil and Frost Oil no longer scale with spell power','Wowhead reports that Dragonbreath Chili, Shadow Oil and Frost Oil lost their spell power scaling, a change aimed at specs that use melee weapons and spell power, including Retribution and Protection Paladins. Mostly a level 60 consumable choice.',CHILI),
 A('paladin','2026-12-24','Live build 1.60.1.71619 via ForeverDB (Dec 24)','Reliquary of Tyr is Rare now','The quest item Reliquary of Tyr changed from Epic to Rare quality.',BUILDART),
 A('paladin','2026-12-26','Talents Forever builds (counted Dec 26)','Ret 12/8/31 still the #1 Paladin build','Talents Forever’s builds page (43,761 plans with 41 or more points since the Oct 30 hotfixes, counted Dec 26): Protection 42%, Retribution 34%, Holy 24%. The #1 single build is still Retribution 12/8/31. Ret A stays your build; Prot B stays the alternative.',TFB['paladin']),
 A('druid','2026-12-26','Blizzard notes and Talents Forever (Dec 19–26)','No new Druid class tuning or Skyborne racial changes','No Druid class tuning and no Skyborne racial changes were posted or found in the game data between Dec 19 and Dec 26.',TFB['druid'].replace('/builds','/changes')),
 A('druid','2026-12-26','Talents Forever builds (counted Dec 26)','Feral still leads; 9/32/10 still #3','Talents Forever’s builds page (22,589 plans with 41 or more points since the Nov 25 hotfixes, counted Dec 26): Feral Combat 48%, Balance 27%, Restoration 25%. Your 9/32/10 is still the #3 single build; #1 is 11/24/16. Balance 38/0/13 is now #5. Feral Cat 9/32/10 stays the default; Balance 38/0/13 stays the alternative.',TFB['druid']),
 A('shared','2026-12-24','Live build 1.60.1.71619 via ForeverDB (Dec 24)','Biscuits, rations and drinks restore 25% more mana','The mana restored by biscuits, rations and drinks went up by 25% in live build 1.60.1.71619.',BUILDART),
 A('shared','2026-12-22','Wowhead Forever (Dec 22)','Arcanum of Rapidity now also grants 1% spell haste','Wowhead reports that the Arcanum of Rapidity head and leg enchant now also grants 1% spell haste, and its text reads “Haste +1%”. A level 60 enchant choice.',ARCANUM),
 A('shared','2026-12-23','ForeverAuras GitHub releases (Dec 23, PST)','ForeverAuras 1.4.78 fixes the options window and display freezes','ForeverAuras 1.4.78 (published Dec 23, 6:23 PM PST) fixes the options window not opening on the first click after login and displays freezing when the options window failed to open. It includes the 1.4.77 performance and aura display fixes.',FA),
 A('shared','2026-12-21','Blizzard (Dec 21)','More class changes expected in January','In its Dec 21 tuning post about one class, Blizzard says it will keep monitoring class performance and expects to make additional class changes in January.',MAGEPOST),
 A('shared','2026-12-26','Client calendar via ForeverDB (build 1.60.1.71619)','Events this week and next','Stranglethorn Fishing Extravaganza: Sun Dec 27, 2–4 PM realm time. Warsong Gulch Call to Arms: until Tue Dec 29, 8:00 AM. Darkspear Islands Call to Arms: Dec 29 – Jan 5. Feast of Winter Veil: until Sat Jan 2, 6:00 AM. Next Darkmoon Faire: Jan 4 – 11. Next Arathi Basin Call to Arms: Jan 5 – 12. All optional.',EV),
]
D['NEWS']=N+D['NEWS']

G=[
 A('warrior','2026-12-26','Market data (ForeverDB, US Normal Alliance, read Dec 26, 8:15 AM PST)','Herb prices back near usual','ForeverDB’s market page puts herbs at 89 and potions and elixirs at 92, where 100 is the usual price (Dec 19: 51 and 69). Black Lotus 7g 38s, 26% below its week (744 listed).',MKT),
 A('paladin','2026-12-26','Market data (ForeverDB, US Normal Alliance, read Dec 26, 8:15 AM PST)','Ore near usual prices; Arcanite Bar 24g 90s','ForeverDB’s market page puts ore and stone at 99, where 100 is the usual price (Dec 19: 97). Arcanite Bar 24g 90s on the farming page, unchanged on the week (251 listed).',FARM),
 A('shared','2026-12-22','Wowhead Forever (Dec 22)','Weekly gold quest: In Demand - Plague Records','This week’s gold quest, In Demand - Plague Records, asks you to defeat Balnazzar in Stratholme, Baron Rivendare in Undead Stratholme and Darkmaster Gandling in Scholomance. Level 60 dungeons.',GQ),
]
D['GOLD']=G+D['GOLD']

# ---------- add-ons ----------
D['ADDONS']['checked']='Dec 26, 2026 (GitHub releases re-read)'
for r in D['ADDONS']['shared']:
  if r[0].startswith('Open bug reports'):
    r[0]='Open bug reports (GitHub, read Dec 26)'
  if r[0]=='Where to get it':
    r[1]='GitHub releases list 1.4.78 as the latest (published Dec 23, 6:23 PM PST). The CurseForge page is the other official download; prefer these over mirror sites.'

# ---------- fact-check log ----------
L=[
 ['v19.3 — Dec 22 Mage Fire and Arcane base damage buffs from Blizzard’s Dec 21 post; Frost not listed; more class changes expected in January.','Confirmed',MAGEPOST,'mage'],
 ['v19.3 — Talents Forever’s Dec 21 exports applied. Oath of Light spellbook entry now matches the talent entry (600/350/600), so the earlier special case is no longer needed.','Updated','https://talentsforever.com/export/paladin.json','paladin'],
 ['v19.3 — Warrior Bastion (Dec 21 hotfix), Mortal Strike, Spearing Strike, Enrage and Iron Will tooltips updated from Talents Forever’s Dec 21 export; Iron Will is now a 3-rank talent in the data.','Updated','https://talentsforever.com/warrior/changes','warrior'],
 ['v19.3 — Mage Winter’s Chill, Ice Barrier, Mana Shield, Fire Ward and Frost Ward tooltips updated from Talents Forever’s Dec 21 export (Dec 11 and Dec 14 changes already noted). The Dec 22 damage buffs are not in that export.','Updated','https://talentsforever.com/mage/changes','mage'],
 ['v19.3 — Dec 24 live build 1.60.1.71619: drink/ration/biscuit mana +25%, plus class-specific changes listed on their own characters. A mount rule naming a class quest is left out because the files do not say which mount.','Confirmed',BUILDART,'shared'],
 ['v19.3 — Dec 21–22 Wowhead Forever reports: Shaper’s Terrace Lashers cast Poison Bolt; Dragonbreath Chili, Shadow Oil and Frost Oil no longer scale with spell power; Arcanum of Rapidity adds 1% spell haste; weekly gold quest In Demand - Plague Records.','Confirmed',SHAPER,'shared'],
 ['v19.3 — Event dates from ForeverDB’s client calendar (build 1.60.1.71619), realm time; expired Dec 20 fishing and Dec 15–22 Arathi Basin banners removed.','Confirmed',EV,'shared'],
 ['v19.3 — Builds counts read Dec 26 from Talents Forever builds pages.','Updated','https://talentsforever.com/popular','shared'],
 ['v19.3 — Dec 26 prices from ForeverDB, US Normal Alliance, read 8:15 AM PST.','Confirmed',FARM,'shared'],
 ['v19.3 — ForeverAuras 1.4.78 (Dec 23) from GitHub releases.','Confirmed',FA,'shared'],
]
_s=json.dumps({k:v for k,v in D.items() if k not in ('NEWS','GOLD','LOG')},ensure_ascii=False)
assert 'Dec 19' not in _s.replace('New since Dec 19',''), [_s[m.start()-80:m.end()+40] for m in re.finditer('Dec 19',_s)][:5]
assert '#4 single' not in _s

D['LOG']=L+D['LOG']

D['CHECKED_PREV']=D['CHECKED']
D['CHECKED']='2026-12-26'
D['DATA_V']=V
D['NEW_LABEL']='New since Dec 26'
D['NEW_LABELS']=dict(D.get('NEW_LABELS') or {}, **{'23':'New since Dec 26'})
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v19.3 data ready',changed)

# ---- v19.4: biweekly refresh (Jan 1, 2027) lives in data194.py ----
import runpy as _rp194;_rp194.run_path(ROOT+"/build/data194.py")
