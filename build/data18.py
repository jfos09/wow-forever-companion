# ======================= v18: Dec 4-5 news (Blizzard class tuning Dec 4/7, build 71309, Dec 5 prices) =======================
# Run after data17.py. Every item is scoped to one character (or shared with no class names).
import json,re,hashlib,os
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA=json.load(open(ROOT+'/build/data.json'))
def A(scope,date,status,title,text,url,v=18):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
# ---------- sources ----------
TUNE='https://us.forums.blizzard.com/en/wow/t/class-tuning-incoming-%E2%80%93-december-4-7/2438971'
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-4-2026'
RAIDS='https://news.blizzard.com/en-us/article/24320506/world-of-warcraft-forever-raids-go-live-december-9'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'
POUCHQ='https://us.forums.blizzard.com/en/wow/t/pouch-of-violet-dust/2439439'
B71309='https://foreverdb.net/changelog/1.60.1.71309'
TFPC='https://talentsforever.com/paladin/changes'
TFWC='https://talentsforever.com/warrior/changes'
TFDC='https://talentsforever.com/druid/changes'
TFMC='https://talentsforever.com/mage/changes'
MOBA='https://mobalytics.gg/wow-forever/classes/mage-leveling-guide'
TFML='https://talentsforever.com/mage/leveling'
MKT='https://foreverdb.net/auction-house/us-normal-alliance/most-traded'
FARM='https://foreverdb.net/auction-house/us-normal-alliance/farming'
EGT='https://endgametools.com/en/wow-forever/news/wow-forever-class-tuning-december-7'
VFORUM='https://us.forums.blizzard.com/en/wow/t/judgement-crits-dont-trigger-vengeance/2417686'
WHSUN='https://www.wowhead.com/forever/news/players-reporting-that-sunder-armor-effects-dont-work-in-wow-forever-dungeons-383969'
DUALF='https://us.forums.blizzard.com/en/wow/t/balance-druids-with-dual-spec-did-not-get-talent-reset/2429849'
WHOLD='https://wow-forever.gg/news/2026-12-05-build-1-60-1-71309-report/'

# ---------- Talents Forever exports regenerated Dec 4 (fetched Dec 5): update tooltips ----------
CLS={'pal':'paladin','war':'warrior','dru':'druid','mag':'mage'}
changed={}
for c,cls in CLS.items():
  p=ROOT+f'/build/exports18/{cls}.json';raw=open(p,'rb').read();X=json.loads(raw)
  byname={t['name']:t for tr in X['talents']['trees'] for t in tr['talents']}
  for tr in DATA['TREES'][c]['trees']:
    for t in tr['talents']:
      x=byname.get(t['n'])
      if not x:continue
      nd=x['desc'] if isinstance(x['desc'],list) else [x['desc']]
      if nd!=t['desc']:t['desc']=nd;changed.setdefault(c,[]).append(t['n'])
  DATA['TREES'][c]['generated']=X['generated']
  OLDX=json.load(open(ROOT+f'/build/exports/{cls}.json'))['spell_desc']
  for k,v in X['spell_desc'].items():
    if OLDX.get(k,{}).get('d')==v.get('d'):continue
    _,name,rank=k.split('|')
    a=DATA['ABIL'].get(name)
    if not a or a['cls']!=c or not v.get('d'):continue
    m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
    d=v['d'] if isinstance(v['d'],str) else '\n'.join(v['d'])
    if r==a['rk'] and d!=a['d']:a['d']=d;changed.setdefault(c,[]).append(name+' (spell)')
  au=DATA['AUDIT'].setdefault(cls,{})
  au.update(prev_generated=au.get('generated'),prev_sha256=au.get('sha256'),prev_retrieved=au.get('retrieved'),generated=X['generated'],sha256=hashlib.sha256(raw).hexdigest(),retrieved='2026-12-05',url=f'https://talentsforever.com/export/{cls}.json')
