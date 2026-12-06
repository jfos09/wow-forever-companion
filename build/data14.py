# ======================= v14: third character (High Order Skyborne Druid) + Nov 19–24 news =======================
# Run after data.py. Appends to data.json. Druid content is scoped 'druid' or 'skyborne' only.
import json,re,base64,hashlib,os
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA=json.load(open(ROOT+'/build/data.json'))
NC=DATA['NC']
def B(a,b,zone,train,talents,quest,upgrade,dungeon): return dict(min=a,max=b,zone=zone,train=train,talents=talents,quest=quest,upgrade=upgrade,dungeon=dungeon)
EXP=ROOT+'/build/exports/druid.json'
raw=open(EXP,'rb').read();X=json.loads(raw)
SHA=hashlib.sha256(raw).hexdigest()
# ---------- sources ----------
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-23-2026'
DD='https://news.blizzard.com/en-us/article/24301515/world-of-warcraft-forever-class-deep-dives-hunter-and-druid'
SKYB='https://news.blizzard.com/en-us/article/24302071/wow-forever-meet-the-new-skyborne'
HERO='https://news.blizzard.com/en-us/article/24304075/create-the-hero-you-want-to-be-in-world-of-warcraft-forever'
CAMP='https://news.blizzard.com/en-us/article/24301516/gather-around-the-campfire-in-world-of-warcraft-forever'
TFX='https://talentsforever.com/export/druid.json'
TFL='https://talentsforever.com/druid/leveling'
TFB='https://talentsforever.com/druid/builds'
TFC='https://talentsforever.com/druid/changes'
ZK='https://zockify.com/wow-forever/guides/druid-leveling/'
HP='https://hearthproof.com/forever/druid/'
FW='https://www.foreverwisp.com/guides/wow-forever-alliance-skyborne-leveling-guide'
RTP='https://wowf.road-to.pro/leveling/alliance-1-20/'
HACK='https://hackverso.com/en/wowforever/leveling/'
WT='https://www.warcrafttavern.com/forever/guides/druid-class-quests/'
IV='https://www.icy-veins.com/wow-forever/druid-class-quests'
WFC='https://wowforeverclasses.com/druid/quests/'
WHB='https://wowhandbook.com/classes/druid/'
PODS='https://us.forums.blizzard.com/en/wow/t/podcast-8-summary/2422612'
WCD='https://wowcamp.fun/en/news/digest-2026-11-22/'
WFAH='https://wowfah.com/guides/wow-forever-auction-house-changes'
WFAHP='https://wowfah.com/us/normal/alliance'
RAID='https://news.blizzard.com/en-us/article/24303009/world-of-warcraft-forever-raid-overviewlocations-raid-sizes-and-attunement'
VFORUM='https://us.forums.blizzard.com/en/wow/t/judgement-crits-dont-trigger-vengeance/2417686'
WEEKLY='https://news.blizzard.com/en-us/article/24317681/wow-forever-class-design-echoes-of-the-worldcore-and-more-in-wow-weekly'

# ---------- talent trees, abilities, icons ----------
names=['Balance','Feral Combat','Restoration']
allt=[x['name'] for x in X['talents']['trees']]
DATA['TREES']['dru']={'cls':'druid','generated':X['generated'],'source':X['talents'].get('source',''),'trees':[]}
for tn in names:
  t=[x for x in X['talents']['trees'] if x['name']==tn][0]
  DATA['TREES']['dru']['trees'].append({'name':tn,'urlIndex':allt.index(tn),'talents':[{'n':x['name'],'r':x['row'],'c':x['col'],'max':x['max'],'req':x.get('req'),'desc':x['desc'],'st':(x.get('classic') or {}).get('status','')} for x in t['talents']]})
  for x in t['talents']: DATA['TICON']['dru|'+tn+':'+x['name']]=x['icon']
ABIL=DATA['ABIL'];added=[]
for k,v in X['spell_desc'].items():
  _,name,rank=k.split('|')
  if not v.get('d'):continue
  m=re.search(r'(\d+)',rank or '');r=int(m.group(1)) if m else 0
  if name in ABIL and ABIL[name]['cls']!='dru':continue   # first class wins; shared names keep their old owner
  if name not in ABIL or r<ABIL[name]['rk']:
    ABIL[name]={'rk':r,'d':v['d'],'lv':v.get('lv',''),'cls':'dru','l':' · '.join(' '.join(p for p in x if p) for x in v.get('l',[]))};added.append(name)
for n,ic in X['spellbook']['icons'].items():
  if n in ABIL and ABIL[n]['cls']=='dru':DATA['AICON'].setdefault(n,ic)
SKYR=[r for r in X['racials']['Alliance'] if r['race']=='Skyborne (High Order)'][0]
for a in SKYR['abilities']:
  ABIL[a[0]]={'rk':0,'d':a[1],'lv':'','cls':'race','l':'Skyborne (High Order) racial'};DATA['AICON'][a[0]]=a[2]
DATA['AICON']['__class_dru']='classicon_druid' if os.path.exists(ROOT+'/assets/icons/classicon_druid.jpg') else 'class_druid'
need=set(DATA['TICON'][k] for k in DATA['TICON'] if k.startswith('dru|'))|set(DATA['AICON'][k] for k in DATA['AICON'])
for n in need:
  if n not in DATA['IMG']:
    p=ROOT+f'/assets/icons/{n}.jpg'
    if os.path.exists(p):DATA['IMG'][n]='data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
    else:print('missing icon',n)
for k,f in [('Balance','283'),('Feral Combat','281'),('Restoration','282')]:
  DATA['BG'][k]='data:image/jpeg;base64,'+base64.b64encode(open(ROOT+f'/assets/bg/{f}.jpg','rb').read()).decode()

