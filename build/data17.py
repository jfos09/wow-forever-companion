# ======================= v17: fourth character (Gnome Mage) + Dec 3–4 news =======================
# Run after data16.py. Mage content is scoped 'mage' or 'gnome' only.
import json,re,base64,hashlib,os,copy
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA=json.load(open(ROOT+'/build/data.json'))
NC=DATA['NC']
def B(a,b,zone,train,talents,quest,upgrade,dungeon): return dict(min=a,max=b,zone=zone,train=train,talents=talents,quest=quest,upgrade=upgrade,dungeon=dungeon)
EXP=ROOT+'/build/exports/mage.json'
raw=open(EXP,'rb').read();X=json.loads(raw)
SHA=hashlib.sha256(raw).hexdigest()
def S(d): return d if isinstance(d,str) else '\n'.join(S(x) for x in d) if isinstance(d,list) else str(d)
# ---------- sources ----------
TFX='https://talentsforever.com/export/mage.json'
TFL='https://talentsforever.com/mage/leveling'
TFB='https://talentsforever.com/mage/builds'
TFC='https://talentsforever.com/mage/changes'
TFR='https://talentsforever.com/racials'
WHF='https://www.wowhead.com/forever/guide/classes/mage/frost/dps-leveling-tips'
FDBG='https://foreverdb.net/guide/gnome-mage'
DMG='https://wowforeverinfo.com/guides/dun-morogh-1-12/'
FDBP='https://foreverdb.net/professions/best/mage'
FDBS='https://foreverdb.net/stats/mage'
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-3-2026'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'
POUCHBUG='https://us.forums.blizzard.com/en/wow/t/pouch-of-violet-dust-effect-wearing-off-right-away/2408859'
TIER='https://foreverdb.net/article/hotfix-1-60-1-71139-relentless-strikes-set-bonuses'
POLE='https://wowforeverclasses.com/articles/druid-weapons-wow-forever'
TSCAT='https://timesaver.gg/guides/wow-forever/druid/feral/stats'
HELIOS='https://classic.wago.io/kfMPTK284'
VANDICE='https://wago.io/cGbKpnHsf'
FROST39='https://talentsforever.com/mage/39/--05053200012130125-kmnosvutyxz-12'
FROST60='https://talentsforever.com/mage/60/05--053532333121331251-kmnosvutyxz0pwBlqr-12'
ARC60='https://talentsforever.com/mage/60/050225223120311531-55-003-BFGJIMNPOQDlSRHETK-12'
ARC30='https://talentsforever.com/mage/30/0500052031003101---BFGJIMNP-12'

# ---------- talent trees, abilities, icons ----------
names=['Arcane','Fire','Frost']
allt=[x['name'] for x in X['talents']['trees']]
DATA['TREES']['mag']={'cls':'mage','generated':X['generated'],'source':S(X['talents'].get('source','')),'trees':[]}
for tn in names:
  t=[x for x in X['talents']['trees'] if x['name']==tn][0]
  DATA['TREES']['mag']['trees'].append({'name':tn,'urlIndex':allt.index(tn),'talents':[{'n':x['name'],'r':x['row'],'c':x['col'],'max':x['max'],'req':x.get('req') if isinstance(x.get('req'),str) else None,'desc':x['desc'] if isinstance(x['desc'],list) else [x['desc']],'st':(x.get('classic') or {}).get('status','') if isinstance(x.get('classic'),dict) else ''} for x in t['talents']]})
  for x in t['talents']: DATA['TICON']['mag|'+tn+':'+x['name']]=x['icon']
ABIL=DATA['ABIL'];added=[]
for k,v in X['spell_desc'].items():
  _,name,rank=k.split('|')
  if not v.get('d'):continue
  m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
  if name in ABIL and ABIL[name]['cls']!='mag':continue
  if name not in ABIL or r<ABIL[name]['rk']:
    ABIL[name]={'rk':r,'d':S(v['d']),'lv':v.get('lv',''),'cls':'mag','l':' · '.join(' '.join(p for p in x if p) for x in v.get('l',[])) if isinstance(v.get('l'),list) else ''};added.append(name)
for n,ic in X['spellbook']['icons'].items():
  if n in ABIL and ABIL[n]['cls']=='mag':DATA['AICON'].setdefault(n,ic)
GNR=[r for r in X['racials']['Alliance'] if r['race']=='Gnome'][0]
for a in GNR['abilities']:
  ABIL[a[0]]={'rk':0,'d':a[1],'lv':'','cls':'race','l':'Gnome racial'};DATA['AICON'][a[0]]=a[2]
DATA['AICON']['__class_mag']='class_mage'
need=set(DATA['TICON'][k] for k in DATA['TICON'] if k.startswith('mag|'))|set(DATA['AICON'][k] for k in DATA['AICON'] if ABIL.get(k,{}).get('cls') in ('mag','race'))|{'class_mage'}
for n in need:
  if n not in DATA['IMG']:
    p=ROOT+f'/assets/icons/{n}.jpg'
    if os.path.exists(p):DATA['IMG'][n]='data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
    else:print('missing icon',n)
for k,f in [('Arcane','81'),('Fire','41'),('Frost','61')]:
  DATA['BG'][k]='data:image/jpeg;base64,'+base64.b64encode(open(ROOT+f'/assets/bg/{f}.jpg','rb').read()).decode()

