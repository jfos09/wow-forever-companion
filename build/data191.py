# ======================= v19.1: weekly refresh (Sat Dec 12, 2026) =======================
# Reads the frozen v19.0.1 data (data1901.json), writes data.json. Idempotent.
import json, os, re, hashlib
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data1901.json'))
V=21

HF='https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-11-2026/2403040'
T15='https://us.forums.blizzard.com/en/wow/t/wow-forever-class-tuning-incoming-december-15/2447984'
LOOT='https://us.forums.blizzard.com/en/wow/t/wow-forever-raid-items-update-incoming/2447823'
EV='https://foreverdb.net/events'
FARM='https://foreverdb.net/auction-house/us-normal-alliance/farming'
MKT='https://foreverdb.net/auction-house/us-normal-alliance/market'
FA='https://github.com/neroxrw/foreverauras/releases'
TFB={c:f'https://talentsforever.com/{c}/builds' for c in ['paladin','warrior','druid','mage']}
def A(scope,date,status,title,text,url): return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=V)

# ---------- tooltips: Talents Forever exports regenerated Dec 8 ----------
CLS={'pal':'paladin','war':'warrior','dru':'druid','mag':'mage'}
changed={}
for c,cls in CLS.items():
  p=ROOT+f'/build/exports191/{cls}.json';raw=open(p,'rb').read();X=json.loads(raw)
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
    if name=='Oath of Light':continue   # spell entry 380/110/218 conflicts with the talent entry and Blizzard (see notes)
    if name in ('Polymorph Pig','Polymorph'):continue   # Polymorph Turtle/Pig variants, wording only, unrelated to this week
    m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
    dd=v['d'] if isinstance(v['d'],str) else '\n'.join(v['d'])
    if r==a['rk'] and dd!=a['d']:a['d']=dd;changed.setdefault(c,[]).append(name+' (spell)')
  au=D['AUDIT'].setdefault(cls,{})
  au.update(prev_generated=au.get('generated'),prev_sha256=au.get('sha256'),prev_retrieved=au.get('retrieved'),generated=X['generated'],sha256=hashlib.sha256(raw).hexdigest(),retrieved='2026-12-12',url=f'https://talentsforever.com/export/{cls}.json')
# Oath of Light spellbook entry: use the talent entry (600/175/345), which matches Blizzard's Dec 15 post ("Holy Shock bonus ... 600 (was 345)", "Flash of Light ... 350 (was 175)")
for tr in D['TREES']['pal']['trees']:
  for t in tr['talents']:
    if t['n']=='Oath of Light':D['ABIL']['Oath of Light']['d']=t['desc'][0]
assert sorted(changed)==['dru','pal'],changed
assert set(changed['pal'])>={'Oath of Light','Holy Shield','Seal of Fury (spell)'} and 'Thick Hide' in changed['dru'],changed

# ---------- tooltip notes: Dec 4/7 tuning is live ----------
LIVE=' Live since Blizzard’s Dec 7 hotfix notes.'
for n in ['Improved Righteous Fury','Holy Shield','Holy Shock','Oath of Light','Lacerate','Natural Reaction','Thick Hide','Primal Bite','Righteous Fury','Seal of Fury']:
  s=D['OFFICIAL_NOTES'][n]
  s=re.sub(r' Blizzard said the Dec 4 tuning goes live .*?client build 1\.60\.1\.71309 of Dec 5\)\.',LIVE,s)
  D['OFFICIAL_NOTES'][n]=s
