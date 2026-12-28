# ======================= v19.2: weekly refresh (Sat Dec 19, 2026) =======================
# Reads the frozen v19.1 data (data1910.json), writes data.json. Idempotent.
import json, os, re, hashlib
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data1910.json'))
V=22

HF='https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-18-2026/2403040'
LETTER='https://us.forums.blizzard.com/en/wow/t/a-letter-from-the-wow-forever-team/2455660'
EV='https://foreverdb.net/events'
FARM='https://foreverdb.net/auction-house/us-normal-alliance/farming'
MKT='https://foreverdb.net/auction-house/us-normal-alliance/market'
FA='https://github.com/neroxrw/foreverauras/releases'
TFB={c:f'https://talentsforever.com/{c}/builds' for c in ['paladin','warrior','druid','mage']}
def A(scope,date,status,title,text,url): return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=V)

# ---------- tooltips: Talents Forever exports regenerated Dec 12 (Dec 15 tuning values) ----------
CLS={'pal':'paladin','war':'warrior','dru':'druid','mag':'mage'}
changed={}
for c,cls in CLS.items():
  p=ROOT+f'/build/exports192/{cls}.json';raw=open(p,'rb').read();X=json.loads(raw)
  byname={t['name']:t for tr in X['talents']['trees'] for t in tr['talents']}
  for tr in D['TREES'][c]['trees']:
    for t in tr['talents']:
      x=byname.get(t['n'])
      if not x:continue
      nd=x['desc'] if isinstance(x['desc'],list) else [x['desc']]
      if nd!=t['desc']:t['desc']=nd;changed.setdefault(c,[]).append(t['n'])
  D['TREES'][c]['generated']=X['generated']
  for k,v in X['spell_desc'].items():
    _,name,rank=k.split('|')
    a=D['ABIL'].get(name)
    if not a or a['cls']!=c or not v.get('d'):continue
    if name in ('Oath of Light','Polymorph Pig','Polymorph'):continue   # Oath spellbook entry conflicts with the talent entry and Blizzard; Polymorph variants are wording only
    m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
    dd=v['d'] if isinstance(v['d'],str) else '\n'.join(v['d'])
    if r==a['rk'] and dd!=a['d']:a['d']=dd;changed.setdefault(c,[]).append(name+' (spell)')
  au=D['AUDIT'].setdefault(cls,{})
  au.update(prev_generated=au.get('generated'),prev_sha256=au.get('sha256'),prev_retrieved=au.get('retrieved'),generated=X['generated'],sha256=hashlib.sha256(raw).hexdigest(),retrieved='2026-12-19',url=f'https://talentsforever.com/export/{cls}.json')
for tr in D['TREES']['pal']['trees']:
  for t in tr['talents']:
    if t['n']=='Oath of Light':D['ABIL']['Oath of Light']['d']=t['desc'][0]
# cost lines from the same export / Blizzard
D['ABIL']["Light's Vigil"]['l']=D['ABIL']["Light's Vigil"]['l'].replace('730 Mana','584 Mana')
D['ABIL']['Oath of Light']['l']=D['ABIL']['Oath of Light']['l'].replace('8% of base mana ','')
D['ABIL']['Spearing Strike']['l']='Melee Range · Instant 15 sec cooldown · Requires Battle Stance'   # Blizzard Dec 15: 15 sec cooldown (was 20)
assert sorted(changed)==['pal','war'],changed
assert set(changed['pal'])>={'Oath of Light','Holy Shock','Illumination','Infusion of Light'} and set(changed['war'])>={'Spearing Strike','Enrage'},changed