assert sorted(changed)==['dru','pal'],changed
assert set(changed['pal'])>={'Improved Righteous Fury','Holy Shock'} and 'Lacerate' in changed['dru'] and 'Natural Reaction' in changed['dru'],changed

# ---------- tooltip notes (shown only on the owning character via NOTE_CH) ----------
PEND=' Blizzard said the Dec 4 tuning goes live "today and on Monday, December 7"; its Dec 4 hotfix notes confirmed only another class, so expect this on Mon Dec 7. The tooltip already shows the new value (Talents Forever export of Dec 4; client build 1.60.1.71309 of Dec 5 carries it too). Until Blizzard lists it in the hotfix notes, the server may still use the old value.'
ON=DATA['OFFICIAL_NOTES']
ON['Improved Righteous Fury']='Blizzard Dec 4: damage taken with Righteous Fury on is reduced by 4/8/12% (was 3/6/9%). Prot B takes 3/3.'+PEND
ON['Holy Shield']='Blizzard Dec 4: Holy Shield damage about 18% lower (with Seal of Fury and Judgement of Fury). Prot B takes it at 30.'+PEND
ON['Holy Shock']='Blizzard Dec 4: base healing +20%. Not in Ret A or Prot B.'+PEND
ON['Oath of Light']='Blizzard Dec 4: benefits about 50% higher. Not in Ret A or Prot B.'+PEND
ON['Lacerate']='Blizzard Dec 4: 20% weapon damage per stack (was 10%); threat multipliers lower (weapon part 1.5, was 3.33; bleed 2.3, was 3.33). Bear Form only, so Cat leveling is unaffected. Feral Cat A takes 1 point.'+PEND
ON['Natural Reaction']='Blizzard Dec 4: dodge 2/4/6/8/10% (was 1/2/3/4/5%). Not in Feral Cat A or Balance B.'+PEND
ON['Thick Hide']='Blizzard Dec 4: armor per level 1/2/3 (was 0.66/1.33/2). Not in Feral Cat A or Balance B.'+PEND
ON['Primal Bite']='Blizzard Dec 4: threat multiplier 2.1 (was 3). Bear Form only; Feral Cat A takes 1 point.'+PEND
ON['Righteous Fury']='Blizzard Dec 4: all threat +80% (was 33%).'+PEND
ON['Seal of Fury']='Blizzard Dec 4: about 18% less damage; with a shield, 100% of its damage becomes an absorb (was 50%). Prot B uses it; Ret A does not.'+PEND
for n,c in [('Righteous Fury','pal'),('Seal of Fury','pal'),('Improved Righteous Fury','pal'),('Holy Shield','pal'),('Holy Shock','pal'),('Oath of Light','pal'),('Lacerate','dru'),('Natural Reaction','dru'),('Thick Hide','dru'),('Primal Bite','dru')]:DATA['NOTE_CH'][n]=[c]

# ---------- deadlines ----------
for d in DATA['DEADLINES']:
  if d['id']=='pouch-use-early-dec':
    d['text']='Once claimed, the toy works during the \u201cWoW: Forever Launch Celebration\u201d, which Blizzard says \u201cexpires in early December\u201d. Then it is removed from your collection. Re-checked Dec 5, 9:30 AM PST: Blizzard\u2019s article still gives no exact end date, and nothing in the hotfix notes through Dec 4 removes it. Players were still asking on Dec 4 (3:57 PM PST) whether it will really be removed, so it was still in collections then. Reports that its purple flames fade within a minute continue; no Blizzard reply.'
  if d['id']=='raids-2026-12-09':
    d['text']=d['text'].replace('Re-checked Dec 4: still Dec 9, 3:00 PM PST; no newer Blizzard post changes it.','Re-checked Dec 5: still Dec 9, 3:00 PM PST; no newer Blizzard post changes it. Dec 4 hotfix: Reginald Windsor is now immune to Sap and similar effects during \u201cThe Great Masquerade\u201d (Onyxia attunement chain).')