# ---------- route (Frost default talents in the table) ----------
DATA['MAG']=[
B(1,5,'Coldridge Valley, Dun Morogh: start at the camp (29.9, 72.0). Mage trainer Marryk Nurribit in Anvilmar (28.7, 66.5)','1: Arcane Intellect, Fireball, Frost Armor. 4: Conjure Water, Frostbolt','None yet; talents start at 10','Glyphic Memorandum at 1: Sten Stoutarm sends you to your trainer','Wands: Mages can use them (client weapon table via guides)','None'),
B(6,9,'Coldridge Valley, then the tunnel to Kharanos (6–8): Kharanos and the Grizzled Den','6: Conjure Food, Fire Blast, Comprehend Scroll. 8: Arcane Missiles, Polymorph','None yet','None','Wands: Mages can use them (client weapon table via guides)','None'),
B(10,12,'Brewnall Village and the troll caves (8–10), then the east side of Dun Morogh (Amberstill Ranch, Gol\u2019Bolar Quarry); Loch Modan gate at 11 or 12','10: Frost Nova. 12: Slow Fall','10\u201312: Improved Frostbolt 3/5','Speak with Bink at 10 (Magis Sparkmantle in Kharanos, 47.5, 52.1), then Mage-tastic Gizmonitor (Bink in Ironforge, 27.0, 8.2): Arcane Orb or Arcane Staff','First wand upgrade (guide)','Hall of Thanes from 13'),
B(13,15,'Loch Modan (10\u201314)','14: Arcane Explosion','13\u201314: Improved Frostbolt 5/5. 15: Ice Shards 1/5','None',NC,'Hall of Thanes 13\u201318'),
B(16,20,'Westfall (14\u201320), Redridge from 18','16: Flamestrike. 18: Remove Lesser Curse. 20: Blink, Evocation, Mana Shield, Blizzard, Teleport: Ironforge and Stormwind','16\u201319: Ice Shards 5/5. 20: Frostbite 1/3','None',NC,'The Deadmines (end of Westfall)'),
B(21,25,'Redridge, Duskwood (22\u201326)','22: Scorch. 24: Counterspell','21\u201322: Frostbite 3/3. 23\u201324: Improved Frost Nova 2/2. 25: Ice Lance (Frost talent)','None',NC,'Excavation Site 24\u201329'),
B(26,30,'Wetlands (25\u201329), Hillsbrad and Alterac (28\u201331)','26: Cone of Cold. 28: Conjure Mana Agate. 30: Ice Armor','26\u201328: Shatter 3/3. 29: Ice Block. 30: Arctic Reach 1/2','None',NC,'City of Dalaran 28\u201333'),
B(31,35,'Not yet confirmed for Forever; check in-game','34: Mage Armor','31: Arctic Reach 2/2. 32\u201333: Fingers of Frost 2/2. 34: Cold Snap. 35: Winter\u2019s Chill 1/5','None',NC,'Not yet confirmed for Forever; check in-game'),
B(36,40,'Riverglades from the mid-30s','38: Conjure Mana Jade. 40: Frostfire Bolt, Portals: Ironforge and Stormwind; riding at 40','36\u201339: Winter\u2019s Chill 5/5. 40: Ice Barrier (Frost talent)','None',NC,'The Drowned City 35\u201340'),
B(41,45,'Riverglades to the mid-40s','42: new ranks','41\u201343: Permafrost 3/3. 44\u201345: Improved Cone of Cold 2/3 (my pick: Talents Forever has no agreed order past 39)','None',NC,'Krol\u2019dok Stronghold 40\u201345'),
B(46,50,'Not yet confirmed for Forever; check in-game','48: Conjure Mana Citrine. 50: Teleport: Dalaran (how it is learned is not known)','46: Improved Cone of Cold 3/3. 47\u201350: Improved Channeling 4/5 (Arcane)','None',NC,'Alcaz Prison 48\u201353'),
B(51,55,'Not yet confirmed for Forever; check in-game','52: new ranks','51: Improved Channeling 5/5. 52\u201354: Precision 3/3. 55: Frost Channeling 1/3','None',NC,'Blackmaw Hold 55\u201360'),
B(56,60,'Mount Hyjal at 60','56: Arcane Brilliance. 58: Conjure Mana Ruby','56\u201357: Frost Channeling 3/3. 58\u201360: Improved Blizzard 3/3','None',NC,'Shaper\u2019s Terrace 58\u201360')]
DATA['MS']['mag']=[[4,'Frostbolt (slows)'],[6,'Fire Blast'],[8,'Polymorph'],[10,'Frost Nova; first talent; Speak with Bink'],[20,'Blink, Evocation, Mana Shield, Blizzard'],[25,'Ice Lance and Ice Block (Frost talents)'],[34,'Cold Snap'],[40,'Ice Barrier; Frostfire Bolt; riding'],[60,'Level 60']]
DATA['QS']['mag']=[['1','Glyphic Memorandum','Sten Stoutarm (29.9, 71.2) in Coldridge Valley; sends you to your trainer in Anvilmar (ForeverDB, checked against build 1.60.1.71139)'],
 ['10','Speak with Bink, then Mage-tastic Gizmonitor','Magis Sparkmantle in Kharanos (47.5, 52.1) sends you to Bink in Ironforge (27.0, 8.2). Reward choice: Arcane Orb or Arcane Staff (guide)']]