# ---------- tooltip notes: Dec 15 tuning is live ----------
ON=D['OFFICIAL_NOTES']
ON['Holy Shock']='Blizzard Dec 4: base healing +20%. Blizzard Dec 15: base healing +100% (live). Holy only; not in Ret A or Prot B.'
ON['Oath of Light']='Blizzard Dec 4: benefits about 50% higher. Blizzard Dec 15 (live): Holy Shock bonus 600 at max level (was 345), Flash of Light bonus 350 (was 175), and no Mana cost. Holy only; not in Ret A or Prot B.'
ON['Illumination']='Blizzard Dec 15 (live): refunds 70% of the base mana cost (was 50%). Holy only; not in Ret A or Prot B.'
ON['Infusion of Light']='Blizzard Dec 15 (live): no longer has charges; reduces the cast time of Holy Light by 1 sec for the full 15 sec. Holy only; not in Ret A or Prot B.'
ON["Light's Vigil"]='Blizzard Dec 15 (live): mana cost reduced by 20% (all ranks). Holy only; not in Ret A or Prot B.'
for n in ['Illumination','Infusion of Light',"Light's Vigil"]:D['NOTE_CH'][n]=['pal']
ON['Mortal Strike']='Blizzard Dec 15 (live): 150% weapon damage (was 100%). Arms talent; helps the Arms 2H plan.'
ON['Spearing Strike']='Blizzard Dec 15 (live): generates 15 Rage (was a 15 Rage cost), 15 sec cooldown (was 20 sec), and deals its increased damage against targets with a Physical damage absorb. Arms.'
ON['Enrage']='Blizzard Dec 15 (live): reworked. 30% chance of 2/4/6/8/10% increased Physical damage after any damaging attack, and 100% chance of 5/10/15/20/25% after being critically struck; lasts 12 sec. Dec 16: fixed the damage increase from being critically struck. Fury.'
ON['Iron Will']='Blizzard Dec 15 (live): 3-point talent granting 5/10/15% Fear and Stun duration reduction (was 5 points for 3/6/9/12/15%). Dec 18: fixed Iron Will not granting the reduction. Protection.'

# ---------- Talents Forever builds counts, Dec 19 ----------
R=[('counted Dec 12','counted Dec 19'),
   ('39,866','42,125'),('28,709','31,044'),('17,243','20,233'),('37,564','39,657'),
   ('Fury 39%, Protection 38%, Arms 23%','Fury 40%, Protection 37%, Arms 23%'),
   ('Feral Combat 47%, Balance 29%, Restoration 24%','Feral Combat 47%, Balance 28%, Restoration 25%'),
   ('then Arms 32/18/0. The site calls Arms','then Arms 32/18/1. The site calls Arms'),
   ('Dec 12 count','Dec 19 count'),('Dec 12 builds count','Dec 19 builds count'),('Dec 12 level-60 tree split','Dec 19 level-60 tree split'),
   ('builds page counted Dec 12','builds page counted Dec 19'),('builds count (Dec 12','builds count (Dec 19')]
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

# ---------- deadlines / banners: drop expired Dec 13–15 items, add this week's ----------
D['DEADLINES']=[x for x in D['DEADLINES'] if x['id'] not in ('stv-fishing-2026-12-13','dmf-2026-12-14','raid-items-2026-12-14','tune15-war','tune15-pal')]
for x in D['DEADLINES']:
  if x['id']=='ab-cta-2026-12':
    x['text']='Battleground bonus week, Tue Dec 15, 8:00 AM to Tue Dec 22, 8:00 AM realm time. Optional.'
D['DEADLINES']+=[
 dict(id='stv-fishing-2026-12-20',scope='shared',until='2026-12-21T00:00:00Z',title='Stranglethorn Fishing Extravaganza: Sun Dec 20, 2–4 PM realm time',
      text='Weekly fishing contest in Stranglethorn Vale, 2:00–4:00 PM realm time. Optional.',url=EV),
 dict(id='wsg-cta-2026-12',scope='shared',until='2026-12-29T16:00:00Z',title='Warsong Gulch Call to Arms: Dec 22 – 29',
      text='Battleground bonus week, Tue Dec 22, 8:00 AM to Tue Dec 29, 8:00 AM realm time. Optional.',url=EV),
 dict(id='dsi-cta-2026-12',scope='shared',until='2027-01-05T16:00:00Z',title='Darkspear Islands Call to Arms: Dec 29 – Jan 5',
      text='Battleground bonus week, Tue Dec 29, 8:00 AM to Tue Jan 5, 8:00 AM realm time. Optional.',url=EV),
 dict(id='dmf-2027-01',scope='shared',until='2027-01-11T12:00:00Z',title='Next Darkmoon Faire: Jan 4 – 11',
      text='The next Darkmoon Faire visit runs from Mon Jan 4, 4:00 AM to Mon Jan 11, 4:00 AM realm time. Optional.',url=EV),
]

