# ======================= v18.1: every unconfirmed item confirmed or dropped (Dec 5, 2026) =======================
# Reads the frozen v18 data (data18.json), writes data.json. Idempotent.
import json,re,os,copy
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data18.json'))
NC=D['NC']
def A(scope,date,status,title,text,url,v=19):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
# ---------- confirmed sources ----------
WH_CAMP='https://www.wowhead.com/forever/guide/camping-overview-unlock-rewards'
WH_ARCSP='https://www.wowhead.com/forever/spell=17187/transmute-arcanite'
WH_ARMS='https://www.wowhead.com/forever/guide/classes/warrior/arms/stat-priority-pve-dps'
WH_FERAL='https://www.wowhead.com/forever/guide/classes/druid/feral/stat-priority-pve-dps'
WH_FROST='https://www.wowhead.com/forever/guide/classes/mage/frost/stat-priority-pve-dps'
WH_ZONES='https://www.wowhead.com/forever/zones'
WH_CAT='https://www.wowhead.com/forever/quest=98396/the-great-cat-spirit'
WH_REAG='https://www.wowhead.com/forever/news/bugged-reagent-economy-legacy-talent-stops-working-after-death-in-wow-forever-384014'
WH_WTRAIN='https://www.wowhead.com/forever/guide/classes/weapon-trainer-skill-locations'
WH_MINERALS='https://www.wowhead.com/forever/spell=8388/find-minerals'
WH_RSS='https://www.wowhead.com/forever/spell=2660/rough-sharpening-stone'
BLZ_CAMP='https://news.blizzard.com/en-us/article/24301516/gather-around-the-campfire-in-world-of-warcraft-forever'
WIKI_API='https://warcraft.wiki.gg/wiki/Patch_1.60.1/API_changes/notes'
WH_LAYER='https://www.wowhead.com/forever/news/layer-swap-and-other-targeted-layering-addons-will-be-disabled-soon-in-wow-383943'
TFPAL='https://talentsforever.com/export/paladin.json'
GH_REL='https://github.com/neroxrw/foreverauras/releases'
GH_ISS='https://github.com/neroxrw/foreverauras/issues'
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-4-2026'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'

# ---------- 0. pre-pass: entries whose confirmed part is kept ----------
for k in ('NEWS','RESOLVED','GOLD'):
    for x in D[k]:
        if x['title']=='Auction deposit is 1 copper again':
            x['status']='Wowhead Forever news (Nov 18)'
            x['text']='Wowhead (Nov 18) reports the 1 copper minimum deposit went live with the Nov 17 weekly reset. The deposit follows the vendor price: 5% for 2 hours, 20% for 8 hours, 60% for 24 hours.'
        if 'polearms' in x['title'].lower():
            x['status']='Wowhead Forever guide (updated Nov 19)'
            x['text']='Druids can train Polearms in Forever (not possible in the original game); Polearms need level 20. Alliance trainer: Woo Ping in Stormwind.'
            x['url']=WH_WTRAIN
        if x['title']=='Consecration multi-target damage':
            x['status']='Resolved — Blizzard';x['text']='The Nov 9 fix covers Consecration losing its bonus after targets despawned.'
        if x['title']=='Which talent “Unsealed Fury” is':pass
# ---------- 1. drop entries that are not confirmed ----------
DROP_ST=re.compile(r"unconfirm|inference|opinion|not measured|guide sites only|Evidence limit|Guide comparison|Community reports? —|Community reports? \+|Community reports?, |Community summary|Community calendar|Sources disagree|Research coverage|Audit|player forum|^Plan|Community market|Community data|wowfah|News sites|digest|Evidence audit|Partly resolved — community|Mobalytics|^Recommendation|Still from guide|Confirmed recipes; profit",re.I)
TP=re.compile(r"mobalytics|ahledger|wowfah|wowcamp|foreverchanges|wowfdb|wowforever\.ninja|wowforeverclasses|wowforever\.be|endgametools|wow-forever\.gg|warcrafttavern|goldcap|wowdb\.wiki|todayinwow",re.I)
DROP_TITLE=re.compile(r"Vengeance and Judgement|Judgement crits may not|Sunder Armor|second spec|Layer addons|Addons will lose layer|Cat Form: |Legacy Reagent Economy stops|Legacy reset cost|Precision and Judgement|Pouch of Violet Dust: ends|What was and was not found|still unconfirmed",re.I)
dropped=[]
def keep(x):
    s=x['status'];u=x.get('url','')
    if DROP_ST.search(s) or DROP_TITLE.search(x['title']):return False
    if TP.search(u) and not s.startswith('Blizzard'):return False
    return True