# ---------- rotation ----------
DATA['ROT']['magFrost']={'single':[
 [{'t':'Before the pull','d':'Arcane Intellect and Frost Armor on yourself'},
  {'t':'Open','d':'Cast Fireball from as far away as you can'},
  {'t':'From 4','d':'Frostbolt slows the enemy, so you get an extra cast before it reaches you'},
  {'t':'Finish','d':'Fire Blast (6): instant; use it when the enemy is about to reach you or to finish it'}],
 [{'t':'Open','d':'Precast Frostbolt and cast a couple more while the enemy runs to you'},
  {'t':'Close range','d':'Frost Nova (10) if it gets too close and is not near death; move away during the global cooldown'},
  {'t':'From 25','d':'Ice Lance (Frost talent) if the target is frozen or Fingers of Frost is active'},
  {'t':'Mana','d':'Wand when out of mana or to finish enemies off'}],
 [{'t':'Frozen target','d':'Cone of Cold (26) if the enemy is frozen, Fingers of Frost is active, or you have 3 or more Winter\u2019s Chill stacks; also to slow and create space'},
  {'t':'Shield','d':'Ice Barrier (40, talent): absorbs damage, +15% Frost damage, no casting pushback while shielded'},
  {'t':'Reset','d':'Cold Snap (34, talent) finishes the cooldowns on your other Frost spells'}]],
 'pack':[
 [{'t':'Two enemies','d':'Polymorph (8) one, kill the other'},
  {'t':'Escape','d':'Frost Nova, then run'}],
 [{'t':'Three or more','d':'Arcane Explosion (14) or Flamestrike (16) when enemies die quickly'},
  {'t':'Kite','d':'Blizzard (20) to kite; damage from Blizzard breaks Frost Nova (Blizzard, Nov 13)'}],
 [{'t':'Three or more','d':'Cone of Cold to slow, then Blizzard; Cold Snap if the Frost cooldowns are down'},
  {'t':'Racial','d':'Eureka!: 8 sec of 10% cheaper, 10% stronger non-periodic damage; use it on a big pull'}]],
 'emerg':['Frost Nova, then move away','Blink (20): 20 yards forward; frees you from stuns and immobilizing effects','Ice Block (25, talent): immune for 10 sec, but you cannot act','Escape Artist (racial): removes movement-impairing effects, immune for 3 sec','Health potion','Polymorph an add']}
DATA['ROT']['magArc']=copy.deepcopy(DATA['ROT']['magFrost'])
DATA['ROT']['magArc']['single']=[
 DATA['ROT']['magFrost']['single'][0],
 [{'t':'Open','d':'Frostbolt or Fireball from range'},
  {'t':'Fight','d':'Arcane Missiles (8); Improved Channeling (10\u201314) stops pushback on it'},
  {'t':'Free casts','d':'Arcane Concentration (15\u201319): 10% chance of Clearcasting, your next damage spell costs no mana'},
  {'t':'Control','d':'Polymorph an add; Frost Nova to make space'}],
 [{'t':'Core','d':'Arcane Blast (22, talent): each cast adds 12% of your Intellect as spell damage and doubles its mana cost, up to 4 stacks'},
  {'t':'Burst','d':'Arcane Wrath (29, talent) and Presence of Mind (35, talent): your next cast is instant'},
  {'t':'Cooldown','d':'Arcane Power (49, talent): +30% damage, +30% mana cost for 15 sec'}]]

# ---------- solo ----------
DATA['SOLO']['mag']={'down':['Conjure Water (4) and Conjure Food (6): free drinks and food; drinks restore 25% more mana since Dec 1 (Blizzard)','Make a stack of water before you start playing, so you can spend mana more freely (Wowhead)','Evocation (20): mana regeneration +1,500% for 8 sec while channeling','Wand to finish enemies and save mana'],
 'skip':['All dungeons are optional','AoE grinding was nerfed in Forever (Wowhead)','Frost-immune enemies are hard until later levels (Wowhead)'],
 'gold':'Class training costs gold at every new rank. Buy your main damage ranks first; Amplify Magic and Dampen Magic can wait (Wowhead).'}
DATA['RACE']['mag']='Gnome';DATA['SCOPE']['mag']=['shared','mage','gnome']
DATA['RACIALS']['Gnome']=[a[0]+': '+a[1] for a in GNR['abilities']]
DATA['GNOME']=dict(scope='gnome',title='Your race: Gnome',
 facts=[['Start','Coldridge Valley in Dun Morogh, shared with the gnome starting camp. You leave through the tunnel to Kharanos.','Guides',DMG],
  ['Class','The Gnome racials are the same for a Mage as for any Gnome class; only the Mage side is covered here.','Export',TFX],
  ['Escape Artist','Instant, 2 min cooldown: escape movement-impairing effects and become immune to them for 3 sec.','Export',TFX],
  ['Expansive Mind','Maximum Mana, Rage or Energy +5%, whichever your class uses.','Export',TFX],
  ['Eureka!','Instant, 2 min cooldown: for 8 sec, non-periodic damaging abilities cost 10% less and deal 10% more damage. Channeled spells are not periodic.','Export',TFX],
  ['Engineering Specialization','Engineering devices fail or backfire 20% less often.','Export',TFX],
  ['Kirin Tor','Since Nov 25, Gnomes can no longer go to war with the Kirin Tor.','Blizzard',HF]],
 srcs=[['Gnome racials (Mage export, Nov 27)','Talents Forever',TFX],['Gnome Mage: your first 10 levels (Dec 4)','ForeverDB',FDBG],['Dun Morogh 1\u201312 (Nov 9)','WoW Forever Info',DMG],['Hotfixes (rolling)','Blizzard',HF]])