# ---------- route (Feral A talents in the table) ----------
DRU=[B(1,5,'Zephras Isle: Thendal Grove, then Shen\u2019dar Village (set your hearthstone)','1: Healing Touch, Mark of the Wild, Wrath. 4: Moonfire, Rejuvenation','None yet; talents start at 10','None until 10',NC,'None'),
B(6,9,'Zephras Isle: Shen\u2019dar, Falaath, then Valanaar','6: Thorns. 8: Entangling Roots (works indoors now)','None yet','None',NC,'None'),
B(10,12,'Zephras Isle: Valanaar council, Windfield Orchard, Shadowgale Forest, Shrine of Akir. Then the skycutter to Dalaran and the Skyborne portal to Stormwind','10: Demoralizing Roar, Nature\u2019s Grasp (trained now). 12: Enrage, Regrowth, Revive','10\u201312: Ferocity 3/5','The Great Ursera Spirit \u2192 Strength and Mercy (Bear Form, Growl, Maul) on Zephras Isle. Child of Nature \u2192 Moonglade from Stormwind (Teleport: Moonglade)',NC,'None yet'),
B(13,15,'Westfall (Sentinel Hill) or Loch Modan (Thelsamar)','14: Bash','13\u201314: Ferocity 5/5. 15: Feral Instinct 1/3','Lessons Anew \u2192 Power over Poison at 14 (Cure Poison)',NC,'Hall of Thanes 13\u201318'),
B(16,19,'Darkshore (Auberdine), by the new Stormwind\u2013Auberdine boat; Redridge at 19','16: Swipe. 18: Faerie Fire (free in forms), Hibernate','16\u201317: Feral Instinct 3/3. 18\u201319: Feral Swiftness 2/2','A Lesson to Learn \u2192 Trial of the Sea Lion at 16 (Aquatic Form)',NC,'The Deadmines (Westfall)'),
B(20,23,'Ashenvale (Maestra\u2019s Post, Astranaar); Redridge, Duskwood','20: Omen of Clarity (passive), Rebirth, Starfire. Cat Form with Claw, Prowl, Rip, Shred (see Cat Form note). 22: Soothe Animal','20\u201321: Savage Fury 2/2. 22\u201323: Sharpened Claws 2/2','The Great Cat Spirit \u2192 The Great Windborne Cat Spirit \u2192 Back to Darnassus (Cat Form)',NC,'The Deadmines; Stormwind Stockade'),
B(24,27,'Wetlands, Duskwood','24: Ferocious Bite, Rake, Remove Curse. 26: Abolish Poison, Dash','24: Feral Charge. 25\u201326: Blood Frenzy 2/2. 27: Predatory Strikes 1/3','None',NC,'Excavation Site 24\u201329'),
B(28,31,'Wetlands, Hillsbrad and Alterac','28: Challenging Roar, Cower. 30: Tranquility, Travel Form','28\u201329: Predatory Strikes 3/3. 30: Lacerate. 31: Predatory Discipline','None',NC,'City of Dalaran 28\u201333'),
B(32,35,NC,'32: Poised (new passive), Ravage, Track Humanoids','32: Leader of the Pack. 33\u201334: Natural Instinct 2/2. 35: Rend and Tear 1/5','None',NC,NC),
B(36,40,'Riverglades from the mid-30s','36: Frenzied Regeneration, Pounce. 40: Dire Bear Form, Feline Grace, Hurricane (no cooldown), Innervate','36\u201339: Rend and Tear 5/5. 40: Primal Bite','None',NC,'The Drowned City 35\u201340'),
B(41,45,'Riverglades to the mid-40s','44: Barkskin (works in forms)','41: Shifting Power. 42\u201345: Heart of the Wild 4/5','None',NC,'Krol\u2019dok Stronghold 40\u201345'),
B(46,50,NC,'50: Gift of the Wild','46: Heart of the Wild 5/5. 47\u201349: Naturalist 3/5. 50: Genesis 1/5','Sunken Temple chain starts at 50 (Torwa Pathfinder; group content)',NC,'Alcaz Prison 48\u201353'),
B(51,55,NC,NC,'51\u201354: Genesis 5/5. 55: Naturalist 4/5','None',NC,'Blackmaw Hold 55\u201360'),
B(56,60,'Mount Hyjal at 60',NC,'56: Naturalist 5/5. 57\u201358: Nature\u2019s Majesty 2/2. 59\u201360: Nature\u2019s Reach 2/2','None',NC,'Shaper\u2019s Terrace 58\u201360')]
DATA['DRU']=DRU
DATA['MS']['dru']=[[10,'Bear Form (class quest on Zephras Isle); Teleport: Moonglade'],[12,'Revive, Regrowth, Enrage'],[14,'Cure Poison (class quest)'],[16,'Aquatic Form (class quest), Swipe'],[20,'Cat Form (class quest), Omen of Clarity, Starfire'],[24,'Rake, Ferocious Bite; Feral Charge talent'],[30,'Travel Form, Tranquility; Lacerate talent'],[32,'Ravage and Poised'],[36,'Frenzied Regeneration, Pounce'],[40,'Dire Bear Form, Innervate, Hurricane; riding from Genn Fairweather on Zephras Isle; dual specialization'],[44,'Barkskin'],[60,'Level 60']]
DATA['QS']['dru']=[['10','The Great Ursera Spirit, then Strength and Mercy','Lotheluum Starbreeze, the druid trainer in Valanaar (Zephras Isle), sends you to Urs\u2019endris on the eastern islet; defeat Ur\u2019endra in the Shen\u2019dar Highlands cave. Teaches Bear Form, Growl and Maul (guides)'],
 ['12','Child of Nature, then Moonglade','From Archmage Ansirem Runeweaver in Dalaran (next to the Skyborne portal) to Sheldras Moontree, the druid trainer in Stormwind, who offers Moonglade (Teleport: Moonglade) (guides)'],
 ['14','Lessons Anew, then Power over Poison','Darnassus druid trainer \u2192 Moonglade \u2192 Darkshore; teaches Cure Poison. Blizzard\u2019s beta notes (build 70170) opened it to High Order Skyborne'],
 ['16','A Lesson to Learn \u2192 Trial of the Lake \u2192 Trial of the Sea Lion','Darnassus \u2192 Moonglade (Shrine of Remulos); the two pendant halves are in northern Darkshore and off the Westfall coast. Teaches Aquatic Form (guides)'],
 ['20','The Great Cat Spirit \u2192 The Great Windborne Cat Spirit \u2192 Back to Darnassus','Mathrengyl Bearwalker in Darnassus \u2192 Dendrite Starblaze in Moonglade \u2192 the Avatar of Saeyleenan; three relics in Stormrage Barrow. Teaches Cat Form (guides; Talents Forever lists Cat Form as a trainer spell)'],
 ['50','Torwa Pathfinder chain (Sunken Temple)','Group content; optional']]