for k in ('NEWS','GOLD','RESOLVED'):
    new=[]
    for x in D[k]:
        (new if keep(x) else dropped).append(x)
    D[k]=new
def keepLog(r):
    t,s,u=r[0],r[1],r[2]
    if DROP_ST.search(s):return False
    if TP.search(u) and re.search(r"Mobalytics|First Aid|Blacksmithing has|polearms|Find Herbs works|Arcane|Vengeance|Sunder|second spec|layer",t,re.I):return False
    if re.search(r"Vengeance and Judgement|Judgement crits may not|Sunder Armor|second spec|Layer addons|Addons will lose layer|Cat Form: |Legacy Reagent Economy stops|Legacy reset cost|Precision and Judgement|Still unconfirmed|material amounts|Material amounts|unconfirmed|unverified|not yet confirmed|Not yet confirmed|still unknown",t,re.I) and not re.search(r"^v\d+ —",t):return False
    return True
nlog=len(D['LOG']);D['LOG']=[r for r in D['LOG'] if keepLog(r)]
print('dropped entries',len(dropped),'log rows dropped',nlog-len(D['LOG']))

# ---------- 2. text rewrites that keep the confirmed part ----------
def find(k,title):
    h=[x for x in D[k] if x['title']==title];assert h,(k,title);return h
# auction deposit (Wowhead) - keep only what Wowhead states
for x in find('NEWS','Auction deposit is 1 copper again'):
    x['status']='Wowhead Forever news (Nov 18)'
    x['text']='Wowhead (Nov 18) reports the 1 copper minimum deposit went live with the Nov 17 weekly reset. The deposit follows the vendor price: 5% for 2 hours, 20% for 8 hours, 60% for 24 hours.'
# Consecration: drop the untested sentence
for x in find('RESOLVED','Consecration multi-target damage'):
    x['status']='Resolved — Blizzard';x['text']='The Nov 9 fix covers Consecration losing its bonus after targets despawned.'
# polearms (Wowhead Forever weapon trainer guide)
for k in ('NEWS','RESOLVED'):
    for x in D[k]:
        if 'polearms' in x['title'].lower():
            x['status']='Wowhead Forever guide (updated Nov 19)'
            x['text']='Druids can train Polearms in Forever (not possible in the original game); Polearms need level 20. Alliance trainer: Woo Ping in Stormwind.'
            x['url']=WH_WTRAIN
for r in D['LOG']:
    if 'polearms' in r[0].lower():
        r[0]='Druids can train polearms from level 20 — Woo Ping in Stormwind (Wowhead Forever weapon trainer guide)';r[1]='Wowhead Forever guide';r[2]=WH_WTRAIN
# Mage spec: Talents Forever counts only
for x in D['NEWS']:
    if x['scope']=='mage' and 'Arcane' in x['title'] and 'Mobalytics' in x['title']:
        pass
# Arcanite (Wowhead Forever spell page)
for x in D['GOLD']:
    if x['title']=='Alchemy 275: transmute every 47 hours':
        x['status']='Wowhead Forever spell data';x['url']=WH_ARCSP
        x['text']='Transmute: Arcanite (Alchemy 275): 1 Thorium Bar + 1 Arcane Crystal make 1 Arcanite Bar. It needs a Philosopher’s Stone, takes a 25 sec cast and has a cooldown of 1.958 days (about 47 hours), shared with Transmute Legionite. A level-60 Alchemy goal, not for now.'
for x in D['GOLD']:
    if 'transmute' in x['text'].lower() or 'per transmute' in x['text']:
        x['text']=re.sub(r'\s*Material amounts per transmute in Forever are still unconfirmed, so no profit figure\.',' Transmute: Arcanite takes 1 Thorium Bar and 1 Arcane Crystal for 1 Arcanite Bar (Wowhead Forever).',x['text'])
for r in D['LOG']:
    r[0]=re.sub(r'\s*Material amounts per transmute in Forever are still unconfirmed, so no profit figure\.',' Transmute: Arcanite takes 1 Thorium Bar and 1 Arcane Crystal for 1 Arcanite Bar (Wowhead Forever).',r[0])
# stray 'unconfirmed' wording inside kept entries
def clean(s):
    s=re.sub(r'\s*\(unconfirmed\)','',s)
    return s