# ---------- professions ----------
DATA['PATHS']['mag']={'class':{'pair':'Tailoring + Enchanting',
  'why':['Tailoring turns the cloth enemies drop into cloth armor you can wear, with spell power.','Enchanting turns gear you don\u2019t need into dust for enchants, and it makes wands.','Enchanting\u2019s camp feature, the Enchanted Lute (skill 20): +308 armor, +13 all stats and +22 all resistances; (ForeverDB, client data).','ForeverDB ranks Tailoring + Enchanting first for every Mage spec.'],
  'milestones':[['Skill 1 (Cooking)','Basic Campfire: holds up to 3 camp features'],['Skill 20','Enchanted Lute (Enchanting)'],['Tailoring or Enchanting 150, 225, 300','One Legacy point each']],
  'benefits':[['Tailoring: 4 items on ForeverDB\u2019s level-60 best-in-slot lists for Mages, 81 best on the way',FDBP],['Enchanting: 5 Mage leveling best-in-slot items, such as wands and off-hands',FDBP],['Armor kits (Mystic kits, Leatherworking) go on chest, legs, hands or feet and beat chest Intellect enchants for Frost (Wowhead)',WHF]],
  'alt':'Also good: Alchemy + Herbalism (potions and elixirs, including spell power elixirs).',
  'unconf':['Which Tailoring pieces beat quest rewards at each level','Trainer level requirements for Expert and Artisan'],'scope':'mage'},
 'gold':{'pair':'Two gathering professions (Herbalism, Mining or Skinning)',
  'why':['They make money from the very first herb, vein or beast.','You can swap one for a crafting profession later; dropping a profession loses its skill, so decide before you raise it far.','Gnomes\u2019 Engineering Specialization helps Engineering, but it only cuts device failures, so it is not a gold argument.'],
  'milestones':[['Skill 20','Camp feature of each gathering profession'],['Herbalism 140','Greenhouse (blueprint): grows herbs from seeds']],
  'benefits':[['Gathering professions make decent money while leveling (Wowhead Frost leveling guide)',WHF]],
  'alt':'Gold per hour: not yet confirmed for Forever.','unconf':['Herb, ore and cloth prices on your realm'],'scope':'mage'}}

# ---------- builds ----------
FR=[('Frost:Improved Frostbolt',5),('Frost:Ice Shards',5),('Frost:Frostbite',3),('Frost:Improved Frost Nova',2),('Frost:Ice Lance',1),('Frost:Shatter',3),('Frost:Ice Block',1),('Frost:Arctic Reach',2),('Frost:Fingers of Frost',2),('Frost:Cold Snap',1),("Frost:Winter's Chill",5)]
FRC=[('Frost:Ice Barrier',1),('Frost:Permafrost',3),('Frost:Improved Cone of Cold',3),('Arcane:Improved Channeling',5),('Frost:Precision',3),('Frost:Frost Channeling',3),('Frost:Improved Blizzard',3)]
AR=[('Arcane:Improved Channeling',5),('Arcane:Arcane Concentration',5),('Arcane:Missile Barrage',2),('Arcane:Arcane Blast',1),('Arcane:Arcane Impact',3),('Arcane:Arcane Meditation',3),('Arcane:Arcane Wrath',1),('Arcane:Arcane Mind',5),('Arcane:Presence of Mind',1),('Arcane:Arcane Instability',3),('Arcane:Arcane Subtlety',2),('Frost:Precision',3),('Fire:Incineration',5),('Arcane:Arcane Power',1),('Arcane:Arcane Geometry',2),('Arcane:Magic Absorption',2),('Fire:Accelerant',5),('Arcane:Arcane Shielding',2)]
keys={tr['name']+':'+t['n'] for tr in DATA['TREES']['mag']['trees'] for t in tr['talents']}
for n,_ in FR+FRC+AR:assert n in keys,n
def order(seqs,src,note,url):
  out=[];lv=10
  for n,k in seqs:
    for _ in range(k):out.append({'lv':lv,'t':n,'src':src,'note':note,'source':url});lv+=1
  assert lv==61,lv
  return out
def order2(a,b,src1,note1,url1,src2,note2,url2):
  out=[];lv=10
  for n,k in a:
    for _ in range(k):out.append({'lv':lv,'t':n,'src':src1,'note':note1,'source':url1});lv+=1
  for n,k in b:
    for _ in range(k):out.append({'lv':lv,'t':n,'src':src2,'note':note2,'source':url2});lv+=1
  assert lv==61,lv
  return out
NF='Talents Forever\u2019s Frost Mage leveling order, agreed to level 39 (46.8% of 71,372 Mage leveling orders lead in Frost, counted Nov 5).'
NC2='My pick. Talents Forever: no agreed order for 40\u201349; of the 303 Frost builds that reach it, most take Ice Barrier (97%), Permafrost (62%), Improved Cone of Cold (58%) and Improved Channeling (38%).'
NA='Talents Forever\u2019s Arcane Mage leveling order, which runs to level 60 (31.1% of Mage leveling orders).'
DATA['MAGBUILDS']=[
 dict(id='magA',name='Frost (default, my pick until you confirm)',short='Frost',split='5/0/46',rank='#1',rot='magFrost',url=FROST60,url30=FROST39,
  blurb='Slows and freezes keep enemies away while you cast; Ice Lance (25) hits frozen targets for 300% more. Frost leads both Talents Forever counts: 46.8% of Mage leveling orders and 48% of level-60 Mage builds. My pick until you tell me your spec.',
  order=order2(FR,FRC,'tf',NF,TFL,'mine',NC2,TFL)),
 dict(id='magB',name='Arcane',short='Arcane',split='38/10/3',rank='#2',rot='magArc',url=ARC60,url30=ARC30,
  blurb='Arcane Blast stacks and Clearcasting for mana. Second in Talents Forever\u2019s leveling count (31.1%), but the #1 single level-60 Mage build there is Arcane 34/8/9.',
  order=order(AR,'tf',NA,TFL))]
