# ======================= v18.2: post-launch leveling-spec sources (Dec 6, 2026) =======================
# Reads the frozen v18.1 data (data181.json), writes data.json. Idempotent.
import json, os, copy
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(ROOT+'/build/data181.json'))

TF_PAL='https://talentsforever.com/paladin/builds'
TF_WAR='https://talentsforever.com/warrior/builds'
TF_DRU='https://talentsforever.com/druid/builds'
TF_MAG='https://talentsforever.com/mage/builds'
TF_PAL_LV='https://talentsforever.com/paladin/leveling'
TF_WAR_LV='https://talentsforever.com/warrior/leveling'
TF_DRU_LV='https://talentsforever.com/druid/leveling'
TF_MAG_LV='https://talentsforever.com/mage/leveling'
MOB_PAL='https://mobalytics.gg/wow-forever/classes/paladin-leveling-guide'
MOB_WAR='https://mobalytics.gg/wow-forever/classes/warrior-leveling-guide'
MOB_DRU='https://mobalytics.gg/wow-forever/classes/druid-leveling-guide'
MOB_MAG='https://mobalytics.gg/wow-forever/classes/mage-leveling-guide'
WH_RET='https://www.wowhead.com/forever/guide/classes/paladin/retribution/dps-leveling-tips'
WH_ARMS='https://www.wowhead.com/forever/guide/classes/warrior/arms/dps-leveling-tips'
WH_FURY='https://www.wowhead.com/forever/guide/classes/warrior/fury/dps-leveling-tips'
WH_FERAL='https://www.wowhead.com/forever/guide/classes/druid/feral/dps-leveling-tips'
WH_BAL='https://www.wowhead.com/forever/guide/classes/druid/balance/dps-leveling-tips'
WH_FROST='https://www.wowhead.com/forever/guide/classes/mage/frost/dps-leveling-tips'
WH_ARC='https://www.wowhead.com/forever/guide/classes/mage/arcane/dps-leveling-tips'
WH_CAT='https://www.wowhead.com/forever/quest=98396/the-great-cat-spirit'
WCL_PC='https://www.pcgames.de/World-of-Warcraft-Spiel-42971/News/WoW-Forever-statistics-specs-level-60-1561449/'
WCL_GR='https://gamerant.com/world-of-warcraft-wow-forever-most-used-classes-specs-dungeons/'
IV_FROST='https://www.icy-veins.com/wow-forever/frost-mage-leveling'
IV_FURY='https://www.icy-veins.com/wow-forever/fury-warrior-leveling'

def A(scope,date,status,title,text,url,v=20):
    return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)

FROZEN='The Talents Forever /leveling pages were counted on Nov 5 from plans made Sep 18–Nov 4, 2026, and have not been recounted. That window is pre-launch (Forever launched Nov 4).'

# ---------- Paladin ----------
for b in D['BUILDS']:
    if b['id']=='retA':
        b['blurb']=("Your build: a slow two-hander with Seal of Command and Benediction 5/5. "
            "Still the #1 single Paladin build on Talents Forever’s builds page (counted Dec 6, from 37,673 plans with 41 or more points since the Oct 30 hotfixes). "
            "Mobalytics (Dec 4) and Wowhead (Nov 23) still recommend Retribution for solo leveling.")
    elif b['id']=='protB':
        b['blurb']=("One-hander and shield, Seal of Fury, Consecration on packs of 3–4. Blocks return mana. "
            "The safer option, and slower on a single mob. Stays #2 for leveling. "
            "Protection leads the Dec 6 level-60 tree split (42%) because many Paladins respec to tank at 60; that is not a leveling rank.")