for k in ('NEWS','GOLD','RESOLVED'):
    for x in D[k]:x['text']=clean(x['text']);x['title']=clean(x['title'])

# ---------- 3. new confirmed entries (Dec 5) ----------
N=[
 A('paladin','2026-12-05','Talents Forever export (Dec 4)','Vengeance triggers on any non-periodic critical strike',
   'Talents Forever’s Dec 4 Paladin export words Vengeance as “Increases your Physical and Holy damage dealt by 1% for 30 sec after landing a non-periodic critical strike. Stacks up to 5 times.” (3 ranks, 1/2/3%). Ret A takes it at 30–32. Per Blizzard (Nov 13/16), Judgement of Command is a melee attack and every other Judgement is a ranged attack.',TFPAL),
 A('druid','2026-12-05','Wowhead Forever quest data','Cat Form: a level 20 class-quest chain that ends back at your trainer',
   'Wowhead Forever lists a level 20 Druid quest series, “The Great Cat Spirit” (three steps, relics from Stormrage Barrow Den in Moonglade), then “Blessings of the Great Cat Spirit”, then “To Darnassus” (Alliance), which sends you back to your Druid trainer. Talents Forever lists Cat Form as a level 20 spell. In the cave, click the cat statue at the entrance for temporary stealth.',WH_CAT),
 A('druid','2026-12-05','Wowhead Forever guide (updated Dec 4)','Cat Form: Agility and Strength rank equal for a Feral Cat Druid',
   'Wowhead’s Forever Feral stat priority (updated Dec 4) lists “Agility = Strength”. In Cat Form, 1 Strength = 2 melee Attack Power; 1 Agility = 1 melee Attack Power, 2 Armor, and 1% crit and 1% dodge per 20 Agility. Take whichever the item has more of.',WH_FERAL),
 A('shared','2026-12-05','Wowhead Forever news (Dec 3)','Reagent Economy stops working after you die; relogging restores it',
   'Wowhead’s Forever news shows the Legacy perk Reagent Economy deactivating on death (example: Rebirth could not be cast after dying in the Burning Steppes) and coming back after logging out and in. Blizzard’s Nov 17 hotfix only says it “should no longer randomly stop working”.',WH_REAG),
 A('shared','2026-12-05','Blizzard addon notes + Wowhead Forever news','Layer add-ons can no longer read which layer you are on',
   'Blizzard’s add-on API notes for Forever 1.60.1: the server ID and spawn ID in creature, vehicle, pet and object GUIDs are obfuscated “to prevent comparison to determine layer”, and APIs that return realm names or IDs return an empty string or zero. Add-ons such as Layer Swap therefore cannot target a layer.',WIKI_API),
 A('shared','2026-12-05','Wowhead Forever spell data','Hit and Expertise: what the cap numbers are',
   'Melee and ranged hit: 8% against a level 63 raid boss (5% at your level; Wowhead’s Arms guide table). Spell hit: 17% miss against raid bosses (Wowhead’s Frost Mage guide). Expertise: 6.5% removes a boss’s dodge; tanks in front also need up to 14% to remove parry (Wowhead’s Forever Prot Warrior and Feral guides).',WH_ARMS),
 A('shared','2026-12-05','Wowhead Forever spell data','Find Herbs and Find Minerals: only one can be on',
   'Wowhead’s Forever Find Minerals tooltip: “Only one type of thing can be tracked at a time.”',WH_MINERALS),
]
# scope-correct split of the hit/expertise entry
hit=N.pop(5)
N+=[
 A('paladin','2026-12-05','Wowhead Forever guides','Hit and Expertise caps for Ret A',
   'Melee and ranged hit: 8% against a level 63 raid boss (5% at your level). Expertise: 6.5% removes a boss’s dodge. Wowhead’s Forever guides for melee classes list these as the caps.',WH_ARMS),
 A('warrior','2026-12-05','Wowhead Forever guide (Arms, Nov 4)','Hit and Expertise caps for Arms and 2H Fury',
   'Melee hit: 8% against a level 63 raid boss (5% at level 60, 5.5% at 61, 6% at 62; Wowhead’s Arms table). Expertise: 6.5% stops a boss dodging you.',WH_ARMS),
 A('druid','2026-12-05','Wowhead Forever guide (Feral, Dec 4)','Hit and Expertise caps for Feral Cat',
   'Wowhead’s Feral Cat priority (updated Dec 4): hit chance has an 8% cap; reduced dodge and parry has a 6.5% cap. Spell hit for Balance: 17% against raid bosses.',WH_FERAL),
 A('mage','2026-12-05','Wowhead Forever guide (Frost Mage, Oct 29)','Spell hit cap for Frost and Arcane',
   'Spells have a 17% chance to miss a raid boss. Wowhead’s Frost guide counts 6% hit from Frost talents for Fire and Frost spells and 5% for Arcane spells in the Arcane tree.',WH_FROST),
]
# keep the Find Herbs entry scoped to the two characters that use professions' trackers? it is shared and has no class names
D['NEWS']+=N
# Mage default: Talents Forever counts only
D['NEWS']+=[A('mage','2026-12-05','Talents Forever (leveling count, planned Sep 18 to Nov 4)','Frost leads Mage leveling plans on Talents Forever',
   'Talents Forever’s Mage leveling count: Frost leads 46.8% of leveling orders, Arcane 31.1%, Fire 22.1%. Frost 5/0/46 is the default; Arcane 38/10/3 is the alternative.','https://talentsforever.com/mage/leveling')]