DATA['ROT']['dru']={'single':[
 [{'t':'Before the pull','d':'Mark of the Wild and Thorns'},{'t':'Open (1\u20139)','d':'Wrath (cheap now), then Moonfire; Entangling Roots holds an add (works indoors)'},{'t':'From 10','d':'Wrath, Moonfire, then Bear Form: Maul with spare Rage, Demoralizing Roar on hard mobs, Enrage (12) for Rage'},{'t':'From 18','d':'Faerie Fire costs nothing in forms: pull with it while staying in Bear'}],
 [{'t':'Open','d':'Cat Form, Prowl, then Shred from behind (Claw from the front); Ravage from 32'},{'t':'Build','d':'Claw or Shred to 4\u20135 combo points; spend Clearcasting (Omen of Clarity) on Shred if you are behind, else Claw'},{'t':'Finish','d':'Rake (24) and Rip on fights of 12+ seconds; Ferocious Bite (24) to finish'},{'t':'Feral Charge (24)','d':'Closes the gap in either form; puts you in combat at once (Blizzard, Nov 9)'}],
 [{'t':'Open','d':'Prowl \u2192 Pounce (36) or Ravage; keep Rake and Rip up when the mob lives long enough'},{'t':'Energy','d':'Shifting Power (41) when Energy runs low; Predatory Discipline keeps Bite\u2019s extra Energy'},{'t':'Big pull','d':'Dire Bear Form (40), Primal Bite (40), Lacerate; Barkskin (44) works in forms'}]],
 'pack':[
 [{'t':'Two mobs','d':'Entangling Roots or Nature\u2019s Grasp on one, kill the other'},{'t':'From 16','d':'Bear Form: Swipe (several targets), Demoralizing Roar, Maul'}],
 [{'t':'Two or more','d':'Shift to Bear: Swipe, Demoralizing Roar, Lacerate (talent at 30); Challenging Roar (28) if things go wrong'},{'t':'Control','d':'Bash (14) or Feral Charge to interrupt a caster'}],
 [{'t':'Packs','d':'Dire Bear Form: Swipe, Lacerate, Demoralizing Roar; Frenzied Regeneration (36) heals 100% of max health over its duration (Blizzard)'},{'t':'Escape','d':'Dash in Cat, Travel Form (30) outdoors'}]],
 'emerg':['Bear Form, then Frenzied Regeneration (36)','Barkskin (44): works while shapeshifted','Shift out: Rejuvenation, Regrowth, Healing Touch; Omen of Clarity procs make the next one free','Entangling Roots or Nature\u2019s Grasp, then step away and heal','Potions work in forms (Blizzard)','Walk on Air (racial): glide off a ledge to break away']}
DATA['ROT']['druBal']={'single':[
 [{'t':'Before the pull','d':'Mark of the Wild and Thorns'},{'t':'Fight','d':'Wrath (cheap now) into Moonfire; Wrath again until it dies'},{'t':'Keep range','d':'Entangling Roots (indoors too) or Nature\u2019s Grasp, step back, keep casting'}],
 [{'t':'Open','d':'Starfire (20), then Moonfire and Insect Swarm (25)'},{'t':'Fill','d':'Wrath; with Eclipse (32) each Wrath shortens your next Starfire (up to four charges)'},{'t':'Free casts','d':'Clearcasting: Wrath does not consume it, so spend it on Starfire'}],
 [{'t':'Moonkin Form (45)','d':'Stay in it for damage and armor'},{'t':'Fight','d':'Starfire opener, Moonfire, Insect Swarm, Wrath to build Eclipse charges, Starfire to spend them'},{'t':'Mana','d':'Innervate (40) when low'}]],
 'pack':[
 [{'t':'Two mobs','d':'Root one, kill the other with Wrath and Moonfire'}],
 [{'t':'Two or more','d':'Moonfire and Insect Swarm on each, root the closest; Bear Form if they reach you'}],
 [{'t':'Packs','d':'Hurricane (40, no cooldown now) from range; Entangling Roots first'}]],
 'emerg':['Barkskin (44): works while shapeshifted','Bear Form to soak, then heal out of form','Rejuvenation, Regrowth, Healing Touch','Innervate (40) for mana','Potions work in forms (Blizzard)','Walk on Air (racial): glide off a ledge to break away']}
DATA['SOLO']['dru']={'down':['Read Leyline (racial): +50% health and mana regeneration for 15 sec; at a Ley Line it also gives Attuned for 1 hour, which doubles the bonus. Not while Innervate is active','Heal in caster form between pulls; Bear attacks use Rage, so your mana refills while you tank','Cooked Forever food gives 5% more kill XP while Well Fed (15 min)','Camp objects can only be placed in caster form (guide)'],
 'skip':['Sunken Temple quest chain (50) needs a group','All dungeons are optional','Aquatic Form chain is long: start it at 16 and finish when Darkshore or Westfall is on your way'],
 'gold':'Class training from 1 to 60 costs 206\u2013207g in total (Blizzard). Skyborne buy riding from Genn Fairweather on Zephras Isle; Blizzard fixed the Honored 10% discount there on Nov 19.'}