D['OFFICIAL_NOTES']['Oath of Light']+=' Coming Tue Dec 15 (Blizzard): Holy Shock bonus 600 at max level (was 345), Flash of Light bonus 350 (was 175), and no Mana cost. Holy only; not in Ret A or Prot B.'
D['OFFICIAL_NOTES']['Holy Shock']+=' Coming Tue Dec 15 (Blizzard): base healing +100%. Holy only; not in Ret A or Prot B.'
D['OFFICIAL_NOTES']['Mortal Strike']='Coming Tue Dec 15 (Blizzard): 150% weapon damage (was 100%). Arms talent; affects the Arms 2H plan.'
D['OFFICIAL_NOTES']['Spearing Strike']='Coming Tue Dec 15 (Blizzard): generates 15 Rage (was a 15 Rage cost), and deals its increased damage against targets with a Physical damage absorb. Arms.'
D['OFFICIAL_NOTES']['Enrage']='Coming Tue Dec 15 (Blizzard): reworked. 30% chance of 2/4/6/8/10% increased Physical damage after any damaging attack, and 100% chance of 5/10/15/20/25% after being critically struck; lasts 12 sec. Fury.'
D['OFFICIAL_NOTES']['Iron Will']='Coming Tue Dec 15 (Blizzard): becomes a 3-point talent granting 5/10/15% Fear and Stun duration reduction (was 5 points for 3/6/9/12/15%). Protection.'
for n in ['Mortal Strike','Spearing Strike','Enrage','Iron Will']:D['NOTE_CH'][n]=['war']
for n in ['Ice Barrier','Mana Shield','Fire Ward','Frost Ward']:
  D['OFFICIAL_NOTES'][n]='Blizzard Dec 11: lower ranks absorb more, to help leveling; the top rank is unchanged. '+{'Ice Barrier':'Ice Barrier ranks 1–2 +20%, rank 3 +10%.','Mana Shield':'Mana Shield ranks 1–4 +20%, rank 5 +8%.','Fire Ward':'Fire Ward ranks 1–3 +30%, rank 4 +15%.','Frost Ward':'Frost Ward ranks 1–3 +30%, rank 4 +15%.'}[n]
  D['NOTE_CH'][n]=['mag']

# ---------- Talents Forever builds counts, Dec 12 ----------
def rep(s):
  s=s.replace('counted Dec 6, from 37,673 plans','counted Dec 12, from 39,866 plans')
  s=s.replace('counted Dec 6, from 26,505 Warrior plans with 41 or more points since the Nov 3 hotfixes: Protection 39%, Fury 38%, Arms 23%','counted Dec 12, from 28,709 Warrior plans with 41 or more points since the Nov 3 hotfixes: Fury 39%, Protection 38%, Arms 23%')
  s=s.replace('counted Dec 6, from 13,183 plans since the Nov 25 hotfixes','counted Dec 12, from 17,243 plans since the Nov 25 hotfixes')
  s=s.replace('counted Dec 6, from 13,183 Druid plans with 41 or more points since the Nov 25 hotfixes (this window is post-launch): Feral Combat 45%, Balance 31%, Restoration 24%','counted Dec 12, from 17,243 Druid plans with 41 or more points since the Nov 25 hotfixes (this window is post-launch): Feral Combat 47%, Balance 29%, Restoration 24%')
  s=s.replace('Dec 6 count','Dec 12 count').replace('Dec 6 builds count','Dec 12 builds count')
  s=s.replace('counted Dec 6, from 35,344 Mage plans with 41 or more points since the Oct 28 hotfixes: Frost 48%, Arcane 28%, Fire 24%','counted Dec 12, from 37,564 Mage plans with 41 or more points since the Oct 28 hotfixes: Frost 48%, Arcane 27%, Fire 25%')
  s=s.replace('Dec 6 builds count at 48% of 35,344 plans','Dec 12 builds count at 48% of 37,564 plans')
  s=s.replace('builds page counted Dec 6 (window since Nov 25) Feral leads 45%','builds page counted Dec 12 (window since Nov 25) Feral leads 47%')
  s=s.replace('post-launch builds count (Dec 6, since Nov 25)','post-launch builds count (Dec 12, since Nov 25)')
  s=s.replace('builds (counted Dec 6','builds (counted Dec 12')
  s=s.replace('Protection leads the Dec 6 level-60 tree split (42%)','Protection leads the Dec 12 level-60 tree split (42%)')
  s=s.replace('a post-launch window) Feral leads 45%','a post-launch window) Feral leads 47%')
  s=s.replace('Dec 12 builds count at 48% of 35,344 plans','Dec 12 builds count at 48% of 37,564 plans')
  return s
def walk(o):
  if isinstance(o,dict):return {k:walk(v) for k,v in o.items()}
  if isinstance(o,list):return [walk(v) for v in o]
  if isinstance(o,str):return rep(o)
  return o
for k in list(D.keys()):
  if k in ('NEWS','GOLD','LOG'):continue
  D[k]=walk(D[k])