DATA['MWHY']={'rank':[['#1 Frost (my pick)','Kill speed 4, downtime 3, safety 5, gear dependence 3, ease 4 = 19'],['#2 Arcane','Kill speed 4, downtime 3, safety 3, gear dependence 3, ease 3 = 16']],
 'text':['Frost wins on safety for solo play: slows and freezes keep enemies off you, and Ice Block and Ice Barrier add escapes (Wowhead Frost leveling guide).','Frost also leads both Talents Forever counts: 46.8% of Mage leveling orders and 48% of level-60 Mage builds.','Wowhead says the first 2 points in Wand Specialization are worth taking early. Talents Forever\u2019s Frost order does not take them, and Talents Forever wins when sources conflict, so the default follows Talents Forever.','Past level 39 Talents Forever has no agreed Frost order, so levels 40\u201360 are my pick from the talents most Frost builds take there.','Scores are my own judgement from the sources, not measured. No timed comparison of Mage leveling builds exists yet.'],
 'srcs':[['Mage leveling orders (counted Nov 5)','Talents Forever',TFL],['Mage builds (rebuilt Dec 4)','Talents Forever',TFB],['Frost Mage leveling guide (Nov 30)','Wowhead',WHF]]}

# ---------- stats ----------
DATA['STATS']['mag']={'checked':'2026-12-04, 8:30 AM PST',
 'rules':[['Hit and critical strike are each one stat for spells, melee and ranged attacks.','Blizzard','https://news.blizzard.com/en-us/article/24303313/world-of-warcraft-forever-deep-dive-panel-recap'],
  ['Since Dec 1, each point of Stamina above 20 gives 15 health (was 10). Drinks restore 25% more mana.','Blizzard','https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-1-2026'],
  ['Wowhead: your baseline spell damage is low compared with Vanilla, so spell power matters more for leveling.','Guides',WHF]],
 'conv':[['Spell power','Raises spell damage; the per-spell coefficients are not in this list','Guides',WHF],
  ['Intellect','15 mana per point after the first 20; spell crit: 21.1 Intellect = 1% at level 25, 59.5 at 60 (client table)','Datamine',FDBS],
  ['Stamina','15 health per point above 20 Stamina (Blizzard, Dec 1)','Blizzard','https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-1-2026'],
  ['Spirit','Mana regeneration while not casting (stops for 5 sec after you spend mana); amount not in the client','Unconfirmed',FDBS],
  ['Agility','Crit and armor only; little for a caster','Datamine',FDBS]],
 'race':[['Expansive Mind (Gnome)','Maximum mana +5%','Export',TFX],
  ['Eureka! (Gnome)','8 sec: non-periodic damaging abilities cost 10% less and deal 10% more','Export',TFX],
  ['Ice Shards (Frost 15\u201319)','Up to +100% critical strike damage bonus for Frost spells','Export',TFX],
  ['Shatter (Frost 26\u201328)','Up to +50% spell crit chance against Frozen targets','Export',TFX]],
 'builds':{'magA':{'diff':'Default (my pick). Frost: spell power first, then Intellect for mana.','phases':[
   {'lo':10,'hi':39,'label':'Levels 10\u201339 (Frost)','order':[['Spell power','Wowhead: spell power consumables and food help because base spell damage is low in Forever.','Guides'],['Intellect','Bigger mana pool, fewer drinks; Expansive Mind adds 5%.','Datamine'],['Spell hit when offered','Precision (Frost) adds up to 6% spell hit.','Export'],['Stamina','Survival on bad pulls; 15 health per point since Dec 1.','Blizzard']]},
   {'lo':40,'hi':60,'label':'Levels 40\u201360 (Ice Barrier)','order':[['Spell power','Same reason.','Guides'],['Spell crit','Ice Shards and Shatter reward crits on frozen targets.','Export'],['Intellect','Mana.','Datamine'],['Stamina','Survival.','Inference']]}]},
  'magB':{'diff':'Arcane: spell power and Intellect; Arcane Blast scales with Intellect.','phases':[
   {'lo':10,'hi':39,'label':'Levels 10\u201339 (Arcane)','order':[['Spell power','Arcane spells scale with it.','Guides'],['Intellect','Arcane Blast adds 12% of your Intellect as spell damage per stack; Arcane Mind (30\u201334) adds up to 10% Intellect.','Export'],['Stamina','Survival.','Inference']]},
   {'lo':40,'hi':60,'label':'Levels 40\u201360 (Arcane Power)','order':[['Spell power','Same reason.','Guides'],['Intellect','Same reason.','Export'],['Spell hit and crit','Precision 41\u201343, Arcane Instability.','Export']]}]}},
 'n60':[['Wowhead leveling guide: spell power food beats Intellect food at every level for Frost.','Guides',WHF]],
 'unconf':[['Spell power coefficients for Frostbolt and Ice Lance in Forever.','Spell hit cap while leveling.']]}
DATA['STAT_SRC']['mag']=[['Mage talent export (Nov 27)','Talents Forever',TFX],['Frost Mage leveling guide (Nov 30)','Wowhead',WHF],['Mage stats explained (client 1.60.1.71139)','ForeverDB',FDBS],['Hotfixes (rolling)','Blizzard',HF]]