D['WHY']={
    'rank': D['WHY']['rank'],
    'text': [
        "Both builds score 18/25. Ret wins the tie because kill speed and downtime decide how fast you level, so they carry more weight.",
        "Ret stays #1. Mobalytics (Dec 4) and Wowhead (updated Nov 23) still recommend Retribution for solo leveling with a two-hander. Ret 12/8/31 is still the #1 single Paladin build on Talents Forever’s builds page, counted Dec 6, from 37,673 plans with 41 or more points since the Oct 30 hotfixes.",
        "Of those 41-point-or-more builds, Protection leads the tree 42%, Retribution 35% and Holy 23%. Talents Forever notes that many Paladins level one way and respec, which is why Protection leads that split while 12/8/31 stays #1. Prot B stays your #2 leveling build: safer, slower on a single mob.",
        FROZEN+" On that older count, 46.8% of Paladin leveling orders led in Retribution, 36% in Protection and 17.2% in Holy.",
        "Endgame context only, not a leveling rank: Warcraft Logs dungeon logs from Nov 28 (reported Nov 30) showed Paladins at level 60 as Protection 46.9%, Retribution 33% and Holy 20.1%. That is group content at the cap.",
        "Scores are my own ranking from these sources. No respec.",
    ],
    'srcs': [
        ["Paladin builds (counted Dec 6)", "Talents Forever", TF_PAL],
        ["Paladin leveling (counted Nov 5, not recounted; pre-launch)", "Talents Forever", TF_PAL_LV],
        ["Paladin leveling guide (Dec 4)", "Mobalytics", MOB_PAL],
        ["Retribution Paladin leveling (updated Nov 23)", "Wowhead Forever", WH_RET],
        ["Level 60 dungeon spec split (logs Nov 28, reported Nov 30)", "Warcraft Logs via PC Games", WCL_PC],
    ],
}

# ---------- Warrior ----------
for b in D['WARBUILDS']:
    if b['id']=='arms':
        b['name']='Arms 2H (recommended two-hander)'
        b['short']='Arms 2H'
        b['rank']='Recommended'
        b['blurb']=("The recommended two-hander leveling spec. Mobalytics (Dec 4) says: if you want a two-hander, play Arms; if you want to dual-wield, play Fury. "
            "Wowhead’s Arms guide (Nov 18) is the two-hander path. Complete 10–60 plan; no respec required.")
    elif b['id']=='fury2h':
        b['name']='Fury 2H (your option)'
        b['short']='Fury 2H'
        b['rank']='Your option'
        b['blurb']=("Your option, with no current guide support as a leveling default. Current Forever guides treat Fury as the dual-wield spec (Mobalytics Dec 4; Wowhead Fury, updated Dec 5, is a dual-wield 11/40/0 build). "
            "You can keep this if you already like it. You do not need to respec.")

D['WWHY']={
    'text': [
        "Arms is the recommended two-hander leveling spec. Mobalytics (Dec 4) puts it plainly: Arms for a two-hander, Fury for dual wield. If you do not care about the weapon, that guide suggests Protection, with a possible respec to Fury around 36–40.",
        "Wowhead’s Fury leveling guide (updated Dec 5) is a dual-wield 11/40/0 build (Dual Wield Specialization, Gore Drinker, Bloodthirst). Icy Veins Fury (Nov 16) also starts from dual-wield talents after level 20. No current Forever guide backs two-handed Fury as the leveling default.",
        "Two-handed Fury stays your option if you already like it. You do not need to respec.",
        "Talents Forever’s builds page, counted Dec 6, from 26,505 Warrior plans with 41 or more points since the Nov 3 hotfixes: Protection 39%, Fury 38%, Arms 23%. The #1 single build is Protection 7/5/39, then Fury 17/33/0, then Arms 32/18/0. The site calls Arms the two-handed tree and Fury the dual-wield tree.",
        FROZEN+" On that older count, 57.6% of Warrior leveling orders led in Protection, 23.9% in Fury and 18.5% in Arms.",
        "Both plans still assume one point per level from 10 and no Talented Legacy perk. 51 total at 60. Your actual points are never silently changed by an update.",
    ],
    'srcs': [
        ["Warrior builds (counted Dec 6)", "Talents Forever", TF_WAR],
        ["Warrior leveling (counted Nov 5, not recounted; pre-launch)", "Talents Forever", TF_WAR_LV],
        ["Warrior leveling guide (Dec 4)", "Mobalytics", MOB_WAR],
        ["Fury Warrior leveling (updated Dec 5)", "Wowhead Forever", WH_FURY],
        ["Arms Warrior leveling (updated Nov 18)", "Wowhead Forever", WH_ARMS],
        ["Fury Warrior leveling (updated Nov 16)", "Icy Veins", IV_FURY],
    ],
}