# ---------- deadlines / coming-up banners ----------
D['DEADLINES']=[x for x in D['DEADLINES'] if x['id'] not in ('tune-pal-2026-12-07','tune-dru-2026-12-07')]
D['DEADLINES']+=[
 dict(id='stv-fishing-2026-12-13',scope='shared',until='2026-12-14T00:00:00Z',title='Stranglethorn Fishing Extravaganza: Sun Dec 13, 2–4 PM realm time',
      text='Weekly fishing contest in Stranglethorn Vale, 2:00–4:00 PM realm time. Optional.',url=EV),
 dict(id='dmf-2026-12-14',scope='shared',until='2026-12-14T12:00:00Z',title='Darkmoon Faire: last day Sun Dec 13',
      text='The current Darkmoon Faire visit runs until Mon Dec 14, 4:00 AM realm time. Optional.',url=EV),
 dict(id='raid-items-2026-12-14',scope='shared',kind='starts',until='2026-12-15T08:00:00Z',when='Expected Mon Dec 14',title='Raid loot rework expected Mon Dec 14 (level 60 raids)',
      text='Blizzard expects to finish on Monday, December 14. A majority of raid drops change: more utility on items from the first half of each raid, and modest item-level increases in the latter half. Only matters once you raid at 60.',url=LOOT),
 dict(id='tune15-war',scope='warrior',kind='starts',until='2026-12-16T08:00:00Z',when='With weekly maintenance, Tue Dec 15',title='Warrior tuning coming Tue Dec 15: Arms Mortal Strike and Spearing Strike, Fury Enrage, Prot Iron Will',
      text='Blizzard (Dec 11): Mortal Strike deals 150% weapon damage (was 100%); Spearing Strike generates 15 Rage (was a 15 Rage cost) and deals its increased damage against targets with a Physical damage absorb; Enrage reworked; Iron Will becomes a 3-point talent (5/10/15%). The Arms changes help the Arms 2H plan. Blizzard will confirm in the hotfix notes once it is live.',url=T15),
 dict(id='tune15-pal',scope='paladin',kind='starts',until='2026-12-16T08:00:00Z',when='With weekly maintenance, Tue Dec 15',title='Paladin tuning coming Tue Dec 15: Holy only (Ret A and Prot B unchanged)',
      text='Blizzard (Dec 11): Holy Shock base healing +100%; Oath of Light stronger and free; Infusion of Light has no charges; Illumination refunds 70% (was 50%); Light’s Vigil costs 20% less Mana. All Holy. Ret A and Prot B are not affected. Blizzard will confirm in the hotfix notes once it is live.',url=T15),
 dict(id='winterveil-2026',scope='shared',until='2027-01-02T14:00:00Z',title='Feast of Winter Veil: Dec 15 – Jan 2',
      text='Starts Tue Dec 15, 6:00 AM realm time, and ends Sat Jan 2, 6:00 AM realm time. Optional holiday.',url=EV),
 dict(id='ab-cta-2026-12',scope='shared',until='2026-12-22T16:00:00Z',title='Arathi Basin Call to Arms: Dec 15 – 22',
      text='Battleground bonus week, Tue Dec 15, 8:00 AM to Tue Dec 22, 8:00 AM realm time. The Darkspear Islands Call to Arms ends when this starts. Optional.',url=EV),
]

