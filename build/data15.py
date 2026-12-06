# ======================= v15: Nov 24 (11:30 AM PST) – Nov 28 news =======================
# Run after data14.py. Main items: Blizzard's Nov 25 hotfixes (Balance Druid rework, Paladin Judgement/Exorcism fixes,
# Journeyman Riding from the Paladin charger quest), Talents Forever exports regenerated Nov 27, dated prices (ForeverDB, Nov 28).
import json,os,re,hashlib
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA=json.load(open(ROOT+'/build/data.json'))
# ---------- sources ----------
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-25-2026'
KBAL='https://us.forums.blizzard.com/en/wow/t/balance-druid-adjustments-november-25/2429007'
RAID='https://news.blizzard.com/en-us/article/24303009/world-of-warcraft-forever-raid-overviewlocations-raid-sizes-and-attunement'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'
VFORUM='https://us.forums.blizzard.com/en/wow/t/judgement-crits-dont-trigger-vengeance/2417686'
WHBAL='https://www.wowhead.com/forever/guide/classes/druid/balance/dps-leveling-tips'
WHRET='https://www.wowhead.com/forever/guide/classes/paladin/retribution/dps-leveling-tips'
WHSUN='https://www.wowhead.com/forever/news/players-reporting-that-sunder-armor-effects-dont-work-in-wow-forever-dungeons-383969'
WHCD='https://www.wowhead.com/forever/news/take-advantage-of-profession-cooldowns-for-goldmaking-in-wow-forever-383979'
TFB='https://talentsforever.com/druid/builds'
TFL='https://talentsforever.com/druid/leveling'
TFPC='https://talentsforever.com/paladin/changes'
DUALF='https://us.forums.blizzard.com/en/wow/t/balance-druids-with-dual-spec-did-not-get-talent-reset/2429849'
LAYERF='https://us.forums.blizzard.com/en/wow/t/finally-blizzard-getting-rid-of-layer-swap-and-layer-addons/2423386'
FDB='https://foreverdb.net/auction-house/us-normal-alliance/market'
FDBI='https://foreverdb.net/item/'
TFX={c:'https://talentsforever.com/export/'+c+'.json' for c in ['paladin','warrior','druid']}
OLD_SHA={'paladin':'ac9c7b46e48d6c55b339f0cde5a985bebaa8596c7b5cf0b5763e83cb12506375','warrior':'f81071661fe7e80c06ece932031467bd0a4b228db8e4f234a8d09d3450845841','druid':'02f277aa861e545c8d69c4842e4ea864fb0917b75ad6599d215df7336a9c30aa'}
SHA={c:hashlib.sha256(open(ROOT+f'/build/exports/{c}.json','rb').read()).hexdigest() for c in OLD_SHA}
GEN={c:json.load(open(ROOT+f'/build/exports/{c}.json'))['generated'] for c in OLD_SHA}
assert all(GEN[c]=='2026-11-27' for c in GEN),GEN

# ---------- correct v14 entries that the new exports would otherwise misstate ----------
for x in DATA['NEWS']:
  if x.get('v')==14 and x['title']=='Druid talent export: generated Nov 13':
    x['text']='Built from beta client 1.60.1.70755 plus server hotfixes of Nov 3 and 6. SHA-256 '+OLD_SHA['druid'][:12]+'\u2026 (replaced by the Nov 27 export).'
    x['arch']=True
for x in DATA['GOLD']:
  if x.get('v')==14 and x['title']=='Prices: ore and low potions sell near vendor value':x['arch']=True