DATA['DEADLINES']+=[
 dict(id='tune-pal-2026-12-07',scope='paladin',kind='starts',until='2026-12-08T08:00:00Z',when='Expected Mon Dec 7 (time not announced)',title='Paladin tuning expected Mon Dec 7 (Prot B affected, Ret A not)',text='Blizzard\u2019s Dec 4 post: Righteous Fury threat +80% (was 33%); Seal of Fury, Judgement of Fury and Holy Shield deal about 18% less damage; Seal of Fury turns 100% of its damage into an absorb (was 50%); Improved Righteous Fury 4/8/12%. Ret A uses none of these. No respec needed for either build.',url=TUNE,ended='Blizzard said these go live by Mon Dec 7. Check the hotfix notes for its confirmation.'),
 dict(id='tune-dru-2026-12-07',scope='druid',kind='starts',until='2026-12-08T08:00:00Z',when='Expected Mon Dec 7 (time not announced)',title='Bear tuning expected Mon Dec 7 (Cat leveling unaffected)',text='Blizzard\u2019s Dec 4 post: Natural Reaction dodge doubled, Thick Hide armor up, Lacerate weapon damage doubled; Maul, Lacerate and Primal Bite make less threat. All Bear Form. Feral Cat A and Balance B leveling is unchanged; no respec needed.',url=TUNE,ended='Blizzard said these go live by Mon Dec 7. Check the hotfix notes for its confirmation.')]