# ---------- news ----------
N=[
 A('paladin','2026-12-15','Blizzard hotfixes (Dec 15)','Dec 15 Holy tuning is live','Blizzard’s Dec 15 hotfix notes confirm the Holy changes: Holy Shock base healing +100%; Oath of Light’s Holy Shock bonus 600 at max level (was 345) and Flash of Light bonus 350 (was 175), with no Mana cost; Infusion of Light has no charges and cuts Holy Light’s cast time by 1 sec for the full 15 sec; Illumination refunds 70% (was 50%); Light’s Vigil costs 20% less Mana. Talents Forever’s Dec 12 Paladin export carries the new tooltips, now shown in the app. All Holy, so Ret A and Prot B are unaffected. Ret A stays your build.',HF),
 A('paladin','2026-12-18','Blizzard hotfixes (Dec 18)','Free Apprentice Riding from Lord Grayson Shadowbreaker','Alliance Paladins who finished the level 40 class quest but are missing Apprentice Riding can now get the training for free from Lord Grayson Shadowbreaker in the Stormwind Cathedral.',HF),
 A('paladin','2026-12-19','Talents Forever builds (counted Dec 19)','Ret 12/8/31 still the #1 Paladin build','Talents Forever’s builds page (42,125 plans with 41 or more points since the Oct 30 hotfixes, counted Dec 19): Protection 42%, Retribution 35%, Holy 23%. The #1 single build is still Retribution 12/8/31. Ret A stays your build.',TFB['paladin']),
 A('warrior','2026-12-15','Blizzard hotfixes (Dec 15)','Dec 15 Warrior tuning is live: Arms buffs, Enrage rework, Iron Will','Arms: Mortal Strike deals 150% weapon damage (was 100%); Spearing Strike generates 15 Rage (was a 15 Rage cost), has a 15 sec cooldown (was 20 sec), and deals its increased damage against targets with a Physical damage absorb. Fury: Enrage reworked to a 30% chance of 2/4/6/8/10% increased Physical damage after any damaging attack and a 100% chance of 5/10/15/20/25% after being critically struck, lasting 12 sec. Protection: Iron Will is a 3-point talent granting 5/10/15% Fear and Stun duration reduction (was 5 points for 3/6/9/12/15%). The Arms changes help the recommended Arms 2H plan. No respec needed.',HF),
 A('warrior','2026-12-18','Blizzard hotfixes (Dec 16 and Dec 18)','Follow-up fixes: Enrage crit bonus and Iron Will','Dec 16: fixed the Fury Enrage talent not granting the correct damage increase when critically struck. Dec 18: fixed Iron Will failing to reduce fears and stuns.',HF),
 A('warrior','2026-12-19','Talents Forever builds (counted Dec 19)','Fury leads the Warrior tree split; Prot 7/5/39 still #1','Talents Forever’s builds page (31,044 plans with 41 or more points since the Nov 3 hotfixes, counted Dec 19): Fury 40%, Protection 37%, Arms 23%. The #1 single build is still Protection 7/5/39. Arms stays the recommended two-hander leveling spec; two-handed Fury stays your option.',TFB['warrior']),
 A('druid','2026-12-17','Blizzard hotfixes (Dec 17)','Leader of the Pack and Moonkin Aura no longer stack with the Camp Chair','Blizzard fixed Leader of the Pack and Moonkin Aura stacking with the Camp Chair camping buff (+2% crit), so they no longer stack with it.',HF),
 A('druid','2026-12-18','Blizzard hotfixes (Dec 14–18)','No Druid class tuning this week','Blizzard’s Dec 14–18 hotfix notes list no Druid class tuning. The Dec 15 tuning covered healers and Warriors only.',HF),
 A('druid','2026-12-19','Talents Forever builds (counted Dec 19)','Feral still leads; 9/32/10 still #3','Talents Forever’s builds page (20,233 plans with 41 or more points since the Nov 25 hotfixes, counted Dec 19): Feral Combat 47%, Balance 28%, Restoration 25%. Your 9/32/10 is still the #3 single build; #1 is 11/24/16. Feral Cat 9/32/10 stays the default.',TFB['druid']),
 A('mage','2026-12-14','Blizzard hotfixes (Dec 14)','Winter’s Chill from Frostbolt now scales with cast time','Winter’s Chill’s chance to apply with Frostbolt is based on that Frostbolt’s cast time compared with the maximum Frostbolt cast time. Blizzard: a 1-second Frostbolt has a 40% chance with Improved Frostbolt, and a 1.5-second Frostbolt has a 50% chance without it, so reaching 5 stacks takes about the same time whichever rank you cast.',HF),
 A('mage','2026-12-17','Blizzard hotfixes (Dec 17)','Arcane row 5 talent now benefits from Eureka! and Arcane Subtlety','Blizzard fixed the Arcane talent in row 5 of the Arcane tree: it now correctly benefits from the Gnome racial Eureka! and the Arcane Subtlety talent. Counterspell now correctly benefits from Arcane Subtlety.',HF),
 A('mage','2026-12-19','Talents Forever builds (counted Dec 19)','Frost still leads Mage builds','Talents Forever’s builds page (39,657 plans with 41 or more points since the Oct 28 hotfixes, counted Dec 19): Frost 48%, Arcane 27%, Fire 25%. The #1 single build is still Arcane 34/8/9. Frost 5/0/46 stays the default.',TFB['mage']),
 A('shared','2026-12-14','Blizzard hotfixes (Dec 14)','Raid loot rework is live (level 60)','Most gear rewards from raid encounters in Barrow Deeps, Hyjal Summit and Onyxia’s Lair were modestly improved. Only matters once you raid at 60.',HF),
 A('shared','2026-12-17','Blizzard hotfixes (Dec 17)','Winter hats are cosmetic now','Red Winter Hat and Green Winter Hat are now Cosmetic (was Cloth), so any class can wear them.',HF),
 A('shared','2026-12-18','Blizzard hotfixes (Dec 18)','Camping buffs pause under a similar buff instead of being lost','A camping buff now stays in place but gives 0 while a similar non-camping buff is active, and resumes when that buff expires or is cancelled. The camping buff comes back once the other buff is gone.',HF),
 A('shared','2026-12-18','Blizzard letter (Dec 18, 5:26 PM PST)','Holiday letter: the early pace of changes won’t be the norm','Blizzard says the magnitude and frequency of changes over the past month will not be the norm going forward, and that it looks forward to talking about plans for future content in the new year.',LETTER),
 A('shared','2026-12-19','Client calendar via ForeverDB (Dec 19)','Events this week and next','Stranglethorn Fishing Extravaganza: Sun Dec 20, 2–4 PM realm time. Arathi Basin Call to Arms: until Tue Dec 22, 8:00 AM. Warsong Gulch Call to Arms: Dec 22 – 29. Darkspear Islands Call to Arms: Dec 29 – Jan 5. Feast of Winter Veil: until Sat Jan 2, 6:00 AM. Next Darkmoon Faire: Jan 4 – 11. All optional.',EV),
]
D['NEWS']=N+D['NEWS']