# ---------- Druid: Balance build rebuilt for Blizzard's Nov 25 rework ----------
keys={tr['name']+':'+t['n'] for tr in DATA['TREES']['dru']['trees'] for t in tr['talents']}
for gone in ['Balance:Moonfury','Balance:Improved Wrath','Balance:Improved Moonfire']:assert gone not in keys,gone
mx={tr['name']+':'+t['n']:t['max'] for tr in DATA['TREES']['dru']['trees'] for t in tr['talents']}
assert mx['Balance:Improved Starfire']==2 and 'Balance:Dreamstate' in keys
WH="Wowhead\u2019s Balance leveling guide (updated Nov 26, after Blizzard\u2019s Nov 25 rework), point by point."
MINE="My choice for the 7 free points, from that guide\u2019s own suggestions for safety: Improved Entangling Roots (roots hit harder and break less), Overgrowth (roots hold 2 more targets), Improved Starfire (stun chance)."
SEQ=[('Balance:Starlight Wrath',5),('Balance:Moonglow',3),('Balance:Moon and Stars',2),("Balance:Nature's Majesty",2),("Balance:Nature's Splendor",1),("Balance:Nature's Reach",2),('Balance:Insect Swarm',1),('Balance:Vengeance',5),('Balance:Eclipse',3),("Balance:Nature's Grace",1),('Balance:Genesis',5),('Balance:Moonkin Form',1),("Restoration:Nature's Focus",5),('Restoration:Reflection',3),('Restoration:Naturalist',5)]
EXTRA=[('Balance:Improved Entangling Roots',3),('Balance:Overgrowth',2),('Balance:Improved Starfire',2)]
order=[];lv=10
for seq,src,note in [(SEQ,'cons',WH),(EXTRA,'mine',MINE)]:
  for n,k in seq:
    assert n in keys,n
    for _ in range(k):order.append({'lv':lv,'t':n,'src':src,'note':note,'source':WHBAL});lv+=1
assert lv==61 and order[30]['t']=='Balance:Moonkin Form' and order[30]['lv']==40
B=[b for b in DATA['DRUBUILDS'] if b['id']=='druB'][0]
B.update(split='38/0/13',url='https://talentsforever.com/druid/60/5532223115221301--5053-12',url30='https://talentsforever.com/druid/30/5032220115---12',
 blurb='Ranged Wrath and Starfire with roots to keep mobs away; Moonkin Form at 40 now adds 10% Arcane and Nature damage (Blizzard, Nov 25). Rebuilt Nov 28 because the old 36/0/15 can no longer be taken: Moonfury is gone and Improved Starfire has 2 ranks. Same first 21 points as before.',
 order=order)
DATA['DWHY']['text']=[DATA['DWHY']['text'][0],
 'Balance is the comfortable alternative and got stronger on Nov 25: Starlight Wrath also speeds Starfire, Eclipse adds up to 20% Wrath crit, and Moonkin Form adds 10% Arcane and Nature damage (Blizzard). No timed data yet, so the ranking stays.',
 'Balance order (Nov 28): Wowhead\u2019s post-rework guide for levels 10\u201353, then 7 points of my choice. Talents Forever has no new leveling order yet: it says its Nov 5 Balance order is only valid to level 30 now. Its most-used Balance build since Nov 25 is also 38/0/13 but puts 5 points in Dreamstate, which only helps when you Innervate someone else, so it does nothing when you play solo.',
 DATA['DWHY']['text'][2]]
DATA['DWHY']['srcs']=DATA['DWHY']['srcs']+[['Balance leveling guide (Nov 26)','Wowhead',WHBAL],['Balance Druid Adjustments (Nov 25)','Blizzard forums (Kaivax)',KBAL]]
R=DATA['ROT']['druBal']['single']
R[1]=[{'t':'Open','d':'Starfire (20), then Moonfire and Insect Swarm (25)'},{'t':'Fill','d':'Wrath; Starlight Wrath also shortens Starfire, and with Eclipse (31\u201333) each Wrath shortens your next Starfire and crits up to 20% more often'},{'t':'Free casts','d':'Clearcasting: Wrath does not consume it, so spend it on Starfire'}]
R[2]=[{'t':'Moonkin Form (40)','d':'Stay in it: +10% Arcane and Nature damage (Nov 25) and more armor'},R[2][1],R[2][2]]
assert 'Moonkin Form (45)' not in json.dumps(DATA['ROT']['druBal'])

# ---------- Paladin: charger quest now also teaches Journeyman Riding ----------
q=DATA['QS']['pal'][-1];assert q[1]=='Judgment and Redemption'
q[2]='Summon Charger; 150g plus 150g and materials; Scholomance. Since Nov 25 it also teaches Journeyman Riding. Already done it? Talk to Lord Grayson Shadowbreaker (Stormwind Cathedral) to learn it free (Blizzard).'
m=DATA['MS']['pal'][-1];assert m==[60,'Charger chain'];m[1]='Charger chain (also teaches Journeyman Riding since Nov 25)'
DATA['OFFICIAL_NOTES']['Judgement']+=' Fixed Nov 25: Judgements on enemies refresh from your attacks again when under 20 sec left.'