# ---------- Druid ----------
for b in D['DRUBUILDS']:
    if b['id']=='druA':
        b['blurb']=("Cat for single mobs, Bear for packs, heal between pulls. Stays the default. "
            "On Talents Forever’s builds page (counted Dec 6, from 13,183 plans since the Nov 25 hotfixes, a post-launch window) Feral leads 45%, and your 9/32/10 is the #3 single build. "
            "Mobalytics (Dec 4) ends at 9/31/11, nearly the same. Until 20 you play this plan in Bear Form; Cat Form is a level 20 quest.")
    elif b['id']=='druB':
        b['blurb']=("Ranged Wrath and Starfire with roots to keep mobs away; Moonkin Form at 40 now adds 10% Arcane and Nature damage (Blizzard, Nov 25). "
            "Stays the alternative. It is the #4 single Druid build on Talents Forever’s Dec 6 count (38/0/13).")

D['DWHY']={
    'rank': D['DWHY']['rank'],
    'text': [
        "Feral stays #1 on kill speed and downtime: Cat damage uses your weapon’s DPS and Energy, so you rarely drink (Blizzard deep dive), and Bear Form is there for bad pulls.",
        "Talents Forever’s builds page, counted Dec 6, from 13,183 Druid plans with 41 or more points since the Nov 25 hotfixes (this window is post-launch): Feral Combat 45%, Balance 31%, Restoration 24%. Your 9/32/10 is the #3 single build. The #1 single build is 11/24/16, a shallower Feral/Restoration hybrid also tagged Leveling. Mobalytics (Dec 4) recommends Feral ending at 9/31/11, nearly the same as yours. The default stays Feral Cat 9/32/10.",
        "Why the Feral Cat plan starts at 10, before Cat Form: Bear Form comes from a level 10 quest; Cat Form comes from a level 20 quest series (The Great Cat Spirit, then Blessings of the Great Cat Spirit, then To Darnassus). Until 20, Bear Form is the only feral form (Talents Forever, from the game client’s spellbook; Wowhead Forever quest data). The plan spends levels 10–19 in Feral talents — Ferocity, Feral Instinct and Feral Swiftness — that you use in Bear, then continues in the same tree when Cat Form comes online at 20.",
        "Balance 38/0/13 stays the alternative if you want to stay a caster the whole way. It is the #4 single build on the Dec 6 count.",
        FROZEN+" On that older count, 41% of Druid leveling orders led in Feral Combat, 33.8% in Balance and 25.2% in Restoration.",
        "Scores are my own ranking from the sources.",
    ],
    'srcs': [
        ["Druid builds (counted Dec 6, window since Nov 25)", "Talents Forever", TF_DRU],
        ["Druid leveling (counted Nov 5, not recounted; pre-launch)", "Talents Forever", TF_DRU_LV],
        ["Druid leveling guide (Dec 4)", "Mobalytics", MOB_DRU],
        ["Feral Druid leveling (updated Dec 2)", "Wowhead Forever", WH_FERAL],
        ["Balance Druid leveling (updated Nov 26)", "Wowhead Forever", WH_BAL],
        ["The Great Cat Spirit (level 20 Cat Form quest)", "Wowhead Forever", WH_CAT],
        ["Hunter and Druid deep dive", "Blizzard", "https://news.blizzard.com/en-us/article/24301515/world-of-warcraft-forever-class-deep-dives-hunter-and-druid"],
    ],
}