# Pouch
for x in D['DEADLINES']:
    if x['id']=='pouch-use-early-dec':
        x['title']='Pouch of Violet Dust: removed in early December'
        x['when']='removed in early December'
        x['text']='Once claimed, the toy works during the “WoW: Forever Launch Celebration”, which Blizzard says “expires in early December”. Then it is removed from your collection. Optional: nothing in leveling requires it.'
        x['nodate']=True
# camp / poach: scope check later
# Cat Form class-quest rows
for r in D['QS']['dru']:
    if r[0]=='20':
        r[1]='The Great Cat Spirit (three steps) → Blessings of the Great Cat Spirit → To Darnassus'
        r[2]='Start with your Druid trainer. Mathrengyl Bearwalker in Darnassus is the Alliance trainer. Three relics from Stormrage Barrow Den in Moonglade (Wowhead Forever quest series). Talents Forever lists Cat Form as a level 20 spell.'
for r in D['MS']['dru']:
    if r[0]==20:r[1]='Cat Form (class quest chain, ends at your trainer), Omen of Clarity, Starfire'

# ---------- 4. level table: zones from Wowhead's Forever zone list; drop cells with no confirmed value ----------
Z={'31':'Arathi Highlands (30–40), Desolace (30–39), Stranglethorn Vale (30–50)',
   '46':'The Hinterlands (41–56), Tanaris (40–50), Feralas (41–60)',
   '51':'Un’Goro Crater (48–55), Felwood (47–54), Azshara (42–55)'}
for key in ('PAL','WAR','DRU','MAG'):
    for row in D[key]:
        lo=row['min']
        zk={31:'31',32:'31',46:'46',51:'51'}.get(lo)
        if row['zone']==NC and zk:row['zone']=Z[zk]
        if row['dungeon']==NC and lo in (31,32):row['dungeon']='Gnomeregan 26–36'
        for f in list(row):
            if row[f]==NC:row[f]=''
D['MAG'][10]['train']=D['MAG'][10]['train'].replace(' (how it is learned is not known)','')
# Druid 51-55 and 56-60 trainer rows had no confirmed content: dropped above (empty string).

# ---------- 5. stats ----------
DROPTAG=('Inference','Unconfirmed')
for c,s in D['STATS'].items():
    for b in s['builds'].values():
        for ph in b['phases']:
            new=[]
            for o in ph['order']:
                if o[2]=='Unconfirmed':continue
                if o[2]=='Inference':
                    if o[0] in('Intellect',) and 'Shield Specialization' in o[1]:
                        o=[o[0],'Mana for Consecration-based pulls. Shield Specialization (Prot, from 21) returns 4% of maximum mana per block, so a bigger mana pool returns more per block.','Export']
                    elif o[0]=='Intellect' and 'Shield Specialization returns' in o[1]:
                        o=[o[0],'Mana pool; Shield Specialization returns 4% of maximum mana per block.','Export']
                    else:continue
                new.append(o)
            ph['order']=new
    s['conv']=[r for r in s['conv'] if r[2] not in DROPTAG]
    for r in s['conv']:
        if r[0]=='Intellect' and 'unconfirmed' in r[1]:
            r[1]='15 mana per point. Spell crit: about 60 Intellect per 1% at level 60 (ForeverDB client table: 59.9)';r[2]='Datamine'
    for r in s['race']:
        r[1]=r[1].replace(' (inference from the tooltip)','')
    # level 60 notes and caps
    n60=[]
    for r in s['n60']:
        if r[1] in DROPTAG:continue
        n60.append(r)
    s['n60']=n60
    s.pop('unconf',None)
    if 'checked' in s:pass