# ---------- deadlines ----------
for d in DATA['DEADLINES']:
  if d['id']=='pouch-use-early-dec':d['text']+=' Re-checked Nov 28: still only \u201cearly December\u201d.'
  if d['id']=='raids-2026-12-09':d['text']+=' Re-checked Nov 28: still Dec 9.'

# ---------- news Nov 24–28 ----------
def A(scope,date,status,title,text,url,v=15):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
N15=[
 A('paladin','2026-11-25','Blizzard confirmed','Judgements refresh from your attacks again','Blizzard: fixed Judgements on enemies failing to refresh from attacks once under 20 seconds. Ret A keeps its Judgement up with fewer recasts. No order change.',HF),
 A('paladin','2026-11-25','Blizzard confirmed','Exorcism can critically strike now','It could not crit before. Ret A uses Exorcism (20) on Undead and Demons.',HF),
 A('paladin','2026-11-25','Blizzard confirmed','Libram of Law now works with Judgement of Command','Blizzard fixed the libram not affecting Judgement of Command. Only matters if you get the libram.',HF),
 A('paladin','2026-11-25','Blizzard confirmed','Charger quest now teaches Journeyman Riding','\u201cJudgment and Redemption\u201d (level 60 charger chain) grants Journeyman Riding when you finish it. If you already finished, Lord Grayson Shadowbreaker in the Stormwind Cathedral teaches it free. For later: the charger chain is at 60.',HF),
 A('paladin','2026-11-25','Blizzard confirmed','Oath of Light lasts 60 minutes','Holy talent only. Not in Ret A or Prot B. The Nov 27 talent export shows the 1-hour text.',HF),
 A('paladin','2026-11-28','Player forum, single report, unconfirmed','Vengeance and Judgement crits: still open','Re-checked Nov 28: still one report, 2 posts, no Blizzard reply. Blizzard\u2019s Nov 25 Judgement fix is about refreshing, not about Vengeance. Test it yourself before changing anything.',VFORUM),
 A('paladin','2026-11-23','Community guide (missed in v14)','Wowhead: store 3 Unsealed Wrath stacks, not 2','Wowhead\u2019s Ret leveling guide (updated Nov 23) now says to build 3 Seal of Command stacks before swapping to Righteousness (was 2 or more). Spend them early if the mob is almost dead. Guide advice, not measured.',WHRET),
 A('paladin','2026-11-28','Talents Forever export','Paladin talent export regenerated Nov 27','Only Oath of Light changed (Holy). Ret A and Prot B are unchanged. Talents Forever\u2019s #1 Paladin build is still Retribution 12/8/31 (33,508 builds of 41+ points). SHA-256 '+SHA['paladin'][:12]+'\u2026',TFPC),
 A('human','2026-11-25','Blizzard confirmed','Humans can no longer go to war with the Kirin Tor','Reputation fix; nothing to do.',HF),
 A('warrior','2026-11-25','Blizzard confirmed','Weaponmaster reapplies after dying in Battlegrounds','Battlegrounds only. Arms 2H takes Weaponmaster; no effect on solo leveling.',HF),
 A('warrior','2026-11-23','Community report (Wowhead), unconfirmed','Sunder Armor may not lower armor in dungeons','Players comparing logs say Sunder Armor shows in the combat log but does not reduce damage taken by dungeon mobs. It works in the open world. Still first on a player bug list on Nov 25; no Blizzard reply as of Nov 28. Threat is unaffected.',WHSUN),
 A('warrior','2026-11-28','Talents Forever export','Warrior talent export regenerated Nov 27','No Warrior talent text changed. Arms vs 2H Fury: still no timed comparison, so the ranking stays. SHA-256 '+SHA['warrior'][:12]+'\u2026',TFX['warrior']),
 A('dwarf','2026-11-25','Blizzard confirmed','Dwarves can no longer go to war with the Wildhammer or the Kirin Tor','Reputation fix; nothing to do.',HF),
 A('druid','2026-11-25','Blizzard confirmed','Balance reworked: Starlight Wrath, Moon and Stars, Dreamstate','Improved Wrath is now Starlight Wrath (also Starfire 0.5 sec faster). Improved Moonfire is now Moon and Stars (Starfire not pushed back). Improved Starfire is 2 points (8/15% stun). Eclipse adds 7/13/20% Wrath crit. Moonfury is replaced by Dreamstate (Innervate on someone else). Moonkin Form adds 10% Arcane and Nature damage.',HF),
 A('druid','2026-11-25','Blizzard confirmed','3+ points in Improved Starfire: all talents reset','Blizzard reset every talent for Druids with 3 or more points in it. One forum player (Nov 26) says an inactive second spec was not reset; no Blizzard reply.',KBAL),
 A('druid','2026-11-28','App change (Blizzard + Wowhead)','Your Balance build is now 38/0/13','The old 36/0/15 can no longer be taken. The new order is Wowhead\u2019s post-rework guide (Nov 26) to 53, then roots and Improved Starfire. Same first 21 points. Moonkin Form at 40. Feral Cat (default) is unchanged.',WHBAL),
 A('druid','2026-11-25','Blizzard confirmed','Hurricane lands its final hit; Genesis boosts Hurricane','Genesis also boosts Tranquility now. Feral Cat takes Genesis at 50\u201354 for its bleeds; unchanged.',HF),
 A('druid','2026-11-25','Blizzard confirmed (Legacy)','The Quick and the Dead makes Moonkin Form and Travel Form free','A Legacy perk bug fix.',HF),
 A('druid','2026-11-23','Community report (Wowhead), unconfirmed','Faerie Fire may not lower armor in dungeons','Same player log report as other armor debuffs: works in the open world. No Blizzard reply as of Nov 28.',WHSUN),
 A('druid','2026-11-28','Talents Forever export','Druid talent export regenerated Nov 27','Carries the Nov 25 Balance changes (Dreamstate icon added). Feral and Restoration talents unchanged. SHA-256 '+SHA['druid'][:12]+'\u2026',TFX['druid']),
 A('shared','2026-11-25','Blizzard confirmed','Dungeon fixes: Blackfathom altar, Avatar of Hakkar','The Altar of the Deeps works again after 3 sec and grants Blessing of Blackfathom. The Avatar of Hakkar (Sunken Temple) no longer fails to spawn.',HF),
 A('shared','2026-11-25','Blizzard confirmed','Leveling-zone fixes','Magram Village centaurs (Desolace) respawn faster. The Lost Knight (Duskwood) no longer spawns in a tree. Clubtoe in Sunnyglade (Riverglades) no longer flags you for PvP. \u201cScarlet Subterfuge\u201d (Western Plaguelands) disguise lasts 1 hour.',HF),
 A('shared','2026-11-25','Blizzard confirmed (Legacy)','Legacy fixes: Reinforce, Lord Valthalak, PvP credit','Reinforce now really cuts durability loss by 8/16/24/32/40%. \u201cLord Valthalak Laid to Rest\u201d gives Legacy credit. PvP Legacy achievements credit past Exalted.',HF),
 A('shared','2026-11-25','Blizzard confirmed','Night Watchman\u2019s Torch works while mounted again','It had broken as a side effect of another fix.',HF),
 A('shared','2026-11-27','Player forum reports, unconfirmed','Layer addons: partly limited','Players report (Nov 27) that the LayerSwap addon still swaps layers but no longer shows which layer you land on. Still no Blizzard note.',LAYERF),
 A('shared','2026-11-28','Blizzard confirmed (re-checked)','Raids still open Dec 9; Pouch still \u201cearly December\u201d','Re-read Nov 28: raids open Dec 9. The Pouch of Violet Dust end date is still only \u201cearly December\u201d.',RAID)]