RK='Skyborne (High Order)'
DATA['RACE']['dru']=RK;DATA['SCOPE']['dru']=['shared','druid','skyborne']
DATA['RACIALS'][RK]=['Walk on Air: instant, 1.5 min cooldown; glide for 10 sec while steering','Read Leyline: 0.5 sec cast, 2 min cooldown; +50% health and mana regeneration for 15 sec, and Attuned for 1 hour at a Ley Line (bonus becomes 100%; lasts through death, ends when you enter a raid)','Elemental Insight: +5% damage against Elementals','Wind Blessed: +2% spell, melee and ranged haste (Talents Forever export; Blizzard\u2019s preview said 1%)','Two-Handed Maces known from level 1 (guide, beta play test)','Racials work in Bear, Cat and other forms (Blizzard)']
DATA['SKY']=dict(scope='skyborne',title='Your race: High Order Skyborne (\u201csky elf\u201d)',
 facts=[['Who','The Skyborne (shen\u2019dorei) are WoW Forever\u2019s new race. The High Order side is Alliance; the Windshaper side is Horde. Both can be Druids. You are Alliance like your other characters, so this page uses High Order.','Blizzard',SKYB],
  ['Start','Zephras Isle, levels 1\u201312: Thendal Grove, Shen\u2019dar Village, Valanaar. Then the skycutter to Dalaran and the Skyborne portal to Stormwind.','Blizzard',SKYB],
  ['Druid forms','Blizzard says Skyborne Druids get forms made for the race. Guides describe bird-like bear, cat and travel forms from the beta.','Blizzard',HERO],
  ['Bear Form quest','Your Bear Form quest is on Zephras Isle: The Great Ursera Spirit, then Strength and Mercy. Guides agree; Blizzard has no class quest list.','Guides',WT],
  ['Druid trainer','Lotheluum Starbreeze in Valanaar (Zephras Isle); Blizzard fixed her Druid training on Nov 5.','Blizzard',HF],
  ['Racials','Walk on Air, Read Leyline, Elemental Insight and Wind Blessed (High Order). They work in forms. Only these racials are shown for this character.','Export',TFX],
  ['After 12','Blizzard has not published a High Order route past the island. Guides send you to Westfall or Loch Modan, then Darkshore by the Stormwind\u2013Auberdine boat, Redridge, and Ashenvale at 20.','Guides',FW]],
 srcs=[['Meet the New Skyborne','Blizzard',SKYB],['Create the hero you want to be','Blizzard',HERO],['Hunter and Druid deep dive','Blizzard',DD],['Skyborne racials (export)','Talents Forever',TFX],['Alliance Skyborne leveling 1\u201320 (Nov 5)','ForeverWisp',FW],['Alliance leveling 1\u201320 (Nov 16)','Road To Pro',RTP],['Druid class quests','Warcraft Tavern',WT],['Druid class quests (Nov 16)','Icy Veins',IV],['Druid guide (v3.32, Nov 16)','Hearthproof',HP]])
# ---------- professions ----------
DATA['PATHS']['dru']={'class':{'pair':'Skinning + Leatherworking','why':['Leather is your armor type: Brawler\u2019s pieces for Cat and Defender\u2019s for Bear (guide).','Skinning comes free off the beasts you kill anyway and feeds Leatherworking.','Camp objects: Camp Chair (Skinning 20) gives +2% crit; Camp Tent (Leatherworking 20) tops rested experience up to 5% of a level (Blizzard).','Only one camp object per player, and only in caster form.'],
  'milestones':[['Skill 1 (Cooking)','Basic Campfire: holds up to 3 camp features'],['Skill 20','Camp Chair (Skinning) and Camp Tent (Leatherworking)'],['Leatherworking 150, 225, 300','One Legacy point each']],
  'benefits':[['Camp Chair: +2% crit with spells and attacks; does not stack with Moonkin Aura',CAMP],['Camp Tent: rested experience up to 5% of a level',CAMP],['Brawler\u2019s (cat) and Defender\u2019s (bear) leather patterns',HP]],
  'alt':'If you heal or play Balance: Herbalism + Alchemy. Potions work in forms (Blizzard), but the Mana Well and the Incense Candle overlap other buffs.',
  'unconf':['Which Leatherworking pieces beat quest rewards at each level','Trainer level requirements for Expert and Artisan'],'scope':'druid'},
 'gold':{'pair':'Herbalism + Skinning','why':['Two gathering skills: everything you pick or skin sells.','Travel Form (30) gets you between herbs faster outdoors.','Low potions sell near vendor price, so sell the herbs rather than brewing (wowfah prices, Nov 21).'],
  'milestones':[['Skill 20','Incense Candle (Herbalism) and Camp Chair (Skinning)'],['Herbalism 140','Greenhouse (blueprint): grows herbs from seeds']],
  'benefits':[['Incense Candle: +2\u201325 Intellect for you and nearby players; does not stack with Arcane Intellect',CAMP],['Camp Chair: +2% crit',CAMP]],
  'alt':'Gold per hour: not yet confirmed for Forever.','unconf':['Herb and leather prices on your realm','Seed Hybridizer values after the Nov 19 re-enable'],'scope':'druid'}}
# ---------- builds ----------
def order(seqs,src,note,url):
  out=[];lv=10
  for n,k in seqs:
    for _ in range(k):out.append({'lv':lv,'t':n,'src':src,'note':note,'source':url});lv+=1
  assert lv==61,lv
  return out