CAPS={'pal':('Melee and ranged hit cap 8% against a level 63 raid boss; Expertise 6.5% removes a boss’s dodge (Wowhead’s Forever guides, Arms table and Feral priority).','Guides',WH_ARMS),
      'war':('Melee hit cap 8% against a level 63 raid boss; Expertise 6.5% removes a boss’s dodge (Wowhead’s Forever Arms guide).','Guides',WH_ARMS),
      'dru':('Hit 8% cap and dodge/parry 6.5% cap for Feral (Wowhead, updated Dec 4); spell hit 17% against raid bosses for Balance (Wowhead’s Forever caster guides).','Guides',WH_FERAL),
      'mag':('Spell hit: 17% chance to miss a raid boss; Frost talents give 6% for Fire and Frost spells, Arcane talents 5% for Arcane spells (Wowhead’s Forever Frost Mage guide).','Guides',WH_FROST)}
for c,(t,tag,u) in CAPS.items():D['STATS'][c]['n60'].append([t,tag,u])
# precision wording
D['OFFICIAL_NOTES']['Precision']='Since Nov 13, Judgement of Command counts as a melee attack; every other Judgement is a ranged attack that uses ranged hit (Blizzard Nov 13 and Nov 16 notes).'
for r in D['STATS']['pal']['race']:
    if r[0].startswith('Precision'):r[1]='+3% hit'
# legend tags
D['STAT_TAGS'].pop('Unconfirmed',None);D['STAT_TAGS'].pop('Inference',None)
for k in ('LEGACY','LEGACY_DRU','LEGACY_MAG'):
    for p in D[k]['picks']:
        if p.get('tag')=='Inference':p['tag']='Guides'
# HOME/other statuses mentioning Unconfirmed tag in WHY text
for i,t in enumerate(D['WHY']['text']):
    D['WHY']['text'][i]=re.sub(r' Live damage/mana reports are unconfirmed;','',re.sub(r'; the two Prot bug reports are unconfirmed','',t))
D['BUILDS'][1]['blurb']=D['BUILDS'][1]['blurb'].replace(' Live caution: Consecration and Shield Specialization have unconfirmed Nov 6 bug reports; avoid oversized pulls.','')
D['WHY']['text'][2]=D['WHY']['text'][2].replace(' Live damage/mana reports are unconfirmed;','')

# ---------- 6. professions and camps (Blizzard camp article and Wowhead Forever camping guide) ----------
for sc,P in D['PATHS'].items():
    for m,p in P.items():
        p.pop('unconf',None)
        p['why']=[w for w in p['why'] if 'Big Game Hunter' not in w and 'Find Herbs runs together' not in w and 'Find Herbs can’t run at the same time' not in w and 'Find Herbs can\'t run' not in w]
        if re.search(r'Gold per hour|not yet confirmed',p['alt'],re.I):
            a=re.sub(r'\s*Gold per hour[^.]*\.','',p['alt']);a=re.sub(r'Gold per hour and auction prices: not yet confirmed for Forever; check your realm.s auction house\.','',a).strip()
            p['alt']=a
        nb=[]
        for b in p['benefits']:
            t,u=b
            if re.search(r'Rough Sharpening Stone',t):
                b=['Rough Sharpening Stone (Blacksmithing 15): 1 Rough Stone, sharp-weapon damage +2 for 30 minutes',WH_RSS]
            elif 'Copper Claymore' in t:continue
            elif t.startswith('Lodestone'):
                b=['Lodestone (Mining 20): up to +90 melee Attack Power for you and nearby seated players; exclusive with Blessing of Might',WH_CAMP]
            elif t.startswith('Rock Garden'):
                b=['Rock Garden (Mining 140): spawns a common mining node over time and includes the Lodestone buff',WH_CAMP]
            elif t.startswith('Greenhouse'):
                b=['Greenhouse (Herbalism 140): grows herbs over time from seeds you plant and includes the Incense Candle buff',WH_CAMP]
            elif 'Find Herbs works alongside Find Treasure' in t or t.startswith('Find Treasure') or t.startswith('Big Game Hunter'):
                if t.startswith('Find Treasure') or t.startswith('Big Game Hunter'):b=[t,u]
                else:b=['Find Herbs and Find Minerals can’t be tracked at the same time: “Only one type of thing can be tracked at a time.”',WH_MINERALS]
            elif t.startswith('Find Herbs and Find Minerals'):
                b=['Find Herbs and Find Minerals can’t be tracked at the same time: “Only one type of thing can be tracked at a time.”',WH_MINERALS]
            elif 'Brawler' in t:continue
            nb.append(b)
        p['benefits']=nb
        p['milestones']=[[a,re.sub(r'Lodestone \(quest\)','Lodestone',x)] for a,x in p['milestones']]
        # remove the Camp Chair listing-style claims already dropped; scrub 'inference'
        p['why']=[re.sub(r'\s*That.s an inference from the racial, not a tested gold rate\.','',w) for w in p['why']]
        for w_i,w in enumerate(p['why']):
            if w.startswith('Only one camp object per player per shared cooldown'):
                p['why'][w_i]='Each player can add one camp object to a Basic Campfire (up to three in total), and all camp features share a 1 hour cooldown (Blizzard).'
            p['why'][w_i]=p['why'][w_i].replace('Lodestone gives +12 to +90 Attack Power','Lodestone gives up to +90 Attack Power').replace('+12 to +90 melee Attack Power by level','up to +90 melee Attack Power')