G15=[
 A('shared','2026-11-28','Market data (ForeverDB, Blizzard auction feed, US Normal Alliance, read Nov 28, 8:26 AM PST)','Prices Nov 28: ore and herbs','Lowest listing: Copper Ore 79c, Copper Bar 1s, Tin Ore 1s 98c, Tin Bar 1s 97c, Bronze Bar 1s 78c, Silver Ore 9s 96c, Iron Ore 2s 97c, Coarse Stone 84c. Peacebloom 76c, Silverleaf 14c, Earthroot 63c, Mageroyal 70c, Briarthorn 1s 69c, Bruiseweed 85c, Stranglekelp 1s 98c, Swiftthistle 3s. Potions: Minor 5c, Lesser 25c, Healing 84c (vendor pays 5c, 25c, 75c). Smelting copper or tin still adds little; sell herbs, drink low potions.',FDB),
 A('warrior','2026-11-25','Community guide (Wowhead), prices ForeverDB','Alchemy 275: transmute every 47 hours','Wowhead: Transmute Arcanite and Transmute Legionite share one cooldown of about 2 days. Arcanite needs a Thorium Bar and an Arcane Crystal (quantities not confirmed). US Normal Alliance, Nov 28, 8:26 AM PST: Arcanite Bar 31g 90s, Arcane Crystal 12g 10s, Thorium Bar 24s 97c. A level-60 Alchemy goal, not for now.',WHCD)]