# ---------- news ----------
N=[
 A('paladin','2026-12-07','Blizzard hotfixes (Dec 7)','Dec 7 Paladin tuning is live','Blizzard’s Dec 7 hotfix notes list the Paladin tuning announced Dec 4: Righteous Fury raises all threat by 80% (was 33%); Seal of Fury, Judgement of Fury and Holy Shield deal about 18% less damage; Seal of Fury turns 100% of its damage into an absorb (was 50%); Improved Righteous Fury reduces damage taken by 4/8/12% (was 3/6/9%); Holy Shock heals 20% more and Oath of Light is about 50% stronger. Talents Forever’s Dec 8 Paladin export shows the new Holy Shield (62 damage, was 75) and Seal of Fury values, and the app now shows them. Ret A stays #1; no respec.',HF),
 A('paladin','2026-12-08','Blizzard hotfixes (Dec 8)','Class mount: missing Apprentice riding is fixed by mounting','If your Paladin finished the level 40 mount quests but never learned Apprentice riding, mounting your class mount now grants it.',HF),
 A('paladin','2026-12-08','Blizzard hotfixes (Dec 8)','Lost Paladin quest items can be replaced','During “A Lesson in Divinity” in Bandarion Keep, Danitha Morr now more reliably offers a replacement Symbol of Life. The Moonsilver Blade for “Old Fire-Eye” can no longer be sold to vendors, and Ott in Tarren Mill sells a replacement if you lost it.',HF),
 A('paladin','2026-12-09','Blizzard hotfixes (Dec 9)','“The Bloody Missive” can be bought again','If you failed to loot or lost “The Bloody Missive” after “Elrick, Paladin of the Silver Hand”, you can buy it from Bartender Lillian at the Theramore Inn.',HF),
 A('paladin','2026-12-11','Blizzard (announced Dec 11, 9:55 PM PST; coming Tue Dec 15)','Dec 15 tuning: Holy only, Ret A and Prot B unchanged','Blizzard’s Dec 15 class tuning for Paladins is Holy only: Holy Shock base healing +100%; Oath of Light’s Holy Shock bonus 600 at max level (was 345) and Flash of Light bonus 350 (was 175), with no Mana cost; Infusion of Light has no charges and cuts Holy Light’s cast time by 1 sec for the full 15 sec; Illumination refunds 70% (was 50%); Light’s Vigil costs 20% less Mana. Ret A stays your build.',T15),
 A('paladin','2026-12-12','Talents Forever builds (counted Dec 12)','Ret 12/8/31 still the #1 Paladin build','Talents Forever’s builds page (39,866 plans with 41 or more points since the Oct 30 hotfixes, counted Dec 12): Protection 42%, Retribution 35%, Holy 23%. The #1 single build is still Retribution 12/8/31, tagged Leveling. Ret A stays your build.',TFB['paladin']),
 A('warrior','2026-12-11','Blizzard (announced Dec 11, 9:56 PM PST; coming Tue Dec 15)','Dec 15 Warrior tuning: Arms buffs, Enrage rework, Iron Will','Arms: Mortal Strike deals 150% weapon damage (was 100%); Spearing Strike generates 15 Rage (was a 15 Rage cost) and deals its increased damage against targets with a Physical damage absorb. Fury: Enrage is reworked to a 30% chance of 2/4/6/8/10% increased Physical damage after any damaging attack and a 100% chance of 5/10/15/20/25% after being critically struck, lasting 12 sec. Protection: Iron Will becomes a 3-point talent granting 5/10/15% Fear and Stun duration reduction (was 5 points for 3/6/9/12/15%). The Arms changes help the recommended Arms 2H plan. No respec needed.',T15),
 A('warrior','2026-12-12','Blizzard hotfixes (Dec 7–11)','No live Warrior changes this week','Blizzard’s hotfix notes for Dec 7–11 list no Warrior changes. The Warrior changes come with the Dec 15 tuning.',HF),
 A('warrior','2026-12-12','Talents Forever builds (counted Dec 12)','Fury now leads the Warrior tree split, narrowly','Talents Forever’s builds page (28,709 plans with 41 or more points since the Nov 3 hotfixes, counted Dec 12): Fury 39%, Protection 38%, Arms 23% (Dec 6: Protection 39%, Fury 38%). The #1 single build is still Protection 7/5/39; Arms 31/20/0 is #5. Arms stays the recommended two-hander leveling spec; two-handed Fury stays your option.',TFB['warrior']),
 A('druid','2026-12-07','Blizzard hotfixes (Dec 7)','Dec 7 Bear tuning is live','Blizzard’s Dec 7 hotfix notes list the Bear tuning announced Dec 4: Natural Reaction dodge 2/4/6/8/10% (was 1/2/3/4/5%); Thick Hide armor per level 1/2/3 (was 0.66/1.33/2); Lacerate 20% weapon damage per stack (was 10%); lower threat multipliers for Maul, Lacerate and Primal Bite. All Bear Form. Talents Forever’s Dec 8 Druid export updates the Thick Hide tooltip, now shown in the app. Feral Cat stays the default.',HF),
 A('druid','2026-12-11','Blizzard (announced Dec 11; coming Tue Dec 15)','No Druid changes in the Dec 15 tuning','Blizzard’s Dec 15 class tuning covers healers and Warriors and names no Druid changes.',T15),
 A('druid','2026-12-11','ForeverAuras GitHub releases (Dec 11, PST)','ForeverAuras 1.4.53 and 1.4.55 fix Druid form displays','1.4.53 fixes displays not loading on a Druid with no specialization when Feral Bear or Feral Cat was set to “never load”. 1.4.55 fixes the Druid display dropping to caster bars after a power shift: Bear and Cat are now recognized from the rage or energy bar. 1.4.55 is the latest release.',FA),
 A('druid','2026-12-12','Talents Forever builds (counted Dec 12)','Feral still leads; 9/32/10 still #3','Talents Forever’s builds page (17,243 plans with 41 or more points since the Nov 25 hotfixes, counted Dec 12): Feral Combat 47%, Balance 29%, Restoration 24%. Your 9/32/10 is still the #3 single build; #1 is 11/24/16. Feral Cat 9/32/10 stays the default.',TFB['druid']),
 A('mage','2026-12-11','Blizzard hotfixes (Dec 11)','Lower ranks of Ice Barrier, Mana Shield and the Wards absorb more','Blizzard raised lower-rank absorbs to help leveling, without raising power at 60: Ice Barrier ranks 1–2 +20%, rank 3 +10% (rank 4 unchanged); Mana Shield ranks 1–4 +20%, rank 5 +8% (rank 6 unchanged); Fire Ward and Frost Ward ranks 1–3 +30%, rank 4 +15% (rank 5 unchanged). Frost 5/0/46 takes Ice Barrier.',HF),
 A('mage','2026-12-11','Blizzard (announced Dec 11; coming Tue Dec 15)','No Mage changes in the Dec 15 tuning','Blizzard’s Dec 15 class tuning covers healers and Warriors and names no Mage changes.',T15),
 A('mage','2026-12-12','Talents Forever builds (counted Dec 12)','Frost still leads Mage builds','Talents Forever’s builds page (37,564 plans with 41 or more points since the Oct 28 hotfixes, counted Dec 12): Frost 48%, Arcane 27%, Fire 25%. The #1 single build is still Arcane 34/8/9. Frost 5/0/46 stays the default.',TFB['mage']),
 A('shared','2026-12-11','Blizzard (Dec 11, 5:35 PM PST)','Raid loot rework expected Mon Dec 14 (level 60)','Blizzard expects the raid item update to be complete Monday, December 14. A majority of raid drops change: more utility on items from the first half of each raid, and modest item-level increases in the latter half. Only matters once you raid at 60.',LOOT),
 A('shared','2026-12-09','Blizzard hotfixes (Dec 9)','World buffs now reach all six capitals','Warchief’s Blessing, Might of Stormwind and Rallying Cry of the Dragonslayer now affect players in all six capital cities. Warchief’s Blessing and Might of Stormwind no longer affect the low-level zones (Durotar, The Barrens, Elwynn Forest, Westfall, Redridge Mountains); a new character can still travel to a nearby capital for them. Darkmoon Faire Decks are now operational.',HF),
 A('shared','2026-12-12','Client calendar via ForeverDB (Dec 12)','Events this week and next','Stranglethorn Fishing Extravaganza: Sun Dec 13, 2–4 PM realm time. Darkmoon Faire: until Mon Dec 14, 4:00 AM realm time. Feast of Winter Veil: Dec 15 – Jan 2. Arathi Basin Call to Arms: Dec 15 – 22. All optional.',EV),
]
D['NEWS']=N+D['NEWS']