FA=[('Feral Combat:Ferocity',5),('Feral Combat:Feral Instinct',3),('Feral Combat:Feral Swiftness',2),('Feral Combat:Savage Fury',2),('Feral Combat:Sharpened Claws',2),('Feral Combat:Feral Charge',1),('Feral Combat:Blood Frenzy',2),('Feral Combat:Predatory Strikes',3),('Feral Combat:Lacerate',1),('Feral Combat:Predatory Discipline',1),('Feral Combat:Leader of the Pack',1),('Feral Combat:Natural Instinct',2),('Feral Combat:Rend and Tear',5),('Feral Combat:Primal Bite',1),('Feral Combat:Shifting Power',1),('Restoration:Heart of the Wild',5),('Restoration:Naturalist',3),('Balance:Genesis',5),('Restoration:Naturalist',2),("Balance:Nature's Majesty",2),("Balance:Nature's Reach",2)]
BA=[('Balance:Improved Wrath',5),('Balance:Moonglow',3),('Balance:Improved Moonfire',2),("Balance:Nature's Majesty",2),("Balance:Nature's Reach",2),("Balance:Nature's Splendor",1),('Balance:Insect Swarm',1),('Balance:Vengeance',5),("Balance:Nature's Grace",1),('Balance:Eclipse',3),('Balance:Moonfury',5),('Balance:Improved Starfire',5),('Balance:Moonkin Form',1),("Restoration:Nature's Focus",5),('Restoration:Naturalist',5),('Restoration:Reflection',3),('Restoration:Subtlety',2)]
keys={tr['name']+':'+t['n'] for tr in DATA['TREES']['dru']['trees'] for t in tr['talents']}
for n,_ in FA:assert n in keys,n  # v15: BA names predate Blizzard's Nov 25 Balance rework; data15.py replaces the Balance build
NF='Talents Forever\u2019s most-used Feral leveling order (41% of 153,705 leveling orders, counted Nov 5). Zockify and Azeroth Trail list the same 9/32/10 endpoint.'
NB='Talents Forever\u2019s most-used Balance leveling order (33.8% of leveling orders, counted Nov 5).'
DATA['DRUBUILDS']=[
 dict(id='druA',name='Feral Cat (default)',short='Feral Cat',split='9/32/10',rank='#1',rot='dru',url='https://talentsforever.com/druid/60/050022-50230002123112125011-055-12',url30='https://talentsforever.com/druid/30/-50230002123102--12',
  blurb='Cat for single mobs, Bear for packs, heal between pulls. The most-used leveling build on Talents Forever; every guide checked recommends Feral for solo leveling.',order=order(FA,'tf',NF,TFL)),
 dict(id='druB',name='Balance caster',short='Balance',split='36/0/15',rank='#2',rot='druBal',url='https://talentsforever.com/druid/60/5032220115501351--505302-12',url30='https://talentsforever.com/druid/30/5032220115---12',
  blurb='Ranged Wrath and Starfire with roots to keep mobs away, Moonkin Form at 45. Second most-used leveling order; slower early, comfortable later.',order=order(BA,'tf',NB,TFL))]
DATA['DWHY']={'rank':[['#1 Feral Cat','Kill speed 4, downtime 4, safety 4, gear dependence 3, ease 4 = 19'],['#2 Balance','Kill speed 3, downtime 3, safety 4, gear dependence 4, ease 4 = 18']],
 'text':['Feral wins on kill speed and downtime: Cat damage uses your weapon\u2019s DPS and Energy, so you rarely drink (Blizzard deep dive), and Bear Form is there for bad pulls.','Balance is the comfortable alternative: Wrath is cheap now and roots work indoors. Its share is 33.8% of Talents Forever leveling orders against 41% for Feral.','Scores are my own judgement from the sources, not measured. No timed comparison of Druid leveling builds exists yet.'],
 'srcs':[['Druid leveling orders (counted Nov 5)','Talents Forever',TFL],['Druid builds (Nov 24)','Talents Forever',TFB],['Druid leveling guide','Zockify',ZK],['Druid guide (v3.32, Nov 16)','Hearthproof',HP],['Hunter and Druid deep dive','Blizzard',DD]]}
# ---------- stats ----------
DATA['STATS']['dru']={'checked':'2026-11-24, 11:30 AM PST','rules':[['In Bear, Cat and Dire Bear Form your melee damage uses your equipped weapon\u2019s DPS, so a better weapon is a direct upgrade.','Blizzard',DD],['Potions, weapon enchants, procs and racials all work in forms.','Blizzard',DD],['Hit and critical strike are each one stat for spells, melee and ranged attacks.','Blizzard','https://news.blizzard.com/en-us/article/24303313/world-of-warcraft-forever-deep-dive-panel-recap'],['A weapon\u2019s melee DPS does not raise your spell damage: Balance wants spell power on the staff.','Guides',ZK]],
 'conv':[['Strength','2 attack power per point in Cat and Bear (guide conversions)','Guides',HP],['Agility','Attack power in Cat Form (the Cat Form tooltip adds Agility to attack power), plus crit and armor','Export',TFX],['Intellect','Mana pool; Balance and healing','Guides',ZK],['Spirit','Mana regeneration between fights','Guides',ZK],['Haste','Wind Blessed (racial) gives +2% everything','Export',TFX]],
 'race':[['Wind Blessed (Skyborne)','+2% haste for spells, melee and ranged (Blizzard\u2019s preview said 1%; the export wins)','Export',TFX],['Elemental Insight (Skyborne)','+5% damage against Elementals; situational','Export',TFX],['Heart of the Wild (Feral A at 42\u201346)','Raises Strength in Cat Form (export text)','Export',TFX]],
 'builds':{'druA':{'diff':'Default. Cat damage scales with weapon DPS, Strength and Agility.','phases':[
   {'lo':10,'hi':19,'label':'Levels 10\u201319 (caster and Bear)','order':[['Weapon DPS','Bear damage uses it directly (Blizzard).','Blizzard'],['Strength, then Stamina','Bear attack power and survival.','Guides'],['Intellect','Enough mana to heal between pulls; spell power on a staff helps Wrath before 20 (guide, beta).','Guides']]},
   {'lo':20,'hi':39,'label':'Levels 20\u201339 (Cat)','order':[['Weapon DPS','Still first; weapon speed does not change your form\u2019s attack timer, so a slow weapon is not automatically better.','Guides'],['Strength \u2248 Agility','Hearthproof ranks Strength above Agility for Cat; wowhandbook and others put Agility first.','Split'],['Stamina','Comfort on bad pulls.','Guides'],['Hit and crit when offered','Crits give extra combo points through Blood Frenzy (talent).','Export']]},
   {'lo':40,'hi':60,'label':'Levels 40\u201360 (Cat, Dire Bear)','order':[['Weapon DPS','Same reason.','Blizzard'],['Strength \u2248 Agility','Heart of the Wild (42\u201346) boosts Cat Strength.','Split'],['Hit and crit','More appears on gear late.','Guides'],['Stamina','Dire Bear tanking on big pulls.','Inference']]}]},
  'druB':{'diff':'Balance. Spell power first, then Intellect.','phases':[
   {'lo':10,'hi':39,'label':'Levels 10\u201339','order':[['Spell power','Wrath, Moonfire and Starfire scale with it.','Guides'],['Intellect','Bigger mana pool, fewer drinks.','Guides'],['Spirit','Mana back between fights.','Guides'],['Stamina','Survival.','Inference']]},
   {'lo':40,'hi':60,'label':'Levels 40\u201360 (Moonkin)','order':[['Spell power','Same reason.','Guides'],['Hit and crit','wowhandbook ranks Hit first at 60; for leveling, guides keep spell power first.','Split'],['Intellect','Mana.','Guides']]}]}},
 'n60':[['wowhandbook (Feral at 60): Crit > Agility > Strength > Hit. A level-60 list, not leveling advice.','Guides',WHB],['wowhandbook (Balance at 60): Hit > Crit > Spell power.','Guides',WHB],['Hearthproof (Cat, leveling): weapon DPS > Strength > Agility > Stamina; (Bear): weapon DPS > Stamina > Agility > Strength.','Guides',HP]],
 'unconf':[['Whether Druids can train polearms (one guide says from level 20).',ZK],['Exact Agility per 1% crit.',WHB],['Strength versus Agility for Cat: guides disagree.',HP]]}