G=[
 A('warrior','2026-12-17','Blizzard hotfixes (Dec 17)','Herbs: twice as many per node, bonus Black Lotus chance','The average number of herbs per node is up 100% (not scarce or zone- or quest-specific resources). High-level herbs, including Gromsblood, Dreamfoil, Icecap and Black Lotus, have a 1–3% chance to also give 1 bonus Black Lotus. Enemies that drop food or potions now drop mana potions twice as often.',HF),
 A('warrior','2026-12-19','Market data (ForeverDB, US Normal Alliance, read Dec 19, 8:32 AM PST)','Herb prices about half of usual','ForeverDB’s market page puts herbs at 51 and potions and elixirs at 69, where 100 is the usual price. Black Lotus 10g 92s, 35% below its week (276 listed); Death Lotus 96s, 53% below its week.',MKT),
 A('paladin','2026-12-19','Market data (ForeverDB, US Normal Alliance, read Dec 19, 8:32 AM PST)','Ore near usual prices; Arcanite Bar 24g 15s','ForeverDB’s market page puts ore and stone at 97, where 100 is the usual price. Arcanite Bar 24g 15s on the farming page, 4% below its week (257 listed); Thorium Bar 1g 8s.',FARM),
]
D['GOLD']=G+D['GOLD']

# ---------- add-ons ----------
D['ADDONS']['checked']='Dec 19, 2026 (GitHub releases re-read)'
for r in D['ADDONS']['shared']:
  if r[0].startswith('Open bug reports'):
    r[0]='Open bug reports (GitHub, read Dec 19)'
  if r[0]=='Where to get it':
    r[1]='GitHub releases list 1.4.73 as the latest (published Dec 18, 5:41 PM PST). The CurseForge page is the other official download; prefer these over mirror sites.'