# ---------- news (each scoped to one character) ----------
N18=[
 A('paladin','2026-12-04','Blizzard (announced Dec 4, 11:36 AM PST; expected live Mon Dec 7)','Prot tuning: more threat and absorb, about 18% less Holy damage',
   'Blizzard\u2019s class tuning post: Righteous Fury raises all threat by 80% (was 33%). Damage from Seal of Fury, Judgement of Fury and Holy Shield is about 18% lower. Seal of Fury turns 100% of its damage into an absorb (was 50%). Improved Righteous Fury reduces damage taken by 4/8/12% (was 3/6/9%). What it means for you: Ret A uses none of these, so nothing changes. Prot B (Seal of Fury, Holy Shield, Improved Righteous Fury 3/3) gets tankier but kills a little slower while soloing. Endgame Tools (Dec 5) works out the Seal of Fury absorb at about 64% larger even after the damage cut. Ranking unchanged: Ret A stays #1, no respec.',TUNE),
 A('paladin','2026-12-04','Blizzard (announced Dec 4; expected live Mon Dec 7)','Holy: Holy Shock heals 20% more, Oath of Light about 50% stronger',
   'Holy Shock\u2019s base healing goes up by 20% before modifiers, and Oath of Light\u2019s benefits go up by about 50%. Neither talent is in Ret A or Prot B. Talents Forever\u2019s Dec 4 Paladin export already shows the new Holy Shock healing (rank 1: 132 to 142, was 110 to 118).',TUNE),
 A('paladin','2026-12-05','Talents Forever export + client files (ForeverDB)','Talent tooltips updated to the announced values',
   'Talents Forever regenerated the Paladin export on Dec 4 with \u201cBlizzard\u2019s notes over build 71139, 4 Dec 2026\u201d: Righteous Fury, Seal of Fury, Improved Righteous Fury and Holy Shock. Client build 1.60.1.71309 (Dec 5) has the same tooltips, plus a lower Judgement of Fury spell power coefficient (0.429 to 0.352). The app now shows these tooltips with a note that they may not be live until Blizzard confirms them.',B71309),
 A('paladin','2026-12-05','Player forum, single report, unconfirmed','Vengeance and Judgement crits: still open (Dec 5 re-check)','Re-checked Dec 5: still 2 posts (last Nov 16), no Blizzard reply, and nothing in the Dec 3 or Dec 4 hotfixes. Test it yourself before changing anything.',VFORUM),
 A('warrior','2026-12-04','Blizzard + Talents Forever','No Warrior changes in the Dec 4/7 tuning',
   'Blizzard\u2019s Dec 4 class tuning names no Warrior changes, and Talents Forever logs \u201cno change to Warrior data\u201d for it. The Dec 5 client build touches one Weaponmaster data record, with no tooltip change (ForeverDB). Arms vs 2H Fury: still no timed comparison, so the ranking stays.',TUNE),
 A('warrior','2026-12-05','Community report (Wowhead), unconfirmed','Sunder Armor in dungeons: no new word (Dec 5 re-check)','Still no Blizzard reply and nothing in the Dec 3 or Dec 4 hotfixes. ForeverDB\u2019s report page still lists it as player reports only.',WHSUN),
 A('druid','2026-12-04','Blizzard (announced Dec 4, 11:36 AM PST; expected live Mon Dec 7)','Bear tuning: tougher, less threat; Cat leveling unaffected',
   'Blizzard\u2019s class tuning post: Natural Reaction dodge 2/4/6/8/10% (was 1/2/3/4/5%); Thick Hide armor per level 1/2/3 (was 0.66/1.33/2); Lacerate weapon damage per stack 20% (was 10%). Lower threat multipliers: Maul 1.2 (was 1.75), Lacerate weapon damage 1.5 (was 3.33), Lacerate bleed 2.3 (was 3.33), Primal Bite 2.1 (was 3). What it means for you: Feral Cat A takes only Lacerate 1 and Primal Bite 1, both Bear Form abilities, and Balance B takes none of these, so solo leveling is unchanged. In Bear Form in groups, expect about 30% less threat from Maul, Primal Bite and the Lacerate bleed (Endgame Tools\u2019 estimate, Dec 5). No respec.',TUNE),
 A('druid','2026-12-05','Talents Forever export + client files (ForeverDB)','Talent tooltips updated to the announced values',
   'Talents Forever regenerated the Druid export on Dec 4 with Blizzard\u2019s Dec 4 notes (Lacerate, Natural Reaction). Client build 1.60.1.71309 (Dec 5) carries the same tooltips plus Thick Hide. The app shows them with a note that they may not be live until Blizzard confirms them.',B71309),
 A('druid','2026-12-05','Player forum, single report, unconfirmed','Inactive second spec after the Druid reset: still open (Dec 5 re-check)','Still one post (Nov 26), no Blizzard reply.',DUALF),
 A('mage','2026-12-04','Blizzard + Talents Forever','No Mage changes in the Dec 4/7 tuning',
   'Blizzard\u2019s Dec 4 class tuning names no Mage changes. Talents Forever: \u201cno change to Mage data\u201d (Mage data still from 1.60.1.70755). Client build 1.60.1.71309 (Dec 5) changes no Mage spell or talent (ForeverDB). Frost and Arcane builds unchanged.',TFMC),
 A('mage','2026-12-04','Community guide (Mobalytics, updated Dec 4, 10:51 AM PST)','Mobalytics suggests starting Arcane, then Frost if you like',
   'Mobalytics\u2019 Mage leveling guide (author Asuna_qt) recommends starting Arcane early for mana efficiency, with an Arcane 32/16/3 path, and swapping to Frost later if you want. Talents Forever\u2019s leveling count (orders planned Sep 18 to Nov 4, not recounted) still has 46.8% of Mage leveling orders leading in Frost and 31.1% in Arcane, so Frost 5/0/46 stays the default (my pick until you choose). Arcane 38/10/3 is already the alternative on the Build tab.',MOBA),
 A('shared','2026-12-04','Blizzard hotfixes (Dec 4 block, posted 6:13 PM PST)','Dec 4 hotfixes: Blackmaw Hold Purge, Onyxia chain',
   'Blackmaw Hold (level 55\u201360 dungeon): Elder Bloodmane\u2019s Purge no longer removes player buffs. \u201cThe Great Masquerade\u201d: Reginald Windsor is now immune to Sap and similar effects. The rest of the block retunes a class you don\u2019t play.',HF),
 A('shared','2026-12-05','Client files via ForeverDB (no Blizzard notes)','New client build 1.60.1.71309 (Dec 5)',
   'ForeverDB compared the Dec 5 client build with 1.60.1.71139: mostly the announced class tuning, plus 19 removed creature spells and two items that no longer bind. No race records changed (wow-forever.gg build report), so nothing new for your races. Client files can carry changes before the server turns them on.',B71309),
]
# Gold: Dec 5 prices, same house and metric as the Dec 3 entries (lowest listing, US Normal Alliance)
G18=[
 A('paladin','2026-12-05','Market data (ForeverDB, Blizzard auction feed, US Normal Alliance, read Dec 5, 9:04 AM PST)','Prices Dec 5: Mining and Blacksmithing bars','Lowest listing (Dec 3 in brackets): Copper Bar 97c (1s 10c), Thorium Bar 17s 99c (17s 78c), Arcanite Bar 32g 9s 99c (32g 94s 94c). Heavy Thorium Bar 1g 4s, 1,959 listed (up 239% in listings against the week, so the price may be soft). Ore prices weren\u2019t on these pages today, so no new ore figures.',MKT),
 A('warrior','2026-12-05','Market data (ForeverDB, US Normal Alliance, read Dec 5, 9:04 AM PST)','Prices Dec 5: Arcanite Bar 32g 10s, Silverleaf 17c','Lowest listing (Dec 3 in brackets): Arcanite Bar 32g 9s 99c (32g 94s 94c), 162 listed, 3% below its week; Thorium Bar 17s 99c (17s 78c); Silverleaf 17c (25c). Level-60 herbs: Black Lotus 15g 50c (463 listed), Death Lotus 8g 50s 89c. Material amounts per transmute in Forever are still unconfirmed, so no profit figure.',FARM),
 A('druid','2026-12-05','Market data (ForeverDB, US Normal Alliance, read Dec 5, 9:04 AM PST)','Prices Dec 5: leather','Lowest listing: Light Leather 34c, Medium Leather 90c. At level 60: Cured Rugged Hide 18g 89c (12% below its week), Devilsaur Leather 82s 68c, Enchanted Leather 1g 69s 47c. First Druid price snapshot, so no earlier figure to compare.',MKT),
 A('mage','2026-12-05','Market data (ForeverDB, US Normal Alliance, read Dec 5, 9:04 AM PST)','Prices Dec 5: cloth and dust','Lowest listing: Linen Cloth 19c, Silk Cloth 1s 96c, Runecloth 5s 1c, Strange Dust 1s 8c. Mooncloth 52g 97c (61 listed). First Mage price snapshot, so no earlier figure to compare.',MKT),
]
# scope guards
for x in N18+G18:
  s=x['title']+x['text']
  if x['scope']=='shared':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance|Mage|Gnome|Hunter',s),x['title']
  if x['scope']=='paladin':assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Warrior|Dwarf|Arms|Moonkin|Bear|Maul|Lacerate|\bMage\b|Gnome|Frost',s),x['title']
  if x['scope']=='warrior':assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Paladin|Human|Ret A|Moonkin|\bMage\b|Gnome|Righteous|Seal',s),x['title']
  if x['scope']=='druid':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Ret A|Arms|\bMage\b|Gnome|Righteous|Seal',s),x['title']
  if x['scope']=='mage':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance|Moonkin|Bear',s),x['title']