# levels 10–19 order notes: Bear Form, and drop unapproved guide names
BEAR_NOTE=("Until 20, Bear Form is the only feral form (Talents Forever; Cat Form is a level 20 quest). "
    "These early Feral points — Ferocity, Feral Instinct, Feral Swiftness — are used in Bear, then the same tree continues when you get Cat Form. "
    "The 9/32/10 order is Talents Forever’s most-used Feral leveling order (41% of 153,705 orders, counted Nov 5; that count is pre-launch and has not been recounted). "
    "On the post-launch builds count (Dec 6, since Nov 25) your 9/32/10 is the #3 single build.")
for o in D['DRUBUILDS'][0]['order']:
    if o.get('lv',99)<=19:
        o['note']=BEAR_NOTE
        o['source']=TF_DRU_LV
    elif 'Zockify' in o.get('note','' ) or 'Azeroth Trail' in o.get('note',''):
        o['note']=("Talents Forever’s most-used Feral leveling order (41% of 153,705 orders, counted Nov 5; pre-launch, not recounted). "
            "On the builds page counted Dec 6 (window since Nov 25) Feral leads 45% and 9/32/10 is the #3 single build.")
        o['source']=TF_DRU

# confirmed Cat Form quest wording (drop the unconfirmed Skyborne-only step name)
for row in D['DRU']:
    if row.get('min')==20:
        row['quest']='The Great Cat Spirit (×3) → Blessings of the Great Cat Spirit → To Darnassus (Cat Form)'
        row['train']='20: Omen of Clarity (passive), Rebirth, Starfire. Cat Form with Claw, Prowl, Rip, Shred (Bear Form is the only feral form until this quest; see Why this build). 22: Soothe Animal'

# ---------- Mage ----------
for b in D['MAGBUILDS']:
    if b['id']=='magA':
        b['blurb']=("Slows and freezes keep enemies away while you cast; Ice Lance (25) hits frozen targets for 300% more. "
            "Stays the default (my pick). Frost still leads Talents Forever’s Dec 6 builds count at 48% of 35,344 plans with 41 or more points since the Oct 28 hotfixes. "
            "The #1 single build on that page is Arcane 34/8/9, not this 5/0/46. Mobalytics (Dec 4) now suggests starting Arcane early and swapping to Frost later if you want.")
    elif b['id']=='magB':
        b['blurb']=("Arcane Blast stacks and Clearcasting for mana. Stays the alternative. "
            "The #1 single Mage build on Talents Forever’s Dec 6 count is Arcane 34/8/9 (this 38/10/3 is a close cousin). "
            "Mobalytics (Dec 4) recommends starting Arcane early — their shown path is 32/16/3 — and swapping to Frost later if you like.")

D['MWHY']={
    'rank': D['MWHY']['rank'],
    'text': [
        "Frost stays the default (my pick) for solo safety: slows and freezes keep enemies off you, and Ice Block and Ice Barrier add escapes.",
        "Talents Forever’s builds page, counted Dec 6, from 35,344 Mage plans with 41 or more points since the Oct 28 hotfixes: Frost 48%, Arcane 28%, Fire 24%. Frost still leads the tree, but the #1 single build is Arcane 34/8/9, then Frost 18/0/33, then Arcane 36/12/3. Your Frost 5/0/46 and Arcane 38/10/3 are not in that top five.",
        "Mobalytics (Dec 4) says Arcane is one of the strongest specs for leveling early on, and Frost becomes competitive later, and recommends starting Arcane (their path is 32/16/3) and swapping to Frost later if you want. That is a fair option, not a required change. Wowhead’s Frost guide was updated Dec 6 and its Arcane guide Dec 5; neither ranks one as stronger. Icy Veins Frost (Nov 17) says Frost is better without dipping into Arcane until later, which is closer to a deep Frost plan like 5/0/46.",
        FROZEN+" On that older count, 46.8% of Mage leveling orders led in Frost, 31.1% in Arcane and 22.1% in Fire.",
        "Wowhead says the first 2 points in Wand Specialization are worth taking early. Talents Forever’s Frost order does not take them, and Talents Forever wins when sources conflict, so the default follows Talents Forever.",
        "Past level 39 Talents Forever has no agreed Frost order, so levels 40–60 are my pick from the talents most Frost builds take there.",
        "Scores are my own ranking from the sources.",
    ],
    'srcs': [
        ["Mage builds (counted Dec 6)", "Talents Forever", TF_MAG],
        ["Mage leveling (counted Nov 5, not recounted; pre-launch)", "Talents Forever", TF_MAG_LV],
        ["Mage leveling guide (Dec 4)", "Mobalytics", MOB_MAG],
        ["Frost Mage leveling (updated Dec 6)", "Wowhead Forever", WH_FROST],
        ["Arcane Mage leveling (updated Dec 5)", "Wowhead Forever", WH_ARC],
        ["Frost Mage leveling (updated Nov 17)", "Icy Veins", IV_FROST],
    ],
}