# ---------- fact-check log ----------
L=[
 ['v19.2 — Dec 15 tuning confirmed live in Blizzard’s Dec 15 hotfix notes; “coming” banners removed.','Confirmed',HF,'shared'],
 ['v19.2 — Paladin Holy tooltips updated from Talents Forever’s Dec 12 export (Holy Shock, Oath of Light, Illumination, Infusion of Light, Light’s Vigil cost).','Updated','https://talentsforever.com/paladin/changes','paladin'],
 ['v19.2 — Oath of Light spellbook entry in the Dec 12 export (380/221/380) still conflicts with the talent entry (600/350/600) and Blizzard’s Dec 15 values; the talent entry is used.','Corrected','https://talentsforever.com/export/paladin.json','paladin'],
 ['v19.2 — Warrior Spearing Strike and Enrage tooltips updated from Talents Forever’s Dec 12 export; Spearing Strike cooldown set to 15 sec per Blizzard Dec 15. Mortal Strike and Iron Will tooltips are unchanged in that export, so their notes carry the new values.','Updated','https://talentsforever.com/warrior/changes','warrior'],
 ['v19.2 — Dec 17: Leader of the Pack and Moonkin Aura no longer stack with the Camp Chair buff (Blizzard: “Fixed an issue where … were stacking”).','Confirmed',HF,'druid'],
 ['v19.2 — Dec 14 Winter’s Chill change and Dec 17 Arcane talent / Counterspell fixes from Blizzard’s hotfix notes.','Confirmed',HF,'mage'],
 ['v19.2 — Dec 18 free Apprentice Riding from Lord Grayson Shadowbreaker from Blizzard’s hotfix notes.','Confirmed',HF,'paladin'],
 ['v19.2 — Event dates from ForeverDB’s client calendar, realm time; expired Dec 13–15 banners removed.','Confirmed',EV,'shared'],
 ['v19.2 — Builds counts read Dec 19 from Talents Forever builds pages.','Updated','https://talentsforever.com/popular','shared'],
 ['v19.2 — Dec 17 herb changes and Dec 19 prices from Blizzard’s hotfix notes and ForeverDB.','Confirmed',FARM,'shared'],
 ['v19.2 — Holiday letter (Dec 18) from Blizzard’s forums.','Confirmed',LETTER,'shared'],
]
D['LOG']=L+D['LOG']

D['CHECKED_PREV']=D['CHECKED']
D['CHECKED']='2026-12-19'
D['DATA_V']=V
D['NEW_LABEL']='New since Dec 19'
D['NEW_LABELS']=dict(D.get('NEW_LABELS') or {}, **{'22':'New since Dec 19'})
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v19.2 data ready',changed)

# ---- v19.3: weekly refresh (Dec 26) lives in data193.py ----
import runpy as _rp193;_rp193.run_path(ROOT+"/build/data193.py")