# ---------- food (Mage) ----------
DATA['FOOD_MAG']=dict(scope='mage',home='Spell Power food (Intellect food if cheaper)',
 rules=[['Eat Spell Power food while leveling: Wowhead says it beats Intellect food at every level for Frost. Intellect food is fine if it is cheaper.','Guides',WHF],
  ['Every food buff also gives +5% experience from kills while you are Well Fed, after sitting and eating for at least 10 seconds.','Guides',WHF],
  ['Only one Well Fed buff at a time, so pick one food.','Guides',WHF]],
 food=[['5','Spell Power food (+1)','Lowest Spell Power food listed by Wowhead.',WHF],
  ['10','Spell Power food (+4)','Wowhead\u2019s quick pick for levels 1\u201319.',WHF],
  ['25','Spell Power food (+14)','Wowhead\u2019s quick pick for levels 20\u201339.',WHF],
  ['35','Spell Power food (+22)','Next step up in Wowhead\u2019s food table.',WHF],
  ['45','Spell Power food (+28)','Wowhead\u2019s quick pick for levels 40\u201360.',WHF]],
 srcs=[['Frost Mage leveling guide (consumables and food, Nov 30)','Wowhead',WHF]])

# ---------- Legacy (Mage picks) and level 25 ----------
LG=DATA['LEGACY']
DATA['LEGACY_MAG']=dict(scope='mage',rec=LG['rec'],
 picks=[dict(pts='1\u20135',perk='Well Rested 1\u21925',why='You level slowly across your characters, so each one often sits at the rested-XP cap. More cap and faster refill means more double-XP kills. It is also the step before Talented.',tag='Inference',url='https://www.wowhead.com/forever/guide/legacy-system-overview'),
  dict(pts='6\u201310',perk='Talented 1\u21925',why='Moves each talent point one level earlier, so Frost reaches Ice Lance, Shatter and Ice Block sooner.',tag='Guides',url='https://www.wowhead.com/forever/guide/legacy-system-overview'),
  dict(pts='11\u201314',perk='Field Guide 1\u21923, then Frequent Flier',why='Cheaper, faster flights. The Mage\u2019s own Teleport (20) and Portal (40) spells cover the big cities, so this is a comfort pick.',tag='Export',url='https://talentsforever.com/legacy'),
  dict(pts='15\u201316',perk='Thrill of Adventure 1\u21922',why='2% health and mana back after kills outdoors. Mana back between pulls means less drinking.',tag='Guides',url='https://www.wowhead.com/forever/guide/legacy-system-overview')],
 what=[LG['what'][0],['Your points','Taking this Mage to 25, 45 and 60 adds one point each to the same account pool as your other characters (Novice Mage at 25), and so do 150, 225 and 300 in a crafting profession (not Herbalism, Mining or Skinning). Enter your account total below; the panel shows it in game (Y).','Export',TFX],LG['what'][2],LG['what'][3]],
 skip=LG.get('skip',''),srcs=LG['srcs'][:4])
DATA['LV25_MAG']=dict(scope='mage',checked='2026-12-04, 8:30 AM PST',intro='At 25 you have 16 talent points. On the Frost build (my pick) they sit like this.',
 next=[['26\u201328','Shatter 3/3','Up to +50% spell crit against Frozen targets.'],['29','Ice Block','Immune for 10 sec; an escape when things go wrong.'],['30\u201331','Arctic Reach 2/2','More range on Frostbolt, Ice Lance and Blizzard.']])

# ---------- add-ons ----------
DATA['ADDONS']['mag']=[
 ['Helios Frost','Frost Mage HUD built for ForeverAuras (Nov 27): Frostbolt and core ability icons, procs and buffs in one block. Needs ForeverAuras; regular WeakAuras will not load it.','Community',HELIOS],
 ['Vandice - Mage - Essentials','Lightweight Frost Mage pack (Dec 2), no custom Lua code.','Community',VANDICE]]

# ---------- audit ----------
DATA['AUDIT']['mage']=dict(generated=X['generated'],sha256=SHA,retrieved='2026-12-04',url=TFX)

# ---------- deadlines: Pouch fix (no assumed Dec 1 cutoff) ----------
for d in DATA['DEADLINES']:
  if d['id']=='pouch-use-early-dec':
    d['nodate']=True
    d['when']='ends early December (no exact date from Blizzard)'
    d['title']='Pouch of Violet Dust: ends early December (no exact date from Blizzard)'
    d['text']=('Once claimed, the toy works during the \u201cWoW: Forever Launch Celebration\u201d, which Blizzard says \u201cexpires in early December\u201d. '
      'Then it is removed from your collection. Re-checked Dec 4: Blizzard\u2019s article (last changed Nov 5) still gives no exact end date, so this banner no longer assumes Dec 1. '
      'Players keep reporting (latest Dec 3, 7:44 PM PST) that its purple flames fade within a minute; no Blizzard reply.')
  if d['id']=='raids-2026-12-09':
    d['text']=d['text'].replace(' Re-checked Nov 28: still Dec 9.',' Re-checked Dec 4: still Dec 9, 3:00 PM PST; no newer Blizzard post changes it.')