for x in N15+G15:
  s=x['title']+x['text']
  if x['scope']=='shared':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance',s),x['title']
  if x['scope'] in('paladin','human'):assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Warrior|Dwarf|Arms|Moonkin',s),x['title']
  if x['scope'] in('warrior','dwarf'):assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Paladin|Human|Ret A|Moonkin',s),x['title']
  if x['scope'] in('druid','skyborne'):assert not re.search(r'Paladin|Warrior|Human|Dwarf|Ret A|Arms',s),x['title']
DATA['NEWS']+=N15;DATA['GOLD']+=G15
DATA['STATS']['dru']['unconf'].append(['Whether an inactive second spec with 3+ Improved Starfire points was reset (one forum report, Nov 26).',DUALF])
# ---------- audit ----------
for c in OLD_SHA:
  a=DATA['AUDIT'][c];a.update(prev_sha256=OLD_SHA[c],prev_retrieved=a.get('retrieved'),retrieved='2026-11-28',generated=GEN[c],sha256=SHA[c])
  a.pop('unchanged_since',None)
DATA['LOG']+=[[x['title']+' \u2014 '+x['text'],x['status'],x['url'],x['scope']] for x in N15+G15]
DATA['LOG'].append(['v15 \u2014 Balance build rebuilt for the Nov 25 rework (36/0/15 \u2192 38/0/13; Wowhead order, Moonkin Form at 40). Not a v14 mistake: the old build was valid until Nov 25.','Corrected',WHBAL,'druid'])
DATA['LOG'].append(['v15 \u2014 v14 omission: Wowhead\u2019s Nov 23 Ret guide update (3 Unsealed Wrath stacks) is now in News.','Added',WHRET,'paladin'])
DATA['SRC']+=[['Hotfixes (rolling, Nov 25)','Blizzard',HF,'shared'],['Balance Druid Adjustments (Nov 25)','Blizzard forums',KBAL,'druid'],['Balance leveling guide (Nov 26)','Wowhead',WHBAL,'druid'],['Talent exports (generated Nov 27)','Talents Forever','https://talentsforever.com/export/','shared'],['Auction prices (Blizzard feed)','ForeverDB',FDB,'shared'],['Profession cooldowns (Nov 25)','Wowhead',WHCD,'warrior'],['Sunder Armor dungeon report (Nov 23)','Wowhead',WHSUN,'warrior']]
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-11-28, 9:30 AM PST'
DATA['DATA_V']=15;DATA['NEW_LABEL']='New since Nov 24';DATA['NEW_LABELS']['15']='New since Nov 24'
# deny-list check on the rebuilt Druid blocks
_d=json.dumps({k:DATA[k] for k in ['DRUBUILDS','DWHY']}|{'b':DATA['ROT']['druBal']},ensure_ascii=False)
for w in ['Paladin','Warrior','Human','Dwarf','Ret A','Arms 2H']:assert not re.search(r'\b'+w+r'\b',_d),w
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v15 data ready: news',len(N15),'gold',len(G15),'druB',B['split'],'sha',{c:SHA[c][:12] for c in SHA})