# ---------- News (one entry per character; no cross-class numbers) ----------
NEWS=[
 A('paladin','2026-12-06','Talents Forever builds (counted Dec 6) and current guides',
   'Ret 12/8/31 is still the #1 Paladin build',
   "Talents Forever’s Paladin builds page, recounted Dec 6 from 37,673 plans with 41 or more points since the Oct 30 hotfixes: Protection 42%, Retribution 35%, Holy 23%. The #1 single build is still Retribution 12/8/31, tagged Leveling. Protection leads the tree split because many Paladins respec to tank at 60. Mobalytics (Dec 4) and Wowhead (Nov 23) still recommend Retribution for solo leveling. Your Ret A stays the default; Prot B stays #2. "
   +FROZEN+" Endgame context only: Warcraft Logs dungeon logs from Nov 28 showed Paladins at 60 as Protection 46.9%, Retribution 33%, Holy 20.1%. That is not a leveling rank.",
   TF_PAL),
 A('warrior','2026-12-06','Talents Forever builds (counted Dec 6) and current guides',
   'Arms is the recommended two-hander path; guides treat Fury as dual-wield',
   "Talents Forever’s Warrior builds page, recounted Dec 6 from 26,505 plans with 41 or more points since the Nov 3 hotfixes: Protection 39%, Fury 38%, Arms 23%. The #1 single build is Protection 7/5/39, then Fury 17/33/0, then Arms 32/18/0. Mobalytics (Dec 4) says Arms for a two-hander and Fury for dual wield. Wowhead’s Fury guide (updated Dec 5) is a dual-wield 11/40/0 build. No current Forever guide backs two-handed Fury as the leveling default. Arms is now marked as the recommended two-hander spec; two-handed Fury stays your option, and you do not need to respec. "
   +FROZEN,
   TF_WAR),
 A('druid','2026-12-06','Talents Forever builds (counted Dec 6, window since Nov 25)',
   'Feral still leads; your 9/32/10 is the #3 build',
   "Talents Forever’s Druid builds page, recounted Dec 6 from 13,183 plans with 41 or more points since the Nov 25 hotfixes (a post-launch window): Feral Combat 45%, Balance 31%, Restoration 24%. Your Feral Cat 9/32/10 is the #3 single build. Mobalytics (Dec 4) ends at 9/31/11, nearly the same. Feral Cat stays the default; Balance 38/0/13 stays the alternative. Until 20 you use this plan in Bear Form — Bear Form is a level 10 quest, and Cat Form is a level 20 quest series (The Great Cat Spirit). "
   +FROZEN,
   TF_DRU),
 A('mage','2026-12-06','Talents Forever builds (counted Dec 6) and Mobalytics Dec 4',
   'Frost still leads the tree; the #1 single build is Arcane 34/8/9',
   "Talents Forever’s Mage builds page, recounted Dec 6 from 35,344 plans with 41 or more points since the Oct 28 hotfixes: Frost 48%, Arcane 28%, Fire 24%. The #1 single build is Arcane 34/8/9. Mobalytics (Dec 4) recommends starting Arcane early (their path is 32/16/3) and swapping to Frost later if you want. Wowhead updated Frost on Dec 6 and Arcane on Dec 5. Frost 5/0/46 stays the default; Arcane 38/10/3 stays the alternative. Starting Arcane early is a fair option, not a required change. "
   +FROZEN,
   TF_MAG),
]
# prepend so they show as newest
D['NEWS']=NEWS+D['NEWS']