# ---------- news Dec 3–4 ----------
def A(scope,date,status,title,text,url,v=17):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
N17=[
 A('shared','2026-12-03','Blizzard confirmed','Dec 3 hotfixes: tribute buffs in the North dungeon wing drop on death','Blizzard (Dec 3, 4:05 PM PST) fixed the tribute buffs in the North wing of that dungeon persisting through death. This confirms the Dec 3 community report. Baron Rivendare now opens the outer portcullis on death or reset.',HF),
 A('shared','2026-12-04','Client files via ForeverDB (no Blizzard notes yet)','Dec 4 server hotfix: raid set bonuses rewritten','ForeverDB compared the client files before and after a Dec 4 hotfix to build 1.60.1.71139. Several raid-tier set bonuses now point to different abilities. Blizzard has not posted notes for it.',TIER),
 A('shared','2026-12-04','Blizzard confirmed (re-checked)','Pouch of Violet Dust: still \u201cearly December\u201d, no exact date','Blizzard\u2019s Pouch article (last changed Nov 5): the Launch Celebration \u201cexpires in early December\u201d. The banner now says that instead of assuming Dec 1. Players still report the purple flames fading within a minute; no Blizzard reply.',POUCH),
 A('paladin','2026-12-03','Blizzard confirmed','Eye for an Eye and Sanctified Judgement fixed','Eye for an Eye was damaging your current target instead of the attacker, and it dealt damage when you were critically healed by a heal-over-time effect; both fixed. Sanctified Judgement was restoring more mana than intended when talented into Benediction. Both of your Paladin builds take Benediction 5/5 and Sanctified Judgement 3/3, so expect a little less mana back from those Judgements.',HF),
 A('mage','2026-12-04','Added','Fourth character: Gnome Mage','This update adds your Gnome Mage. Default build: Frost (my pick until you confirm), following Talents Forever\u2019s Frost leveling order to 39, with my pick for 40\u201360. Alternative: Arcane.',TFL),
 A('mage','2026-12-01','Blizzard confirmed','Mage fixes Dec 1: Frostfire Bolt, Blizzard Clearcasting, Fingers of Frost','Frostfire Bolt no longer gains double benefit from Arcane Blast stacks. Blizzard no longer rolls for Clearcasting at lower ranks or twice at max rank. Back-to-back Pyroblast no longer keeps Heating Up stacks. Fingers of Frost rolls once per Blizzard wave, not once per target hit.',HF),
 A('mage','2026-11-25','Blizzard confirmed','Frigid Power is Magic now (Nov 25)','Frigid Power is now categorized as Magic and can be dispelled.',HF),
 A('mage','2026-11-13','Blizzard confirmed','Frost Nova breaks from procs and Blizzard (Nov 13)','Frost Nova is now correctly broken by damage from procs and damage from Blizzard.',HF),
 A('mage','2026-11-09','Blizzard confirmed','Clearcasting fixes (Nov 9)','Flamestrike\u2019s ticks on the ground no longer consume Clearcasting. Arcane Concentration\u2019s chance now splits correctly across the cast and every bolt.',HF),
 A('mage','2026-11-06','Blizzard confirmed','Research spell removed; Arcane Blast 18 sec (Nov 6)','Mages were still learning the Research spell and losing it on relog; you should only have Study. Arcane Blast\u2019s duration fixed to 18 sec.',HF),
 A('mage','2026-11-10','Talents Forever','No Mage talent data change since Nov 2','Talents Forever\u2019s Mage changes page (Mage data from 1.60.1.70755): no Mage change since, and the Nov 25 changes did not touch Mage data. Blizzard\u2019s Mage hotfix lines above are bug fixes.',TFC),
 A('mage','2026-12-04','Client files via ForeverDB (no Blizzard notes yet)','Mage DPS 5-set bonus rewritten','Manaflare Regalia 5-piece now: Arcane Power cooldown \u221260 sec, Combustion lasts until 4 critical strikes, +5% chance to trigger Fingers of Frost. The old bonus was about Frostfire Bolt.',TIER),
 A('warrior','2026-12-04','Client files via ForeverDB (no Blizzard notes yet)','Warrior tier set bonuses swapped','Battlegear of Glory 5-piece now lowers Bloodrage\u2019s cooldown by 30 sec (was Recklessness). Battleplate of Glory: 3-piece Challenging Shout \u2212300 sec (was Intervene \u221210 sec); 5-piece Last Stand \u221260 sec (was Shield Wall \u221230 sec). Only matters at level 60 in raids.',TIER),
 A('druid','2026-12-04','Client files via ForeverDB (no Blizzard notes yet)','Druid tier set bonuses swapped','Grovekeeper Rage: 3-piece Challenging Roar \u2212300 sec (was Rebirth in Bear Form); 5-piece Barkskin \u221220 sec (was Berserk). Grovekeeper Raiment 3-piece: Rebirth +15 yards range and \u221250% mana (was Barkskin cooldown). Only matters at level 60 in raids.',TIER),
 A('druid','2026-12-01','Client data via guides','Druids can train polearms from level 20','The Forever client\u2019s weapon skill table lets Druids learn polearms, unlike Classic. Alliance: Woo Ping in Stormwind, level 20, 1 gold (guide, updated Dec 1). Not a Blizzard note.',POLE),
 A('druid','2026-12-04','Sources disagree, unconfirmed','Cat Form: Strength vs Agility still open','Timesaver (Dec 4, marked speculative): Agility and Strength are equal at 60 (Strength 2 attack power per point; Agility 1 attack power in Cat Form plus crit). Hearthproof\u2019s leveling list puts Strength above Agility. No Blizzard or Talents Forever statement.',TSCAT)]
N17[0]['text']=N17[0]['text'].replace('Dire [redacted] Tribute','Tribute')
G17=[]
OTH=r'Druid|Skyborne|Zephras|Feral|Balance|Warrior|Dwarf|Arms|Moonkin'
for x in N17+G17:
  s=x['title']+x['text']
  if x['scope']=='shared':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance|Mage|Gnome',s),x['title']
  if x['scope'] in('paladin','human'):assert not re.search(OTH,s) and not re.search(r'\b(Mage|Gnome)\b',s),x['title']
  if x['scope'] in('warrior','dwarf'):assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Paladin|Human|Ret A|Moonkin|Mage|Gnome',s),x['title']
  if x['scope'] in('druid','skyborne'):assert not re.search(r'Paladin|Warrior|Human|Dwarf|Ret A|Arms|Mage|Gnome',s),x['title']
  if x['scope'] in('mage','gnome'):assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance|Moonkin',s),x['title']