DATA['STAT_SRC']['dru']=[['Hunter and Druid deep dive (forms use weapon DPS)','Blizzard',DD],['Druid talent export (Nov 13)','Talents Forever',TFX],['Druid leveling guide (client 1.60.1.71037)','Zockify',ZK],['Druid guide v3.32 (Nov 16)','Hearthproof',HP],['Druid stats','wowhandbook',WHB]]
DATA['WEAPONS']['dru']={'path':[[11,'Heavy Copper Maul','Two-hand mace','Blacksmithing or the Auction House',ZK],[15,'Segmented Spider Leg','Two-hander','Ruins of Lordaeron (Tirisfal, Horde territory)',ZK],[18,"Smite's Mighty Hammer",'Two-hand mace 3.50 \u00b7 19.7 DPS \u00b7 +11 Strength, +4 Agility','Mr. Smite, The Deadmines',ZK],[23,"Graverobber's Shovel",'Two-hander','Stormwind Stockade',ZK],[29,'Manual Crowd Pummeler','Two-hand mace','Gnomeregan',ZK],[31,'Heavehammer','Two-hand mace','Excavation Site quest (Wetlands)',ZK],[31,"Loksey's Training Stick",'Staff','Scarlet Monastery',ZK],[39,"Mograine's Might",'Two-hand mace','Scarlet Monastery',ZK],[42,"Grimlok's Charge",'Polearm (needs polearm skill: unconfirmed)','Uldaman',ZK],[45,"The Chief's Enforcer",'Two-hander','Zul\u2019Farrak',ZK],[49,"Princess Theradras' Scepter",'Two-hand mace','Maraudon',ZK],[50,'Thorium Greatmace','Two-hand mace','Blacksmithing',ZK],[58,'Hammer of the Titans','Two-hand mace','Blacksmithing',ZK]],
 'staves':[[13,'Golemheart Stave','Hall of Thanes',ZK],[14,'Oakthrush Staff','Darkshore quest',ZK],[17,'Emberstone Staff','The Deadmines',ZK],[24,'Rod of the Sleepwalker','Blackfathom Deeps',ZK],[25,'Glimmering Staff','Enchanting 140 (bind on pickup)',ZK],[28,'Spine of the Devourer','City of Dalaran',ZK],[34,'Illusionary Rod','Scarlet Monastery',ZK],[42,'Greatstaff of the Necrokhans','Desolace quest',ZK],[45,'Radiant Staff','Enchanting 220 (bind on pickup)',ZK]],
 'notes':['Feral: two-hand maces, staves and polearms. Skyborne know Two-Handed Maces from level 1 (guide, beta play test).','Weapon speed does not change your form\u2019s attack timer: compare DPS, then Strength and Agility.','Balance: compare spell power; melee DPS does nothing for spells.'],
 'srcs':[['Druid weapon progression','Zockify',ZK],['Druid guide (weapon skills)','Hearthproof',HP]]}
# ---------- Legacy (Druid picks) and level 25 ----------
DATA['LEGACY_DRU']=dict(scope='druid',rec=['Adventure:Well Rested']*5+['Adventure:Talented']*5+['Adventure:Field Guide']*3+['Adventure:Frequent Flier']+['Adventure:Thrill of Adventure']*2,
 picks=[dict(pts='1\u20135',perk='Well Rested 1\u21925',why='You level slowly across three characters, so each one often sits at the rested-XP cap. More cap and faster refill means more double-XP kills. It is also the step before Talented.',tag='Inference',url='https://www.wowhead.com/forever/guide/legacy-system-overview'),
  dict(pts='6\u201310',perk='Talented 1\u21925',why='Moves each talent point one level earlier: Feral Cat reaches Feral Charge, Blood Frenzy and Predatory Strikes sooner.',tag='Guides',url='https://www.wowhead.com/forever/guide/legacy-system-overview'),
  dict(pts='11\u201314',perk='Field Guide 1\u21923, then Frequent Flier',why='Cheaper, faster flights. You will fly a lot between Stormwind, Darnassus and Moonglade for class quests.',tag='Export',url='https://talentsforever.com/legacy'),
  dict(pts='15\u201316',perk='Thrill of Adventure 1\u21922',why='2% health and mana back after kills outdoors. Hearthproof puts it first for a Druid (beta); take it first if you will not earn more points soon.',tag='Guides',url=HP)])
DATA['LEGACY_DRU']['what']=[DATA['LEGACY']['what'][0],['Your points','Taking this Druid to 25, 45 and 60 adds one point each to the same account pool as your other characters, and so do 150, 225 and 300 in a crafting profession (not Herbalism, Mining or Skinning). Enter your account total below; the panel shows it in game (Y).','Blizzard',DATA['LEGACY']['what'][1][3]],DATA['LEGACY']['what'][2],DATA['LEGACY']['what'][3]]
DATA['LEGACY_DRU']['skip']='Not in the plan: Reagent Economy, High Alert and Field Medicine (narrow), For Great Honor and Diplomat (later goals), and Professions perks unless you are leveling a profession (then Working Overtime). No Blizzard Legacy changes were found Nov 19\u201324; podcast summaries say respecs stay expensive on purpose.'
DATA['LEGACY_DRU']['srcs']=DATA['LEGACY']['srcs'][:4]+[['Druid guide (v3.32, Nov 16)','Hearthproof',HP]]
DATA['LV25_DRU']=dict(scope='druid',checked='2026-11-24, 11:30 AM PST',intro='At 25 you have 16 talent points. On Feral Cat they sit like this.',
 next=[['26','Blood Frenzy 2/2','Crits add an extra combo point more often.'],['27\u201329','Predatory Strikes 3/3','More attack power in forms.'],['30','Lacerate','Bear bleed for packs (Travel Form also arrives at 30).']])