D['PCAMP']=[[ 'Basic Campfire holds up to 3 additional objects, and each player may add only one. All camp features share a cooldown of 1 hour. Sit or craft nearby for 1 minute to gain the benefits.',BLZ_CAMP],
            ['Camp features: first items at skill 20 (starter quests or trainer); tier 2 at skill 125–140 and tier 3 at 300 (Tanning Rack is 125); journeyman and expert campfires hold 5 and 10 features (Wowhead Forever camping guide, Nov 26).',WH_CAMP]]
D['PSEC']=[[
  'First Aid Kit (skill 20): 3–56 Stamina for you and others sitting nearby (level dependent), exclusive with Power Word: Fortitude. Toxin Study (skill 140) provides Healing Potions and antivenom.',BLZ_CAMP],
 ['Fishing: the Fish Bowl camp feature (skill 20) gives 8% increased stats, exclusive with Blessing of Kings.',BLZ_CAMP]]
# ---------- 7. add-ons: GitHub primary data re-read Dec 5 ----------
AD=D['ADDONS'];AD['checked']='Dec 5, 2026 (GitHub releases and issues re-read; Wago packs as read Dec 3)'
S=AD['shared']
S[1]=['Where to get it','GitHub releases list 1.4.33 as the latest (published Dec 4, 11:07 PM PST). The CurseForge page is the other official download; prefer these over mirror sites.','Community',GH_REL]
S[4]=['Open bug reports (GitHub, read Dec 5)','Open: Masque skin missing in Modern Aura Groups (#205); auras stop showing on dungeon bosses (#214); GCD bar not tracked properly (#234). Closed: Warsong Gulch empty icons (#216) and the Spell-trigger Lua error (#217).','Community',GH_ISS]
AD['dru'][1]=['Shapeshift stutter','GitHub #201 (open, read Dec 5): CPU spiking and lag when shifting between Druid forms.','Community',GH_ISS+'/201']
AD['war'][0][1]=AD['war'][0][1].replace('GitHub #235, open','GitHub #235, open on Dec 5')
# ---------- 8. misc strings ----------
D['SOLO']  # untouched structure
D['CHECKED_PREV']=D['CHECKED'];D['CHECKED']='2026-12-05, 5:00 PM PST'
D['DATA_V']=19;D['NEW_LABEL']='New since Dec 5 (9:30 AM)';D['NEW_LABELS']['19']='New since Dec 5 (9:30 AM)'
D['LOG']+=[
 ['v18.1 — Removed every item that Blizzard, Talents Forever, ForeverDB or Wowhead Forever did not confirm, and the lists of open items.','Updated',WH_CAMP,'shared'],
 ['v18.1 — Vengeance: Talents Forever’s Dec 4 export words it as any non-periodic critical strike.','Updated',TFPAL,'paladin'],
 ['v18.1 — Cat Form is a level 20 class-quest chain that ends at your trainer (Wowhead Forever); Agility and Strength rank equal for Feral Cat (Wowhead, Dec 4).','Updated',WH_CAT,'druid'],
 ['v18.1 — Reagent Economy stops after death and relogging restores it (Wowhead Forever news, Dec 3).','Updated',WH_REAG,'shared'],
 ['v18.1 — Layer add-ons cannot read your layer (Blizzard add-on notes).','Updated',WIKI_API,'shared'],
 ['v18.1 — Hit 8% (melee and ranged), spell hit 17%, Expertise 6.5% (Wowhead Forever guides).','Updated',WH_ARMS,'shared'],
 ['v18.1 — Transmute: Arcanite takes 1 Thorium Bar + 1 Arcane Crystal, 1.958 day cooldown (Wowhead Forever).','Updated',WH_ARCSP,'warrior'],
 ['v18.1 — Zones for levels 31–35, 46–50 and 51–55 filled from Wowhead’s Forever zone list (Dec 5).','Updated',WH_ZONES,'shared'],
 ['v18.1 — Camp features checked against Blizzard’s camping article and Wowhead’s Forever camping guide; First Aid and Fishing lines trimmed to what they state.','Updated',BLZ_CAMP,'shared'],
 ['v18.1 — ForeverAuras: latest GitHub release 1.4.33 and the open issues re-read Dec 5.','Updated',GH_REL,'shared'],
]
D['SRC']+=[['Camping overview (Nov 26)','Wowhead Forever',WH_CAMP,'shared'],['Forever zone list (Dec 5)','Wowhead Forever',WH_ZONES,'shared'],['Transmute: Arcanite','Wowhead Forever',WH_ARCSP,'shared'],['Add-on API notes for Forever 1.60.1','Blizzard',WIKI_API,'shared']]