DATA['NEWS']+=N17;DATA['GOLD']+=G17

# ---------- Druid open questions ----------
st=DATA['STATS']['dru']
st['unconf']=[u for u in st['unconf'] if 'polearms' not in u[0] and not u[0].startswith('Strength versus Agility for Cat')]
st['unconf'].append(['Strength versus Agility for Cat: still split (Timesaver, Dec 4, marks Agility = Strength as speculative; Hearthproof ranks Strength above Agility for leveling).',TSCAT])
w=DATA['WEAPONS']['dru']
w['path']=[[r[0], r[1], r[2].replace('Polearm (needs polearm skill: unconfirmed)','Polearm (polearm skill from level 20: client weapon table via guides)'), *r[3:]] for r in w['path']]
w['notes']=[n.replace('Feral: two-hand maces, staves and polearms.','Feral: two-hand maces, staves and polearms (polearms trainable from level 20 at Woo Ping in Stormwind, 1 gold; client weapon table via guides, Dec 1).') for n in w['notes']]
DATA['RESOLVED'].append(dict(scope='druid',date='2026-12-01',status='Mostly resolved \u2014 client weapon table via guides',title='Can Druids train polearms?',text='Yes: the Forever client\u2019s weapon skill table lets Druids learn polearms. Alliance trainer Woo Ping in Stormwind, level 20, 1 gold (wowforeverclasses, updated Dec 1). Blizzard has not posted it.',url=POLE,v=17))

DATA['LOG']+=[[x['title']+' \u2014 '+x['text'],x['status'],x['url'],x['scope']] for x in N17]
DATA['LOG'].append(['v17 \u2014 fourth character: Gnome Mage (Frost default, my pick; Arcane alternative; route from Coldridge Valley; rotation, stats, Spell Power food, professions Tailoring + Enchanting vs gathering, Gnome racials, Legacy picks, ForeverAuras picks).','Added',TFL,'mage'])
DATA['LOG'].append(['v17 \u2014 Pouch of Violet Dust banner no longer assumes Dec 1; it says \u201cends early December (no exact date from Blizzard)\u201d.','Fixed',POUCH,'shared'])
DATA['SRC']+=[['Mage talent export (Nov 27)','Talents Forever',TFX,'mage'],['Mage leveling orders','Talents Forever',TFL,'mage'],['Mage builds','Talents Forever',TFB,'mage'],['Mage changes','Talents Forever',TFC,'mage'],['Frost Mage leveling guide (Nov 30)','Wowhead',WHF,'mage'],['Gnome Mage: your first 10 levels (Dec 4)','ForeverDB',FDBG,'gnome'],['Dun Morogh 1\u201312 (Nov 9)','WoW Forever Info',DMG,'gnome'],['Best professions for Mages','ForeverDB',FDBP,'mage'],['Forever hotfixes (rolling, Dec 3)','Blizzard',HF,'shared'],['Dec 4 hotfix: set bonuses (client files)','ForeverDB',TIER,'shared']]
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-12-04, 8:30 AM PST'
DATA['DATA_V']=17;DATA['NEW_LABEL']='New since Dec 3';DATA['NEW_LABELS']['17']='New since Dec 3'
# Druid Legacy text said "three characters"; now four
for _p in DATA['LEGACY_DRU']['picks']:
  _p['why']=_p['why'].replace('across three characters','across your characters')

# Druid gold path named the Mage buff; reworded so Mage spell names stay on the Mage page
for _b in DATA['PATHS']['dru']['gold']['benefits']:
  if isinstance(_b,list) and 'does not stack with Arcane Intellect' in _b[0]: _b[0]=_b[0].replace('; does not stack with Arcane Intellect','')

# ---------- official talent notes belong to one class (Mage Precision shares a name with Paladin Precision) ----------
DATA['NOTE_CH']={'Consecration':['pal'],'Judgement':['pal'],'Precision':['pal'],'Seal of Command':['pal'],'Unsealed Wrath':['pal'],
 'Berserker Rage':['war'],'Flurry':['war'],'Gore Drinker':['war'],'Reckless Swings':['war'],'Sweeping Strikes':['war'],'Unbridled Wrath':['war']}

# deny-list check: mage blocks must not mention the other characters
_m=json.dumps({k:DATA[k] for k in ['MAG','MAGBUILDS','MWHY','GNOME','LEGACY_MAG','LV25_MAG','FOOD_MAG']}|{'r':DATA['ROT']['magFrost'],'b':DATA['ROT']['magArc'],'s':DATA['STATS']['mag'],'p':DATA['PATHS']['mag'],'q':DATA['QS']['mag'],'m':DATA['MS']['mag'],'o':DATA['SOLO']['mag'],'ra':DATA['RACIALS']['Gnome'],'ad':DATA['ADDONS']['mag']},ensure_ascii=False)
for wd in ['Paladin','Warrior','Human','Dwarf','Druid','Skyborne','Zephras','Night Elf','Ret A','Arms','Feral','Balance','Moonkin']:assert not re.search(r'\b'+wd+r'\b',_m),wd
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v17 data ready: news',len(N17),'abil added',len(added),'sha',SHA[:12])