# ---------- audit ----------
DATA['AUDIT']['druid']=dict(generated=X['generated'],sha256=SHA,retrieved='2026-11-24',url=TFX)
for c in ['paladin','warrior']:
  DATA['AUDIT'][c].update(prev_retrieved=DATA['AUDIT'][c]['retrieved'],retrieved='2026-11-24')
# Druid term on the Paladin page (v6 text) reworded so Druid names stay on the Druid page
_b=DATA['PATHS']['pal']['gold']['benefits'][0]
assert 'Moonkin Aura' in _b[0];_b[0]=_b[0].replace("doesn't stack with Moonkin Aura","doesn't stack with another class's group crit aura")
# ---------- news Nov 19–24 ----------
def A(scope,date,status,title,text,url,v=14):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
N14=[
 A('paladin','2026-11-19','Blizzard confirmed','Two-Handed Weapon Specialization now boosts all Holy damage','Blizzard: \u201cnow correctly increases all Holy Damage you deal while a two-handed weapon is equipped.\u201d Ret A takes it at 26\u201328. No numbers changed; no order change or respec needed.',HF),
 A('paladin','2026-11-16','Player forum, single report, unconfirmed','Judgement crits may not trigger Vengeance','One forum report (Nov 15, 9 PM PST), no Blizzard reply as of Nov 24. Ret A takes Vengeance at 30\u201332. Test it yourself before changing anything.',VFORUM),
 A('paladin','2026-11-19','Community summary of a Blizzard podcast','Podcast: Protection \u201cfeels so good\u201d; more spell power gear for 15\u201340','From summaries of episode 8: designers are happy with Protection; more spell-power gear for levels 15\u201340 is planned, no date.',PODS),
 A('warrior','2026-11-23','Blizzard confirmed','Mortal Strike can no longer be used without the talent','It stays in the spellbook but only works with the talent point spent. Arms 2H takes Mortal Strike at 40, so the plan is unchanged.',HF),
 A('warrior','2026-11-19','Community summary of a Blizzard podcast','Podcast: Arms is \u201cmildly competitive\u201d, no change planned yet','From summaries: Aidan Moon has no Arms change ready and wants nothing hard to undo; Arms gets no extra mobility. Prot and Fury feedback is positive. No ranking change here.',PODS),
 A('druid','2026-11-23','Blizzard confirmed','Feralheart 4-piece fixed','\u201cNow correctly grants 4 Energy regeneration every 1 second for 5 seconds.\u201d A level-60 dungeon set.',HF),
 A('druid','2026-11-16','Blizzard confirmed','Genesis now boosts the Pounce bleed; Wild Growth ranks go on cooldown','Feral Cat takes Genesis at 50\u201354.',HF),
 A('druid','2026-11-13','Blizzard confirmed','Wild Growth: no casting on the move; healing coefficient 6.6% (was 3.3%)','Restoration only; not in either of your builds.',HF),
 A('druid','2026-11-11','Blizzard confirmed','Rend and Tear works on the Pounce bleed','Feral Cat takes Rend and Tear at 35\u201339.',HF),
 A('druid','2026-11-10','Blizzard confirmed','Omen of Clarity works again after a spec swap','Nature\u2019s Swiftness also makes Wild Growth instant now.',HF),
 A('druid','2026-11-09','Blizzard confirmed','Feral fixes: Natural Instinct, Feral Charge, Pounce','Natural Instinct now applies to Lacerate and Pounce; Feral Charge (Cat) puts you in combat right away; the Pounce stun shows on the target.',HF),
 A('druid','2026-11-06','Blizzard confirmed','Bloom heals; Bear Form, Ravage and Swiftmend tooltips corrected','Tooltip fixes only for Bear Form and Ravage; damage and health were already right.',HF),
 A('druid','2026-11-24','Talents Forever export','Druid talent export: generated Nov 13','Built from beta client 1.60.1.70755 plus server hotfixes of Nov 3 and 6. Blizzard\u2019s later Druid fixes (Nov 9\u201323) are listed here separately. SHA-256 '+SHA[:12]+'\u2026',TFX),
 A('skyborne','2026-11-19','Blizzard confirmed','Skyborne riding discount fixed','Honored reputation now gives the 10% discount on Apprentice and Journeyman Riding from Genn Fairweather on Zephras Isle.',HF),
 A('skyborne','2026-11-13','Blizzard confirmed','More cooking supplies in Valanaar','Nyalah Brightfire in Valanaar sells a wider range of cooking supplies.',HF),
 A('skyborne','2026-11-10','Blizzard confirmed','\u201cCamping 101: Herbalism\u201d completes in Shen\u2019dar Village','Instead of Valanaar.',HF),
 A('skyborne','2026-11-05','Blizzard confirmed','Lotheluum Starbreeze trains Druids on Zephras Isle','Fixed Nov 5; Zephras Isle trade vendors also sell apprentice profession bags now.',HF),
 A('shared','2026-11-20','Blizzard confirmed','Dungeons: 5 entries per hour (was 10)','Full leveling runs take longer than 12 minutes, so this only matters for short farm runs.',HF),
 A('shared','2026-11-19','Blizzard confirmed','Seed Hybridizer re-enabled','Values adjusted (not published), combining seeds can now fail, and Scarce Herb Seeds are no longer accepted.',HF),
 A('shared','2026-11-17','Blizzard confirmed (missed earlier)','Miners can track Spectral Iron Ore','Its spawn rate also went up. Added late: v12 missed it.',HF),
 A('shared','2026-11-20','Blizzard confirmed','Toron Rockhoof\u2019s forge and anvil work','Summit of Eternity, Mount Hyjal (56\u201360): usable for blacksmithing and smelting.',HF),
 A('shared','2026-11-19','Blizzard confirmed','Motes of Unstable Magic are soulbound','They can no longer be sold on the Auction House; spares sell to a vendor.',HF),
 A('shared','2026-11-23','Blizzard confirmed','Clam dishes are Stamina food now; Murloc Fin Soup buffed','Boiled Clams, Clam Chowder, Goblin Deviled Clams and other clam dishes now give their correct Well Fed bonus and are listed as \u201cStamina Food\u201d. Still fine for Cooking skill-ups.',HF),
 A('shared','2026-11-23','Blizzard confirmed','World buffs stay on when you change zones','They still drop when you enter a raid. Darkmoon Faire buffs and Fengus\u2019 Ferocity were giving double and are fixed. Some abilities caused too many weapon procs; fixed.',HF),
 A('shared','2026-11-23','Blizzard confirmed','Wetlands quests give Ironforge reputation; Uldaman loot; Riverglades escort','\u201cUncovering the Past\u201d and \u201cGleaning Our Future\u201d reward Ironforge reputation; \u201cFor Further Study\u201d has rewards. The Obsidian Sentinel (Uldaman) drops loot again. The Dunston Willis escort in Riverglades works. Filcher\u2019s Cowl has no level requirement.',HF),
 A('shared','2026-11-22','Community guide (digest)','Addons will lose layer data','WoW Camp\u2019s digest reports an upcoming hotfix that hides layer information from addons such as LayerSwap. Not in Blizzard\u2019s notes yet.',WCD),
 A('shared','2026-11-19','Community summary of a Blizzard podcast','Legacy respecs stay expensive; easier Trade Authority reputation planned','From summaries of episode 8. No dates. No Blizzard Legacy changes were found in the notes Nov 19\u201324.',PODS),
 A('shared','2026-11-24','Blizzard confirmed (re-checked)','Raids still open Dec 9','Re-read Nov 24: no change to the Dec 9 raid opening.',RAID)]