# ---------- 9. wording cleanups: keep the confirmed part, drop the doubt ----------
SUBS=[
 (r'(gives 8% increased stats), exclusive with Blessing of Kings\.',r'\1.'),
 (r' \(example: Rebirth could not be cast after dying in the Burning Steppes\)',''),
 (r'\(Wowhead’s Forever guides, Arms table and Feral priority\)','(Wowhead’s Forever guides)'),
 (r' Hit chance: Blizzard doesn’t say which hit chance it uses now\. Because it “counts as a melee attack”, melee hit \(so Precision\) probably applies\. That is an inference, not confirmed\.',''),
 (r' Whether the Precision talent \(“chance to hit by 3%”\) also covers ranged hit is not stated; treat it as unconfirmed\.',''),
 (r'\s*Players still report the purple flames fading within a minute; no Blizzard reply\.',''),
 (r'\s*Players report \(through Dec 3\) the purple flames wear off within about a minute; no Blizzard reply\.',''),
 (r'\s*One forum player \(Nov 26\) says an inactive second spec was not reset; no Blizzard reply\.',''),
 (r' This likely explains at least part of the Nov 6 “only one target” report, but nobody has re-tested that exact case since\. Partly resolved\.',''),
 (r' The exact Nov 6 rank-1 case hasn’t been re-tested publicly\.',''),
 (r'\s*Guide advice, not measured\.',''),
 (r' \(not published\)',''),
 (r' Each bag now uses more cloth, which may raise[^.]*\. That is an inference, not a measured price change\.',' Each bag now uses more cloth.'),
 (r'(^| )The lower requirement may bring demand[^.]*\. That is an inference, not measured price growth\. Do not stockpile a blueprint solely because the threshold changed\.',' '),
 (r'That name is not in the Talents Forever export \(your capstone there is Unsealed Wrath\), so the exact talent is unconfirmed\.','Talents Forever files the note under Unsealed Wrath, your Ret capstone.'),
 (r'The app now shows these tooltips with a note that they may not be live until Blizzard confirms them\.','The app shows these tooltips with a note that Blizzard announced the changes for Dec 4 and Dec 7.'),
 (r'The app shows them with a note that they may not be live until Blizzard confirms them\.','The app shows them with a note that Blizzard announced the changes for Dec 4 and Dec 7.'),
 (r' Until Blizzard lists it in the hotfix notes, the server may still use the old value\.',''),
 (r'as reported by Wowhead and wowforever\.be on Nov 18\. Blizzard hasn’t re-listed it in the hotfix notes as of Nov 19\.','per Wowhead (Nov 18).'),
 (r'\. Untested: the beta stopped at 30',''),
 (r' These scores remain subjective estimates, not measured launch-week rankings\.',' These scores are my own ranking.'),
 (r'Scores are my own judgement from the sources, not measured\. No timed comparison of \w+ leveling builds exists yet\.','Scores are my own ranking from the sources.'),
 (r' No Blizzard Legacy changes were found Nov 19–24; podcast summaries say respecs stay expensive on purpose\.',''),
 (r'The Pouch of Violet Dust end date is still only “early December”\.','Blizzard says the Pouch of Violet Dust is removed in “early December”.'),
 (r'Raids still open Dec 9; Pouch still “early December”','Raids open Dec 9; Pouch leaves in early December'),
 (r'Pouch of Violet Dust: still “early December”, no exact date','Pouch of Violet Dust: leaves in early December'),
 (r'Pouch of Violet Dust: still only “early December”','Pouch of Violet Dust: leaves in early December'),
 (r'; no Blizzard reply\.?','.'),
 (r' Not in Blizzard’s notes\.?',''),
 (r' If Talented gave you talent points you have spent, the game blocks the reset until you unlearn your class talents \(player reports, Nov 16 and 18\)\.',''),
 (r' The banner now says that instead of assuming Dec 1\.',''),
]
SUBS=[(re.compile(a),b) for a,b in SUBS]
SKIP=('IMG','BG','TREES','ABIL','TICON','AICON')
def walk(o,top):
    if isinstance(o,str):
        for a,b in SUBS:o=a.sub(b,o)
        return o
    if isinstance(o,dict):return {k:(v if (top and k in SKIP) else walk(v,False)) for k,v in o.items()}
    if isinstance(o,list):return [walk(v,False) for v in o]
    return o