G=[
 A('warrior','2026-12-11','Blizzard hotfixes (Dec 11)','Alchemy: cheaper flasks and potions, 1-hour stat elixirs','Stat-increase elixirs that lasted 30 minutes now last 1 hour. Flasks now take 20 herbs instead of 30 (for example Flask of the Titans: 20 Gromsblood, was 30), and many elixirs and potions need fewer herbs. This helps your Alchemy side.',HF),
 A('warrior','2026-12-12','Market data (ForeverDB, US Normal Alliance, read Dec 12, 8:29 AM PST)','Herbs priced below usual; Arcanite Bar down 21% on the week','ForeverDB’s market page puts herbs at 85, where 100 is their usual price across US houses, and potions and elixirs at 91. Level-60 herbs on the farming page: Black Lotus 11g 96s (15% below its week), Death Lotus 2g 78s (66% below). Arcanite Bar 24g 78s, 21% below its week.',MKT),
 A('paladin','2026-12-12','Blizzard hotfixes (Dec 7–11) + market data (ForeverDB, Dec 12)','Blacksmithing: no recipe changes; Arcanite Bar down','Blizzard’s Dec 7–11 hotfix notes change no Blacksmithing or Mining recipe. Arcanite Bar 24g 78s on ForeverDB’s farming page, 21% below its week (372 listed).',FARM),
 A('shared','2026-12-08','Blizzard hotfixes (Dec 8)','Craftsman’s Writs are one-time now, with bigger rewards','Craftsman’s Writs are now one-time quests (were daily) and pay more: Journeyman 175 reputation (was 75) and up to 1 gold; Expert 225 (was 125) and up to 2 gold 50 silver, level 20+; Artisan 300 (was 200) and up to 6 gold, level 35+. Two new one-time quests follow: “You’re Hired!” and “Special Deliveries”.',HF),
]
D['GOLD']=G+D['GOLD']