D['LOG']=[
    ['v18.2 — Paladin: Ret 12/8/31 still #1 on Talents Forever builds (counted Dec 6); Prot leads the 60 tree split 42%. Mobalytics Dec 4 and Wowhead Nov 23 still recommend Ret.','Updated',TF_PAL,'paladin'],
    ['v18.2 — Warrior: Arms is the recommended two-hander path. Current guides treat Fury as dual-wield; 2H Fury stays your option, no respec. Builds split Dec 6: Prot 39%, Fury 38%, Arms 23%.','Updated',TF_WAR,'warrior'],
    ['v18.2 — Druid: Feral 45% on the post-launch builds count (Dec 6, since Nov 25). Your 9/32/10 is #3; Mobalytics ends at 9/31/11. Until 20 the plan is used in Bear Form.','Updated',TF_DRU,'druid'],
    ['v18.2 — Mage: Frost still 48% of the Dec 6 builds count; the #1 single build is Arcane 34/8/9. Mobalytics Dec 4 suggests starting Arcane early. Frost stays the default.','Updated',TF_MAG,'mage'],
    ['v18.2 — Talents Forever /leveling pages are still the Nov 5 count (plans from Sep 18–Nov 4) and have not been recounted. That window is pre-launch.','Updated','https://talentsforever.com/leveling','shared'],
]+D['LOG']

SRC=[
    ["Paladin builds (counted Dec 6)", "Talents Forever", TF_PAL, "paladin"],
    ["Warrior builds (counted Dec 6)", "Talents Forever", TF_WAR, "warrior"],
    ["Druid builds (counted Dec 6, window since Nov 25)", "Talents Forever", TF_DRU, "druid"],
    ["Mage builds (counted Dec 6)", "Talents Forever", TF_MAG, "mage"],
    ["Paladin leveling guide (Dec 4)", "Mobalytics", MOB_PAL, "paladin"],
    ["Warrior leveling guide (Dec 4)", "Mobalytics", MOB_WAR, "warrior"],
    ["Druid leveling guide (Dec 4)", "Mobalytics", MOB_DRU, "druid"],
    ["Mage leveling guide (Dec 4)", "Mobalytics", MOB_MAG, "mage"],
    ["Retribution Paladin leveling (updated Nov 23)", "Wowhead Forever", WH_RET, "paladin"],
    ["Fury Warrior leveling (updated Dec 5)", "Wowhead Forever", WH_FURY, "warrior"],
    ["Arms Warrior leveling (updated Nov 18)", "Wowhead Forever", WH_ARMS, "warrior"],
    ["Feral Druid leveling (updated Dec 2)", "Wowhead Forever", WH_FERAL, "druid"],
    ["Frost Mage leveling (updated Dec 6)", "Wowhead Forever", WH_FROST, "mage"],
    ["Arcane Mage leveling (updated Dec 5)", "Wowhead Forever", WH_ARC, "mage"],
    ["Level 60 dungeon spec split (logs Nov 28)", "Warcraft Logs via PC Games", WCL_PC, "paladin"],
]
# prepend unique
have={(s[2],s[3]) for s in D['SRC']}
D['SRC']=SRC+[s for s in D['SRC'] if (s[2],s[3]) not in {(x[2],x[3]) for x in SRC}]

D['CHECKED']='2026-12-06, 1:00 PM PST'
D['DATA_V']=20
D['NEW_LABEL']='New since Dec 6'
D['NEW_LABELS']=dict(D.get('NEW_LABELS') or {}, **{'20':'New since Dec 6'})

json.dump(D,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v18.2 data ready')

# ---- v19.1: weekly refresh (Dec 12) lives in data191.py ----
import runpy as _rp191;_rp191.run_path(ROOT+"/build/data191.py")