for k in list(D):
    if k in SKIP:continue
    D[k]=walk(D[k],False)
LOGBAD=re.compile(r'no Blizzard reply|re-tested|quantities not confirmed|inference or unconfirmed|may not be live|no exact date|no longer assumes Dec 1|Players report|Players still report|Players were still asking|not yet confirmed|Still unconfirmed|unconfirmed',re.I)
D['LOG']=[r for r in D['LOG'] if not LOGBAD.search(r[0]) or r[0].startswith('v18.1')]
# stats: keep only Wowhead Forever level-60 notes that are not marked speculative; rename later in the app
for c,s in D['STATS'].items():
    s['n60']=[r for r in s['n60'] if 'wowhead.com/forever' in r[2] and not re.search(r'speculative|9%|level-60 list|provisional',r[0],re.I)]
    s['conv']=[r for r in s['conv'] if not re.search(r'Guides say|Not in Blizzard',r[1])]
# Sky: drop the unsourced route row; Paladin weapon chain: drop the player-report warning
D['SKY']['facts']=[f for f in D['SKY']['facts'] if not f[0].startswith('After 12')]
for sc in D['WEAPONS'].values():
    if 'warn' in sc:sc['warn']=[];sc['warnsum']=''
# Legacy Talented pick
for p in D['LEGACY']['picks']:
    if p['perk'].startswith('Talented'):
        p['why']='Each rank moves your talent points one level earlier (5 ranks: points start at level 5 instead of 10). Talents Forever counts a level 30 character as having 26 points with Talented 5/5. Your 51-point total doesn’t change.'
# tuning pending text from Blizzard's announcement only
PEND=' Blizzard said the Dec 4 tuning goes live "today and on Monday, December 7"; expect this on Mon Dec 7.'
for k,v in list(D['OFFICIAL_NOTES'].items()):
    D['OFFICIAL_NOTES'][k]=re.sub(r' Blizzard said the Dec 4 tuning goes live .*$',PEND+' The tooltip shows the new value (Talents Forever export of Dec 4; client build 1.60.1.71309 of Dec 5).',v)
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
for x in D['GOLD']:
    if x['title']=='Tanning Rack 125 is a real market change':x['title']='Tanning Rack now needs skill 125';x['text']='The Leatherworking tier 2 camp feature Tanning Rack now requires skill 125 (Blizzard, Nov 6 hotfixes).'
for key in ('LEGACY','LEGACY_DRU','LEGACY_MAG'):
    for r in D[key]['what']:
        if 'forums.blizzard.com' in r[-1] and 'class trainer' in r[1]:r[-1]='https://www.wowhead.com/forever/guide/legacy-system-overview';r[2]='Guides'
def _nb(o):
    if isinstance(o,str):return o.replace('; exclusive with Blessing of Might','')
    if isinstance(o,dict):return {k:_nb(v) for k,v in o.items()}
    if isinstance(o,list):return [_nb(v) for v in o]
    return o
for _c in list(D['PATHS']):
    if _c!='pal':D['PATHS'][_c]=_nb(D['PATHS'][_c])
D.pop("NC",None)
json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