# ---------- add-ons ----------
D['ADDONS']['checked']='Dec 12, 2026 (GitHub releases and issues re-read)'
for r in D['ADDONS']['shared']:
  if r[0]=='Where to get it':
    r[1]='GitHub releases list 1.4.55 as the latest (published Dec 11, 11:47 PM PST). The CurseForge page is the other official download; prefer these over mirror sites.'
  if r[0]=='Open bug reports (GitHub, read Dec 5)':
    r[0]='Open bug reports (GitHub, read Dec 12)'
    r[1]='Open: Masque skin missing in Modern Aura Groups (#205); auras stop showing on dungeon bosses (#214); GCD bar not tracked properly (#234).'

# ---------- fact-check log ----------
L=[
 ['v19.1 — Dec 7 class tuning confirmed live in Blizzard’s Dec 7 hotfix notes; “expected Mon Dec 7” notes and banners removed.','Confirmed','https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-11-2026/2403040','shared'],
 ['v19.1 — Paladin tooltips updated from Talents Forever’s Dec 8 export: Oath of Light 600/175/345, Holy Shield 62, Seal of Fury rank 1 lower.','Updated',TFB['paladin'].replace('/builds','/changes'),'paladin'],
 ['v19.1 — Oath of Light spellbook entry in the Dec 8 export reads 380/110/218, which conflicts with the talent entry (600/175/345) and Blizzard’s Dec 15 post (current max 345 Holy Shock, 175 Flash of Light). The talent entry is used.','Corrected','https://talentsforever.com/export/paladin.json','paladin'],
 ['v19.1 — Druid Thick Hide tooltip updated from Talents Forever’s Dec 8 export.','Updated','https://talentsforever.com/druid/changes','druid'],
 ['v19.1 — Dec 15 Warrior tuning read from Blizzard’s Dec 11 post; added as coming, not live.','Confirmed',T15,'warrior'],
 ['v19.1 — Dec 15 Paladin tuning (Holy only) read from Blizzard’s Dec 11 post; added as coming, not live.','Confirmed',T15,'paladin'],
 ['v19.1 — Dec 15 tuning post checked: no changes for this class.','Confirmed',T15,'druid'],
 ['v19.1 — Dec 15 tuning post checked: no changes for this class.','Confirmed',T15,'mage'],
 ['v19.1 — Raid loot rework (Mon Dec 14) from Blizzard’s Dec 11 post.','Confirmed',LOOT,'shared'],
 ['v19.1 — Event dates from ForeverDB’s client calendar, realm time. The Darkmoon Faire location is not given there, so none is shown.','Confirmed',EV,'shared'],
 ['v19.1 — Builds counts read Dec 12 from Talents Forever builds pages.','Updated','https://talentsforever.com/popular','shared'],
 ['v19.1 — ForeverAuras 1.4.53 and 1.4.55 Druid fixes from GitHub releases; latest 1.4.55.','Confirmed',FA,'druid'],
 ['v19.1 — Alchemy, Craftsman’s Writs and world buff changes from Blizzard’s Dec 8, 9 and 11 hotfix notes; prices from ForeverDB Dec 12.','Confirmed',HF,'shared'],
]
D['LOG']=L+D['LOG']

D['CHECKED_PREV']=D['CHECKED']
D['CHECKED']='2026-12-12'
D['DATA_V']=V
D['NEW_LABEL']='New since Dec 12'
D['NEW_LABELS']=dict(D.get('NEW_LABELS') or {}, **{'21':'New since Dec 12'})
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v19.1 data ready',changed)

# ---- v19.2: weekly refresh (Dec 19) lives in data192.py ----
import runpy as _rp192;_rp192.run_path(ROOT+"/build/data192.py")