# superseded: Dec 3 prices and older "still open" re-checks
ARCH=[('GOLD','Prices Dec 3: ore and herbs'),('GOLD','Arcanite Bar 32g 95s'),('NEWS','Vengeance and Judgement crits: still open (Dec 3 re-check)'),('NEWS','Sunder Armor in dungeons: no new word'),('NEWS','Inactive second spec after the Druid reset: still open')]
for k,t in ARCH:
  hit=[x for x in DATA[k] if x['title']==t]
  assert hit,t
  for x in hit:x['arch']=True
DATA['NEWS']+=N18;DATA['GOLD']+=G18

# ---------- Prot B rotation: Seal of Fury absorb wording ----------
for band in DATA['ROT']['palProt']['single']:
  for st in band:
    if st['d']=='Seal of Righteousness, or Seal of Fury from 10 (with a shield, each swing grants a small absorb)':
      st['d']='Seal of Righteousness, or Seal of Fury from 10 (with a shield, each swing grants an absorb: 50% of its Holy damage, 100% once the Dec 7 tuning is live)'

# ---------- fact-check log, sources, meta ----------
DATA['LOG']+=[[x['title']+' \u2014 '+x['text'],x['status'],x['url'],x['scope']] for x in N18+G18]
DATA['LOG']+=[
 ['v18 \u2014 Paladin talent export re-fetched Dec 5 (generated Dec 4). Changed tooltips: '+', '.join(sorted(set(x.replace(' (spell)','') for x in changed['pal'])))+'.','Updated',TFPC,'paladin'],
 ['v18 \u2014 Druid talent export re-fetched Dec 5 (generated Dec 4). Changed tooltips: '+', '.join(sorted(set(x.replace(' (spell)','') for x in changed['dru'])))+'.','Updated',TFDC,'druid'],
 ['v18 \u2014 Warrior talent export re-fetched Dec 5 (generated Dec 4): no text change.','Checked',TFWC,'warrior'],
 ['v18 \u2014 Mage talent export re-fetched Dec 5 (generated Dec 4): no text change.','Checked',TFMC,'mage'],
 ['v18 \u2014 Ret A and Prot B checked against the Dec 4 tuning: both stay; no respec.','Checked',TUNE,'paladin'],
 ['v18 \u2014 Arms and 2H Fury: no Warrior lines in the Dec 4 tuning; both stay.','Checked',TUNE,'warrior'],
 ['v18 \u2014 Feral Cat A and Balance B checked against the Dec 4 tuning: both stay; no respec.','Checked',TUNE,'druid'],
 ['v18 \u2014 Frost and Arcane: no Mage lines in the Dec 4 tuning; both stay.','Checked',TUNE,'mage'],
 ['v18 \u2014 Mobalytics (Dec 4) suggests Arcane first for the Mage; not enough to change the default (Talents Forever data still leads Frost).','Not changed',MOBA,'mage'],
 ['v18 \u2014 Prices refreshed from ForeverDB, US Normal Alliance, lowest listing, read Dec 5, 9:04 AM PST (same house and metric as Dec 3). Dec 3 entries archived.','Updated',MKT,'shared']]
DATA['SRC']+=[['Class Tuning Incoming \u2013 December 4, 7 (Kaivax, Dec 4)','Blizzard forums',TUNE,'shared'],['Hotfixes (rolling, Dec 4 block)','Blizzard',HF,'shared'],['Build 1.60.1.71309 changelog (Dec 5)','ForeverDB',B71309,'shared'],['US Normal Alliance market (read Dec 5)','ForeverDB',MKT,'shared'],['Class tuning Dec 7 explainer (Dec 5)','Endgame Tools',EGT,'shared'],['Mage leveling guide (updated Dec 4)','Mobalytics',MOBA,'mage']]
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-12-05, 9:30 AM PST'
DATA['DATA_V']=18;DATA['NEW_LABEL']='New since Dec 4';DATA['NEW_LABELS']['18']='New since Dec 4'
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v18 data ready: news',len(N18),'gold',len(G18),'changed',{k:sorted(set(v)) for k,v in changed.items()})