G14=[A('shared','2026-11-24','Community data (wowfah)','Auction deposit: 1 copper is live','wowfah\u2019s addon recorded the first deposits under 1 silver on Nov 18 and more than 400 postings paying exactly 1 copper by Nov 24. Blizzard\u2019s notes still have no entry for it. Measured deposit: 5%, 20% or 60% of vendor price by auction length.',WFAH),
 A('shared','2026-11-22','Community guide (digest), Blizzard action','Blackmaw Hold devotee farm: gains removed','Fixed Nov 16; Blizzard is removing farmed gold and suspending the worst abusers. A few runs are fine.',WCD),
 A('shared','2026-11-21','Community data (wowfah, US Normal Alliance, 8:25 AM PST)','Prices: ore and low potions sell near vendor value','Copper Ore 98c, Copper Bar 1s 08c, Peacebloom 1s 24c, Briarthorn 1s 15c, Swiftthistle 3s, Lesser Healing Potion 25c (vendor pays 25c). Sell herbs, drink the potions.',WFAHP)]
import re as _re
for x in N14+G14:
  s=x['title']+x['text']
  if x['scope']=='shared':assert not _re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras',s),x['title']
  if x['scope'] in('paladin','warrior'):assert not _re.search(r'Druid|Skyborne|Zephras|Feral|Balance',s),x['title']
  if x['scope'] in('druid','skyborne'):assert not _re.search(r'Paladin|Warrior|Human|Dwarf|Ret A|Arms',s),x['title']
DATA['NEWS']+=N14;DATA['GOLD']+=G14
DATA['COOK']['rules'].append(['Since Nov 23, clam dishes (Goblin Deviled Clams included) count as Stamina food, so they are not leveling food (Blizzard).','Blizzard',HF])
DATA['LOG']+= [[x['title']+' \u2014 '+x['text'],x['status'],x['url'],x['scope']] for x in N14+G14]
DATA['LOG'].append(['v14 \u2014 third character: High Order Skyborne Druid (Feral Cat and Balance builds, route, class quests, stats, weapons, professions, Legacy picks).','Added',TFL,'druid'])
DATA['SRC']+=[['Druid talent export (Nov 13)','Talents Forever',TFX,'druid'],['Druid leveling orders','Talents Forever',TFL,'druid'],['Druid changes','Talents Forever',TFC,'druid'],['Hunter and Druid deep dive','Blizzard',DD,'druid'],['Meet the New Skyborne','Blizzard',SKYB,'skyborne'],['Alliance Skyborne leveling 1\u201320','ForeverWisp',FW,'skyborne'],['Druid class quests','Warcraft Tavern',WT,'druid'],['Druid guide v3.32','Hearthproof',HP,'druid'],['Druid leveling','Zockify',ZK,'druid'],['Hotfixes (rolling, Nov 23)','Blizzard',HF,'shared'],['AH changes (Nov 24)','wowfah',WFAH,'shared'],['Week four digest (Nov 22)','WoW Camp',WCD,'shared']]
DATA['BOTH']='Mail gear and materials between your characters, and keep a shared bank list in each character\u2019s notes.'
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-11-24, 11:30 AM PST'
DATA['DATA_V']=14;DATA['NEW_LABEL']='New since Nov 19';DATA['NEW_LABELS']['14']='New since Nov 19'
# deny-list check: druid blocks must not mention the other characters
_d=json.dumps({k:DATA[k] for k in ['DRU','DRUBUILDS','DWHY','SKY','LEGACY_DRU','LV25_DRU']}|{'r':DATA['ROT']['dru'],'b':DATA['ROT']['druBal'],'s':DATA['STATS']['dru'],'w':DATA['WEAPONS']['dru'],'p':DATA['PATHS']['dru'],'q':DATA['QS']['dru'],'m':DATA['MS']['dru'],'o':DATA['SOLO']['dru'],'ra':DATA['RACIALS'][RK]},ensure_ascii=False)
for w in ['Paladin','Warrior','Human','Dwarf','Night Elf','Shadowmeld','Teldrassil','Gritroot','Ret A','Arms 2H']:assert not re.search(r'\b'+w+r'\b',_d),w
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v14 data ready: news',len(N14),'gold',len(G14),'abil added',len(added),'sha',SHA[:12])
