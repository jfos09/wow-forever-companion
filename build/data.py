import os;ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import json,re
NC="Not yet confirmed for Forever; check in-game"
def B(a,b,zone,train,talents,quest,upgrade,dungeon): return dict(min=a,max=b,zone=zone,train=train,talents=talents,quest=quest,upgrade=upgrade,dungeon=dungeon)
PAL=[B(1,5,"Elwynn Forest","1: Devotion Aura, Holy Light, Seal of Righteousness. 4: Blessing of Might, Judgement","None yet; talents start at 10","Consecrated Letter (level 1)",NC,"Hall of Thanes from 13"),
B(6,10,"Elwynn Forest","6: Divine Protection, Holy Strike, Seal of the Crusader. 8: Hammer of Justice, Purify. 10: Blessing of Protection, Lay on Hands, Righteous Fury, Seal of Fury","10: Benediction 1/5. 11–14: Deflection 4/5","Tome of Divinity at 12",NC,"Hall of Thanes 13–18"),
B(11,15,"Loch Modan, or Westfall first (humans)","12: Redemption (quest). 14: Blessing of Wisdom","15–17: Conviction 3/3","Tome of Divinity: Redemption",NC,"Hall of Thanes 13–18"),
B(16,20,"Westfall, then Redridge from 18","16: Retribution Aura. 18: Blessing of Freedom. 20: Blessing of Kings, Consecration, Exorcism, Flash of Light","18: Deflection 5/5. 19–20: Improved Judgement 2/2","Tome of Valor at 20","Bastion of Stormwind shield","The Deadmines (end of Westfall)"),
B(21,25,"Redridge, Duskwood (22–26)","22: Concentration Aura, Seal of Justice. 24: Turn Undead","21: Sanctified Judgement 1/3. 22: Seal of Command. 23–24: Sanctified Judgement 3/3. 25: Pursuit of Justice 1/2","Test of Righteousness","Verigan's Fist, a two-handed mace","Excavation Site 24–29"),
B(26,30,"Wetlands (25–29), Hillsbrad and Alterac (28–31)","28: Shadow Resistance Aura. 30: Divine Intervention, Seal of Light","26: Pursuit of Justice 2/2. 27: Sacred Arbiter. 28–30: Two-Handed Weapon Specialization 3/3","None until 40",NC,"City of Dalaran 28–33"),
B(31,35,NC,"32: Frost Resistance Aura. 34: Divine Shield","31–33: Vengeance 3/3. 34: Repentance. 35: Champion of the Light 1/5","None until 40",NC,NC),
B(36,40,"Riverglades from the mid-30s","36: Fire Resistance Aura. 38: Seal of Wisdom. 40: Summon Warhorse (quest)","36–39: Champion of the Light 5/5. 40: Unsealed Wrath (Ret 31 done); Dual Specialization unlocks","Tome of Nobility at 40",NC,"The Drowned City 35–40"),
B(41,45,"Riverglades to the mid-40s","42: Cleanse. 44: Hammer of Wrath","41–45: Divine Strength 5/5 (Holy), then Improved Seals (see Talents tab)","None",NC,"Krol'dok Stronghold 40–45"),
B(46,50,NC,"46: Blessing of Sacrifice. 50: Holy Wrath (now also stuns for 2 sec)","46–50: Improved Seals 5/5 (Holy)","Forging the Mightstone at 50","Holy Mightstone","Alcaz Prison 48–53"),
B(51,55,NC,"52: Greater Blessing of Might. 54: Greater Blessing of Wisdom","51–52: Holy Conduit 2/2. 53–55: Divine Intellect 3/5 (Protection)","The Light and How To Swing It at 54","Royal Seal of Eldre'Thalas","Blackmaw Hold 55–60"),
B(56,60,"Mount Hyjal at 60","60: Greater Blessing of Kings; top ranks","56–57: Divine Intellect 5/5. 58–60: Precision 3/3: target build 12/8/31 complete","Soulforge set quests at 58; Judgment and Redemption (Charger) at 60","Soulforge set","Shaper's Terrace 58–60")]
WAR=[B(1,5,"Dun Morogh","1: Battle Shout, Battle Stance, Heroic Strike. 4: Charge, Rend","None yet; talents start at 10","Vejrek at 10",NC,"Hall of Thanes from 13"),
B(6,10,"Dun Morogh","6: Thunder Clap. 8: Hamstring. 10: Bloodrage, Defensive Stance, Sunder Armor, Taunt","10–12: Improved Rend 3/3","Vejrek: Muren Stormpike in Ironforge","Grey Iron Weapons (optional chain)","Hall of Thanes 13–18, beneath Ironforge"),
B(11,15,"Loch Modan (10–14)","12: Overpower, Shield Bash. 14: Demoralizing Shout, Revenge, Tactical Mastery (keep 10 Rage)","13–14: Deflection 2/5. 15–17: Improved Tactical Mastery 3/3 (only 3 ranks now)","None until 20",NC,"Hall of Thanes 13–18"),
B(16,20,"Westfall (14–20), Redridge from 18","16: Mocking Blow, Shield Block. 18: Disarm. 20: Cleave, Retaliation, Slam, Victory Rush","18–19: spare points (the old order put 5 into Tactical Mastery). 20–21: Improved Overpower 2/2","Fire Hardened Mail at 20","Furen's Favor shield","The Deadmines (end of Westfall)"),
B(21,25,"Redridge, Duskwood (22–26)","22: Intimidating Shout. 24: Execute","22–24: Deep Wounds 3/3. 25: Anger Management","Fire Hardened Hauberk materials (needs Razorfen Kraul)","Fire Hardened Hauberk","Excavation Site 24–29"),
B(26,30,"Wetlands (25–29), Hillsbrad and Alterac (28–31)","26: Challenging Shout. 28: Shield Wall. 30: Berserker Rage, Berserker Stance (quest), Intercept","26–27: Impale 2/2. 28–30: Two-Handed Weapon Specialization 3/3 (6% now)","The Islander, then The Affray",NC,"City of Dalaran 28–33"),
B(31,35,NC,"32: Execute rank 2","31–35: Weaponmaster 5/5","The Windwatcher",NC,NC),
B(36,40,"Riverglades from the mid-30s","36: Whirlwind (hits up to 4, both weapons). 38: Pummel","36: Sweeping Strikes. 37–39: Improved Hamstring 3/3. 40: Mortal Strike; Dual Specialization unlocks","Cyclonian (level-40 elite)","Whirlwind Axe, Sword or Warhammer","The Drowned City 35–40"),
B(41,45,"Riverglades to the mid-40s","Riding at 40: 100g plus a 20g mount (guide sites)","No agreed order past 39; most builds add Cruelty, Bloodthrill, Spearing Strike","None",NC,"Krol'dok Stronghold 40–45"),
B(46,50,NC,"50: Recklessness",NC,"None",NC,"Alcaz Prison 48–53"),
B(51,55,NC,"New ranks",NC,"None",NC,"Blackmaw Hold 55–60"),
B(56,60,"Mount Hyjal at 60","Top ranks",NC,"None",NC,"Shaper's Terrace 58–60")]
MS={"pal":[[6,"Holy Strike"],[10,"Seal of Fury, Righteous Fury, Lay on Hands, first talent"],[12,"Redemption"],[20,"Consecration, Blessing of Kings, Exorcism; Tome of Valor"],[22,"Seal of Command (talent); Verigan's Fist"],[34,"Divine Shield"],[40,"Warhorse plus riding; Unsealed Wrath; Dual Specialization"],[60,"Charger chain"]],
"war":[[10,"Defensive Stance (Vejrek)"],[14,"Tactical Mastery"],[20,"Victory Rush, Slam; Fire Hardened Mail"],[30,"Berserker Stance"],[36,"Whirlwind; Sweeping Strikes"],[40,"Mortal Strike; Whirlwind weapon; riding"],[60,"Level 60"]]}
QS={"pal":[["12","Tome of Divinity","Duthorian Rall in Stormwind, 10 Linen Cloth, resurrect Henze Faulk; teaches Redemption"],["20","Tome of Valor, then Test of Righteousness","Daphne Stilwell in Westfall, then Jordan Stilwell near Ironforge; Sense Undead, Bastion of Stormwind and Verigan's Fist"],["40","Tome of Nobility","Summon Warhorse plus Apprentice Riding"],["50","Forging the Mightstone","Holy Mightstone"],["54","The Light and How To Swing It","Royal Seal of Eldre'Thalas"],["60","Judgment and Redemption","Summon Charger; 150g plus 150g and materials; Scholomance"]],
"war":[["10","Vejrek","Muren Stormpike in Ironforge; Defensive Stance, Taunt, Sunder Armor"],["20","Fire Hardened Mail","Yorus Barleybrew in Lakeshire; the Hauberk needs a Razorfen Kraul drop"],["30","The Islander, then The Affray","Klannoc Macleod on Fray Island; Berserker Stance"],["30–40","The Windwatcher, then Cyclonian","Level-40 elite; Whirlwind Axe, Sword or Warhammer"]]}
def S(*a): return [{"t":x[0],"d":x[1]} for x in a]
ROT={"pal":{"single":[S(("Buff","Blessing of Might (now lasts 1 hour), Devotion Aura"),("Seal once","Seal of Righteousness lasts 30 sec"),("Judge on cooldown","Judgement no longer uses up your seal"),("From 6","Holy Strike every 10 sec")),
S(("Seal","Seal of Command (talent, 22) or Seal of Righteousness"),("Attacks","Judgement every 8 sec with Improved Judgement, plus Holy Strike"),("Mana","Sanctified Judgement 3/3 refunds 60% of the seal's cost on each Judgement"),("Undead or Demons","Exorcism (Undead and Demons only)")),
S(("Seal and attacks","As before; Unsealed Wrath (40) stores your seal so a swap fires it again"),("Finish","Hammer of Wrath (44): 1 sec cast, 1.0 sec faster with Champion of the Light 5/5"),("Note","Sacred Arbiter's Holy Strike refreshes your Judgements"))],
"pack":[S(("If two come","Hammer of Justice one (8), kill the other")),S(("AoE","Consecration (20): full damage to the first 4 enemies only"),("Control","Hammer of Justice; Repentance at 21 points (Humanoids only)")),S(("Control","Repentance plus Hammer of Justice"),("AoE","Consecration; Holy Wrath (50) also stuns Undead and Demons for 2 sec"),("Holy Shield","Protection only"))],
"emerg":["Divine Protection (6), or Divine Shield (34), which now halves your damage instead of slowing swings","Lay on Hands (10): 20 min cooldown, and mana keeps regenerating","Hammer of Justice to stun","Blessing of Protection (10)","No interrupt and no slow"]},
"war":{"single":[S(("Open","Charge, then Rend (Rend claims the mob as soon as it lands)"),("Rage dump","Heroic Strike"),("From 14","Tactical Mastery keeps 10 Rage when you swap stances; 25 with the talent")),
S(("Open","Charge, Rend"),("Fight","Overpower; Bloodthrill gives up to a 20% Overpower chance on Rended targets"),("Slam (20)","15 sec cooldown now"),("After a kill","Victory Rush heals 10%"),("Finish","Execute (24)")),
S(("Open","Charge, Bloodrage"),("Fight","Mortal Strike (6 sec cooldown), Overpower, Rend"),("Rage","Rage now scales with weapon speed (slow two-handers win), crits give double, and armor no longer cuts rage from hits"))],
"pack":[S(("If two come","Thunder Clap: up to 4 targets, 20% slower attacks, 6 sec cooldown"),("Defense","Stoneform")),S(("Weaken","Demoralizing Shout (now 45 sec and stronger), Thunder Clap"),("Damage","Cleave"),("Surrounded","Retaliation (15 min cooldown)")),S(("Weaken","Demoralizing Shout, Thunder Clap"),("Damage","Sweeping Strikes, Whirlwind (4 targets, both weapons), Cleave"))],
"emerg":["Stoneform","Retaliation and Shield Wall (60% for 12 sec): separate 15 min cooldowns","Intimidating Shout (22)","Victory Rush after a kill"]}}
SOLO={"pal":{"down":["Cooked food gives 5% more kill XP while Well Fed","First Aid makes healing potions as well as bandages","Blessings last 1 hour, so rebuff less","Rested XP: inns, or a Leatherworker's Camp Tent"],"skip":["Dalaran attunement only if you'll run the dungeon","All dungeons are optional"],"gold":"Class training from 1 to 60 costs 206–207g in total for every class (Blizzard). The Tome of Nobility gives Warhorse plus riding at 40 for free; the Charger chain asks for 150g twice."},
"war":{"down":["Victory Rush (20) heals 10% after a kill","First Aid makes healing potions as well as bandages","Cooked food gives 5% more kill XP"],"skip":["Cyclonian is a level-40 elite: come back at 40","Razorfen Kraul drop for the Hauberk needs a group","All dungeons are optional"],"gold":"Class training from 1 to 60 costs 206–207g in total (Blizzard). Riding at 40 is 100g plus a 20g mount, with 10% off at Honored (guide sites, not Blizzard)."}}
RACIALS={"Human":["Will to Survive (new): removes all stuns, 3 min cooldown","Perception: stealth detection for 20 sec, 3 min cooldown","Ruthless (new): +1% crit with all spells and attacks (was 2% until Oct 26)","The Human Spirit: +10% Spirit (was 5%)","Removed: Diplomacy, Sword Specialization, Mace Specialization"],
"Dwarf":["Stoneform: removes and grants immunity to bleeds, poison and disease, and 10% less Physical damage for 8 sec; 3 min cooldown","Find Treasure: works alongside other tracking and sometimes finds extra treasure","Artisan's Precision (new, Oct 26): +1% hit, the only racial that gives hit","Big Game Hunter (new): +5% damage against Beasts","Removed: Gun Specialization, Frost Resistance, Earth Fury (beta only)"]}
PROF={"class":{"pal":[["Mining + Blacksmithing","Sharpening Wheel camp feature gives Strength; Lodestone gives melee Attack Power",True],["Herbalism + Alchemy","Mana Well camp feature, which doesn't stack with Blessing of Wisdom",False],["First Aid, Cooking, Fishing","Take all three: healing potions, +5% XP food, Fish Bowl (+8% stats)",False]],
"war":[["Mining + Blacksmithing","Sharpening Wheel gives Strength; Lodestone gives melee Attack Power",True],["Mining + Engineering","Reagent Bot camp feature",False],["First Aid, Cooking, Fishing","Healing potions, XP food, Basic Campfire, Fish Bowl",False]]},
"gold":[["Mining + Skinning","Lodestone (Attack Power) and Camp Chair (2% crit) camp features",True],["Herbalism + Mining","Track both at once; Dwarf Find Treasure doesn't replace them",False],["Herbalism + Skinning","Herbs also feed First Aid's healing potions",False]]}
BR=[["1–20","1–100","Copper (1): starting zones, Westfall, Loch Modan, Redridge","Peacebloom, Silverleaf, Earthroot (1–70): any starting zone","Starting zone, Westfall, Loch Modan"],["21–30","100–150","Tin (65), Silver (75): Redridge, Wetlands, Duskwood, Hillsbrad","Mageroyal, Briarthorn, Stranglekelp (70–115): Loch Modan, Darkshore","Wetlands, Hillsbrad, Ashenvale"],["31–40","150–200","Iron (125), Gold (155): Arathi, Stranglethorn, Alterac, Desolace","Liferoot, Fadeleaf, Goldthorn (150–185): Stranglethorn, Arathi","Desolace, Dustwallow, Stranglethorn, Badlands"],["41–50","200–250","Mithril (175), Truesilver (230): Badlands, Hinterlands, Tanaris","Purple Lotus, Sungrass (210–230): Azshara, Hinterlands, Feralas","Tanaris, Feralas, Hinterlands, Azshara"],["51–60","250–300","Thorium (245 and 275): Un'Goro, Winterspring, Burning Steppes, Silithus","Dreamfoil, Plaguebloom, Black Lotus (270–300): Un'Goro, Eastern Plaguelands, Winterspring","Silithus, Winterspring, Azshara, Un'Goro"]]
DUNG=[["Hall of Thanes","13–18","Beneath Ironforge"],["Ruins of Lordaeron","15–20","Tirisfal (Horde territory); quests need level 15"],["Excavation Site","24–29","Wetlands"],["City of Dalaran","28–33","Alterac; attunement from Southshore"],["The Drowned City","35–40","Off the Stranglethorn coast"],["Krol'dok Stronghold","40–45","Riverglades"],["Alcaz Prison","48–53","Dustwallow Marsh"],["Blackmaw Hold","55–60","Azshara"],["Shaper's Terrace","58–60","Un'Goro Crater"]]
ABOUT=[["What","A permanent, evergreen version of original Azeroth with a level cap of 60; no flying and no level scaling"],["Launch","Nov 4, 2026, 3:00 PM PST; maintenance from 10 AM PST; raids Dec 9; Hardcore later"],["Tuning","Class damage was raised, and so was the health of high-level creatures; no big tuning until the raids open (Blizzard, Nov 2)"],["Cost","Included with a WoW subscription or Game Time; editions are optional"]]
LOG=[["Twist of Light → Unsealed Wrath (31 points, 40, needs Repentance)","Corrected","Blizzard Nov 2 notes; Talents Forever"],["Instrument of Law removed; Champion of the Light 5/5: spell damage up to 60% of Int, Hammer of Wrath cast 1.0 sec faster (was 'instant' here)","Corrected","Talents Forever paladin.json (beta + Nov 2 hotfixes)"],["Holy Conduit moved to Holy (was listed under Retribution)","Corrected","Blizzard Nov 2 notes"],["Vengeance needs Seal of Command, 3 ranks, 5 stacks","Corrected","Blizzard Nov 2 notes; Talents Forever"],["Voice of Truth (listed at 20) removed","Corrected","Blizzard Nov 2 notes"],["Exorcism: Undead and Demons only (another site said any target)","Conflict resolved","Talents Forever tooltip"],["Righteous Fury at 10; Blessings 1 hour; Salvation and Blessing of Light removed","Added","Blizzard Nov 2 notes; Talents Forever"],["Divine Shield halves damage; Holy Wrath stuns; Lay on Hands keeps regen","Added","Talents Forever"],["Ret and Arms point order","Added","talentsforever.com leveling pages"],["Improved Tactical Mastery 3 ranks (25 Rage); Bloodthrill 2 ranks (20%); Two-Handed Weapon Specialization 6%","Corrected","Blizzard Nov 2 notes"],["Rage: crits give double, not 75% more","Conflict resolved","Talents Forever, citing Blizzard's Oct 1 notes (newer than the deep dive)"],["Whirlwind hits with both weapons, no talent; Battle Shout 40% weaker; Demoralizing Shout 45 sec; Shield Wall 60%","Added","Talents Forever"],["Defensive Stance threat 80%; Slam 15 sec cooldown","Added","Blizzard Nov 2 notes"],["Find Treasure finds extra treasure; Earth Fury gone","Added","Talents Forever; Blizzard notes"],["Training costs 206–207g total; spells don't auto-add to bars; faster starting-zone respawns","Added","Blizzard Nov 2 notes"],["Launch-day patch notes","None posted yet","No Nov 4 article on Blizzard News as of this check"],["Riding 100g plus 20g","Still from guide sites only","warcrafttavern.com"],["Paladin data refreshed from paladin.json (generated 2026-11-03; beta build 1.60.1.70753, some numbers from Blizzard's Nov 2 notes): unchanged since v1 except corrections above; Stoneform also grants immunity","Added","talentsforever.com/export/paladin.json"],["Talent tree layout and rank tooltips (this app)","Added","talentsforever.com data export, generated 2026-11-03 (beta build 70753 plus Nov 2 hotfixes)"]]
SRC=[["Paladin changes since Classic","Talents Forever","https://talentsforever.com/paladin/changes"],["Warrior changes since Classic","Talents Forever","https://talentsforever.com/warrior/changes"],["Paladin leveling talent order","Talents Forever","https://talentsforever.com/paladin/leveling"],["Warrior leveling talent order","Talents Forever","https://talentsforever.com/warrior/leveling"],["Racials","Talents Forever","https://talentsforever.com/racials"],["Talent data export (Paladin, Warrior)","Talents Forever","https://talentsforever.com/export/paladin.json"],["Development notes, Nov 2 (Blizzard, mirrored)","Wowhead","https://www.wowhead.com/forever/news/wow-forever-official-development-notes-and-class-tuning-383704"],["Paladin class deep dive","Blizzard News","https://news.blizzard.com/en-us/article/24302099/world-of-warcraft-forever-class-deep-dives-paladin"],["Priest and Warrior class deep dive","Blizzard News","https://news.blizzard.com/en-us/article/24301514/world-of-warcraft-forever-class-deep-dives-priest-and-warrior"],["New dungeons","Blizzard News","https://news.blizzard.com/en-us/article/24301455/explore-the-new-dungeons-of-world-of-warcraft-forever"],["Camping and professions","Blizzard News","https://news.blizzard.com/en-us/article/24301516/gather-around-the-campfire-in-world-of-warcraft-forever"],["Goes live Nov 4","Blizzard News","https://news.blizzard.com/en-us/article/24315820/world-of-warcraft-forever-goes-live-globally-november-4"],["Alliance leveling route","ByteTavern","https://bytetavern.com/wow-forever-leveling-guide/"],["Warrior class quests","Icy Veins","https://www.icy-veins.com/wow-forever/warrior-class-quests"],["Paladin class quests","WoW Forever Codex","https://wowforevercodex.com/classes/paladin/quests"],["Mining guide","WoW Forever Info","https://wowforeverinfo.com/guides/mining/"],["Herbalism by skill and zone","Forever Mastery","https://forevermastery.com/en/professions/herbalism"],["Skinning guide","Elitist Gaming","https://elitistgaming.com/guides/wow-forever-professions/skinning"],["Riding costs","Warcraft Tavern","https://www.warcrafttavern.com/forever/guides/riding/"]]
TOWN=["Train new ranks (spells no longer auto-add to your bars)","Repair","Restock food and bandages","Carry cooked food for the 5% XP buff","Healing potions from First Aid","Respec or change Legacy talents at the class trainer if needed"]
# talent orders: list of (level, talent) from 10..40; spare 18-19 = filler flagged
ORD={"pal":[("Retribution:Benediction",1,"tf"),("Retribution:Deflection",4,"mine"),("Retribution:Conviction",3,"tf"),("Retribution:Deflection",1,"mine"),("Retribution:Improved Judgement",2,"tf"),("Retribution:Sanctified Judgement",1,"mine"),("Retribution:Seal of Command",1,"tf"),("Retribution:Sanctified Judgement",2,"tf"),("Retribution:Pursuit of Justice",2,"tf"),("Retribution:Sacred Arbiter",1,"tf"),("Retribution:Two-Handed Weapon Specialization",3,"mine"),("Retribution:Vengeance",3,"mine"),("Retribution:Repentance",1,"tf"),("Retribution:Champion of the Light",5,"mine"),("Retribution:Unsealed Wrath",1,"tf"),("Holy:Divine Strength",5,"mine"),("Holy:Improved Seals",5,"mine"),("Holy:Holy Conduit",2,"mine"),("Protection:Divine Intellect",5,"mine"),("Protection:Precision",3,"mine")],
"war":[("Arms:Improved Rend",3,"tf"),("Arms:Deflection",2,"tf"),("Arms:Improved Tactical Mastery",3,"tf"),("Arms:Improved Heroic Strike",2,"mine"),("Arms:Improved Overpower",2,"tf"),("Arms:Deep Wounds",3,"tf"),("Arms:Anger Management",1,"tf"),("Arms:Impale",2,"tf"),("Arms:Two-Handed Weapon Specialization",3,"tf"),("Arms:Weaponmaster",5,"tf"),("Arms:Sweeping Strikes",1,"tf"),("Arms:Improved Hamstring",3,"tf"),("Arms:Mortal Strike",1,"tf")]}
def seq(o):
  out=[];lv=10
  for n,k,src in o:
    for _ in range(k): out.append({"lv":lv,"t":n,"src":src}); lv+=1
  return out
TREES={};ABIL={}
for c,cls,names in [("pal","paladin",["Holy","Protection","Retribution"]),("war","warrior",["Arms","Fury","Protection"])]:
  d=json.load(open(ROOT+f"/build/exports/{cls}.json"))
  allt=[x["name"] for x in d["talents"]["trees"]]
  TREES[c]={"cls":cls,"generated":d["generated"],"trees":[]}  # do not copy talents.source into the app (no provenance banners)
  for tn in names:
    t=[x for x in d["talents"]["trees"] if x["name"]==tn][0]
    TREES[c]["trees"].append({"name":tn,"urlIndex":allt.index(tn),"talents":[{"n":x["name"],"r":x["row"],"c":x["col"],"max":x["max"],"req":x.get("req"),"desc":x["desc"],"st":(x.get("classic") or {}).get("status","")} for x in t["talents"]]})
  for k,v in d["spell_desc"].items():
    _,name,rank=k.split("|")
    if not v.get("d"): continue
    m=re.search(r"(\d+)",rank or ""); r=int(m.group(1)) if m else 0
    if name not in ABIL or r<ABIL[name]["rk"]:
      ABIL[name]={"rk":r,"d":v["d"],"lv":v.get("lv",""),"cls":c,"l":" · ".join(" ".join(p for p in x if p) for x in v.get("l",[]))}
  print(c, seq(ORD[c])[-1])
TARGET={"pal":{"name":"Jordan's target build 12/8/31","url":"https://talentsforever.com/paladin/60/050050002-503-51233001201301351-11","code":"050050002-503-51233001201301351-11"}}
import base64,os
IM=json.load(open(ROOT+"/build/iconmap.json"))
TICON={};AICON={}
for k,v in IM.items():
  p=k.split(":")
  if p[0]=="T": TICON[("pal" if p[1]=="paladin" else "war")+"|"+p[2]+":"+p[3]]=v
  elif p[0]=="S": AICON.setdefault(p[2],v)
  elif p[0]=="R": AICON[p[2]]=v
  elif p[0]=="C": AICON["__class_"+p[1]]=v
for cls in ["paladin"]:
  d=json.load(open(ROOT+f"/build/exports/{cls}.json"))
  for fac in d["racials"].values():
    for r in fac:
      if r["race"] in ("Human","Dwarf"):
        for a in r["abilities"]: ABIL[a[0]]={"rk":0,"d":a[1],"lv":"","cls":"race","l":r["race"]+" racial"}
IMG={n:"data:image/jpeg;base64,"+base64.b64encode(open(ROOT+f"/assets/icons/{n}.jpg","rb").read()).decode() for n in set(IM.values())}
BG={k:"data:image/jpeg;base64,"+base64.b64encode(open(ROOT+f"/assets/bg/{f}.jpg","rb").read()).decode() for k,f in [("Retribution","381"),("Holy","382"),("Protection","383"),("Arms","161")]}
DATA=dict(TICON=TICON,AICON=AICON,IMG=IMG,BG=BG,TARGET=TARGET,NC=NC,PAL=PAL,WAR=WAR,MS=MS,QS=QS,ROT=ROT,SOLO=SOLO,RACIALS=RACIALS,PROF=PROF,BR=BR,DUNG=DUNG,ABOUT=ABOUT,LOG=LOG,SRC=SRC,TOWN=TOWN,ORDER={k:seq(v) for k,v in ORD.items()},TREES=TREES,ABIL=ABIL)
json.dump(DATA,open(ROOT+"/build/data.json","w"),ensure_ascii=False)
print(len(ABIL), sorted(ABIL)[:15])

# ---------------- v4: three Paladin target builds ----------------
TF="Talents Forever"
def P(t,k,src,note): return (t,k,src,note)
R,H,PR="Retribution:","Holy:","Protection:"
RET_HEAD=[P(R+"Improved Judgement",2,"cons","wowfdb 15–16; TF top order 20–21; 83% of TF builds take it by 29. Judgement every 8 sec is your main damage before 20"),
 P(R+"Conviction",3,"cons","TF top order (15–19) and wowfdb (17–19). +6% crit; fills rows 1–2 to 10 points so row 3 opens at 20"),
 P(R+"Seal of Command",1,"cons","wowfdb (11th point, level 20); 78% of TF builds. First big spike: slow 2H procs 70% weapon damage"),
 P(R+"Sanctified Judgement",3,"cons","wowfdb 21–23; TF 23–25; topbuilds 15–19; 88% of TF builds. Each Judgement refunds 60% of the Seal's mana"),
 P(R+"Pursuit of Justice",1,"cons","wowfdb 24; the beta video says take it as early as you can (+15% run and mount speed)"),
 P(R+"Sacred Arbiter",1,"cons","wowfdb 25 (row 4 opens at 15 points); TF 28. Holy Strike +20% and refreshes Judgements"),
 P(R+"Pursuit of Justice",1,"cons","wowfdb 26"),
 P(R+"Two-Handed Weapon Specialization",3,"cons","wowfdb 27–29; 83% of TF builds by 39. +6% Holy and Physical damage. Fills rows 1–4 to 20 points by 29"),
 P(R+"Vengeance",3,"cons","TF top order 30–32 (91% of builds). wowfdb puts Repentance at 30 and Vengeance at 31–33. I follow TF: up to +15% damage for 30 sec beats a 6 sec humanoid CC for solo kill speed")]
RET_TAIL=[P(R+"Champion of the Light",5,"cons","wowfdb 35–39; TF 37–39 (3 ranks on the old tree). Spell damage up to 60% of Int; Hammer of Wrath 1.0 sec faster"),
 P(R+"Unsealed Wrath",1,"cons","wowfdb and TF: 40 (row 7 at 30 points; needs Repentance)"),
 P(H+"Divine Strength",5,"cons","wowfdb 43–47; TF (58% of 40–49 builds take it). +10% Strength for direct melee damage"),
 P(H+"Improved Seals",5,"cons","wowfdb 48–52. +15% Seal and Judgement damage"),
 P(H+"Holy Conduit",2,"cons","wowfdb 53–54 (needs 10 Holy points). −40% cost on Consecration, Exorcism and Hammer of Wrath"),
 P(PR+"Divine Intellect",5,"mine","wowfdb puts this at 55–59. Its last point goes into Deflection, not in this build, so Precision 3 replaces it. +10% Int feeds Champion of the Light"),
 P(PR+"Precision",3,"mine","Last because Precision needs 5 points in Protection row 1 first. +3% hit (no TF or wowfdb order covers 58–60 for this build)")]
BUILDS=[
 dict(id="retA",name="Ret 2H (recommended)",short="Ret 2H",split="12/8/31",url="https://talentsforever.com/paladin/60/050050002-503-05233011201301351-11",rank="#1",rot="pal",
  blurb="A slow two-hander with Seal of Command, with Benediction 5/5 for mana. The fastest solo kills with the least downtime.",
  order=[P(R+"Benediction",5,"cons","TF top order, wowfdb, topbuilds and the beta video all agree: 10–14. −10% mana on every instant")]+RET_HEAD+
   [P(R+"Repentance",1,"cons","wowfdb (30) and TF (36). Needed for Unsealed Wrath at 40. A 6 sec CC on a humanoid add"),
    P(R+"Unyielding Faith",1,"mine","Fills row 3 so row 6 opens at 25 points by 34 (wowfdb used Vindication here, which isn't in this build). −15% fear duration")]+RET_TAIL),
 dict(id="retAlt",name="Ret 2H, Deflection variant (your original)",short="Ret 2H Deflection",split="12/8/31",url="https://talentsforever.com/paladin/60/050050002-503-51233001201301351-11",rank="variant",rot="pal",
  blurb="The same build with Deflection 5 and Benediction 1. +5% parry, but instants cost more mana. Most sources prefer Benediction 5.",
  order=[P(R+"Benediction",1,"cons","TF top order and wowfdb both open with Benediction at 10"),
   P(R+"Deflection",4,"mine","Row 2 needs 5 points in row 1. This build has only 1 Benediction point, so Deflection fills 11–14. wowforever.be's level 30 Ret uses Deflection 5 too")]+RET_HEAD+
   [P(R+"Repentance",1,"cons","wowfdb (30) and TF (36). Needed for Unsealed Wrath at 40"),
    P(R+"Deflection",1,"mine","The 5th Deflection point fills row 1 so row 6 opens at 25 points by 34")]+RET_TAIL),
 dict(id="protB",name="Prot Consecration",short="Prot Consecration",split="12/31/8",url="https://talentsforever.com/paladin/60/050050002-05302102213301431-05003-11",rank="#2",rot="palProt",
  blurb="One-hander and shield, Seal of Fury, Consecration on packs of 3–4. Blocks return mana. The safest option, and slower on a single mob.",
  order=[P(PR+"Redoubt",5,"cons","TF Prot top order and wowforever.be both start here. More blocks, so more Shield Specialization mana later"),
   P(PR+"Precision",3,"cons","TF Prot top order (Precision ×3 second) and wowforever.be. +3% hit"),
   P(PR+"Sacred Duty",2,"cons","wowforever.be (2/2). Taken at 18–19 so rows 1–2 hold 10 points when Bulwark opens at 20. Shorter Divine Protection and Bulwark cooldowns"),
   P(PR+"Templar's Bulwark",1,"mine","At 20, as soon as row 3 opens: an absorb worth 100% of your health is the biggest safety spike (TF's old order took it at about 32, before the Oct 30 tree change)"),
   P(PR+"Shield Specialization",2,"cons","TF and wowforever.be. Blocks restore 4% of max mana: the Prot mana engine"),
   P(PR+"Toughness",2,"cons","wowforever.be (2/5). Fills row 3 so row 4 opens at 15 points by 25"),
   P(PR+"Swift Judgement",1,"cons","wowforever.be; TF. A free extra Judgement (a second taunt on Seal of Fury)"),
   P(PR+"Improved Righteous Fury",3,"cons","wowforever.be and TF (70% of builds). −9% damage taken"),
   P(PR+"Anticipation",1,"mine","Opens row 5 at 20 points by 29 so Holy Shield lands at 30"),
   P(PR+"Holy Shield",1,"mine","At 30, the first level row 5 can open (TF's old order had it later, on the old tree). +30% block means more mana and Reckoning procs"),
   P(PR+"Reckoning",4,"cons","wowforever.be (4/5) and TF (Reckoning ×4). Extra attacks after blocks"),
   P(PR+"Iron Creed",3,"cons","TF Prot order (on the old 5-rank tree). −6% damage taken after Holy Strike"),
   P(PR+"Anticipation",2,"mine","Takes row 6 to 30 points so Shieldsworn opens at 40"),
   P(PR+"Shieldsworn",1,"mine","At 40. Holy Strike every 6 sec triggers Holy Shield and Shield Specialization. Untested: the beta stopped at 30"),
   P(R+"Benediction",5,"mine","After Prot 31, mana first: −10% on Consecration, Judgement and Holy Strike, with no prerequisite"),
   P(H+"Divine Strength",5,"mine","Holy row 1, and Improved Seals (row 2) needs 5 Holy points first. +10% Strength"),
   P(H+"Improved Seals",5,"mine","+15% Seal and Judgement damage. Holy now has 10 points, so Holy Conduit opens"),
   P(H+"Holy Conduit",2,"mine","−40% Consecration cost"),
   P(R+"Sanctified Judgement",3,"mine","Last: a small mana refund on Judgement")])]
for b in BUILDS: b["order"]=[dict(o,src=s,note=n) for o,(t,k,s,n) in zip(seq([(t,k,s) for t,k,s,n in b["order"]]),[x for x in b["order"] for _ in range(x[1])])]
ROT["palProt"]={"single":[S(("Buff","Blessing of Might or Kings, Devotion Aura"),("Seal","Seal of Righteousness, or Seal of Fury from 10 (with a shield, each swing grants a small absorb)"),("Attacks","Judgement and Holy Strike on cooldown")),
 S(("Buff","Blessing of Kings, Retribution or Devotion Aura, Righteous Fury"),("Seal","Seal of Fury (shield on)"),("Pull","Judgement as you run in"),("Attacks","Consecration in melee, Holy Strike, Judgement and Swift Judgement (25) on cooldown"),("Mana","Blocks restore 4% of max mana (Shield Specialization), once every 3 sec"),("From 30","Holy Shield on cooldown")),
 S(("Seal and attacks","As before. Shieldsworn (40): Holy Strike every 6 sec also procs Holy Shield and Shield Specialization"),("Finish","Hammer of Wrath (44); Exorcism on Undead and Demons"))],
 "pack":[S(("Two mobs","Fight them; Hammer of Justice one")),S(("Gather","Pull 3–4 mobs: Consecration does full damage to the first 4 only"),("Then","Consecration, Holy Shield, Holy Strike, Judgement"),("Danger","Templar's Bulwark (20): an absorb worth 100% of your health for 8 sec")),S(("Gather","Pull 3–4, Consecration, Holy Shield"),("Undead or Demons","Holy Wrath (50) stuns them for 2 sec"),("Danger","Bulwark, then Divine Shield once Forbearance ends"))],
 "emerg":["Templar's Bulwark (talent, 20): absorb worth 100% of your health; applies Forbearance","Divine Protection or Divine Shield (34); Sacred Duty takes 60 sec off their cooldowns","Lay on Hands: 20 min cooldown","Hammer of Justice to stun"]}
WHY={"rank":[["#1 Ret 2H","Kill speed 5, downtime 4, safety 3, gear dependence 2, ease 4 = 18"],["#2 Prot Consecration","Kill speed 3, downtime 3, safety 5, gear dependence 4, ease 3 = 18"]],
 "text":["Both builds score 18/25. Ret wins the tie because kill speed and downtime decide how fast you level, so they carry more weight.","Ret #1: every guide (wowfdb, mobalytics, theforeverguides, wowforever.be) calls Ret the leveling spec, and 12/8/31 is Talents Forever's most-planned Paladin build.","Prot #2: the safest option (Templar's Bulwark, mana from blocks, absorbs) and good on packs of 3–4, but slower on a single mob.","Caveat: the beta stopped at level 30, so everything from 30 to 60 comes from talent text, not play. Launch is Nov 4, 3 PM PST."]}
DATA["BUILDS"]=BUILDS;DATA["ROT"]=ROT;DATA["WHY"]=WHY
DATA["ORDER"]["pal"]=BUILDS[0]["order"];DATA["TARGET"]={"pal":{"name":BUILDS[0]["name"]+" "+BUILDS[0]["split"],"url":BUILDS[0]["url"]}}
DATA["SRC"]=DATA["SRC"]+[["Ret leveling order 1–60","WoW Forever DB","https://wowfdb.com/classes/paladin/retribution/leveling/"],["Paladin leveling builds to 30","wowforever.be","https://wowforever.be/guides/paladin-leveling/"],["Paladin leveling guide","Mobalytics","https://mobalytics.gg/wow-forever/classes/paladin-leveling-guide"],["Paladin leveling","Forever Guides","https://theforeverguides.com/classes/paladin/leveling/"],["Ret talent order","TopBuilds","https://topbuilds.gg/wow-forever/paladin/retribution/"]]
json.dump(DATA,open(ROOT+"/build/data.json","w"),ensure_ascii=False)
for b in BUILDS: print(b["id"],len(b["order"]),b["order"][0]["lv"],b["order"][-1]["lv"])

# ---------------- v5: scope tags (paladin, warrior, human, dwarf, shared) ----------------
LOGS=["paladin"]*8+[None,"warrior","warrior","warrior","warrior","dwarf","shared","shared","shared",None,"shared"]
newlog=[]
for r,sc in zip(LOG,LOGS):
  if r[0]=="Ret and Arms point order": newlog+= [["Ret point order",r[1],r[2],"paladin"],["Arms point order",r[1],r[2],"warrior"]]
  elif r[0].startswith("Paladin data refreshed"): newlog+=[[r[0].replace("; Stoneform also grants immunity",""),r[1],r[2],"paladin"],["Stoneform also grants immunity to bleeds, poison and disease","Added",r[2],"dwarf"]]
  else: newlog.append(r+[sc])
assert all(len(x)==4 and x[3] for x in newlog)
SS={0:"paladin",2:"paladin",7:"paladin",14:"paladin",1:"warrior",3:"warrior",8:"warrior",13:"warrior"}
newsrc=[]
for i,s in enumerate(DATA["SRC"]):
  if s[0]=="Talent data export (Paladin, Warrior)": newsrc+=[["Talent data export (Paladin)",s[1],s[2],"paladin"],["Talent data export (Warrior)",s[1],"https://talentsforever.com/export/warrior.json","warrior"]]
  else: newsrc.append(s+[SS.get(i,"paladin" if i>=19 else "shared")])
G=[["Mining + Skinning","Lodestone (Attack Power) and Camp Chair (2% crit) camp features",True,"shared"],["Herbalism + Mining","Track both at once",False,"shared"],["Herbalism + Mining (Dwarf)","Find Treasure doesn't replace herb or mineral tracking",False,"dwarf"],["Herbalism + Skinning","Herbs also feed First Aid's healing potions",False,"shared"]]
DATA["LOG"]=newlog;DATA["SRC"]=newsrc;DATA["PROF"]["gold"]=G
DATA["RACE"]={"pal":"Human","war":"Dwarf"};DATA["SCOPE"]={"pal":["shared","paladin","human"],"war":["shared","warrior","dwarf"]}
DATA["BOTH"]="Mail gear and materials between your characters, and keep a shared bank list in each character's notes."
json.dump(DATA,open(ROOT+"/build/data.json","w"),ensure_ascii=False)
print("v5 scopes",len(newlog),len(newsrc))

# ---------------- v6: profession paths, fact-checked per character ----------------
BZ="https://news.blizzard.com/en-us/article/24301516/gather-around-the-campfire-in-world-of-warcraft-forever"
GC="https://goldcap.gg/forever/us/camping";WD="https://wowdb.wiki/forever/camping"
WT="https://www.warcrafttavern.com/forever/guides/herbalism/";TL="https://wowforevertierlist.com/professions/herbalism"
FC="https://foreverchanges.pro/professions/cooking";RC="https://talentsforever.com/racials";PC="https://talentsforever.com/paladin/changes"
CAMP=[("Camp features need a Basic Campfire (Cooking skill 1) nearby. Sit or craft at the camp for 1 minute to get the buffs. All camp features share a 1 hour cooldown.",BZ),
      ("The first camp item for each profession comes at skill 20, from a starting-zone quest or the profession trainer. Items at skill 140 and above drop in dungeons and raids.",BZ)]
SEC=[("Cooking: 103 Forever dishes add 5% more experience from kills while Well Fed (15 min). Quest experience is unchanged.",FC),
     ("First Aid: the First Aid Kit camp feature (skill 20) gives +3 to +56 Stamina by level and doesn't stack with Power Word: Fortitude.",BZ),
     ("Fishing: the Fishing Bowl camp feature (skill 20) gives +8% stats.",BZ)]
PATHS={
 "pal":{"class":dict(pair="Mining + Blacksmithing",why=["Blacksmithing's Sharpening Wheel gives +6 to +34 Strength by level and only overlaps with a Shaman's Strength of Earth Totem, so it stacks with your Blessings.","Mining's Lodestone gives +12 to +90 melee Attack Power by level but doesn't stack with Blessing of Might. You can only keep one of your Blessings on yourself, so the Lodestone is your Attack Power when you run Blessing of Kings or Wisdom.","Mining supplies Blacksmithing's ore and bars: the Lodestone itself costs 1 Rough Stone and 1 Copper Bar."],
   milestones=[("Skill 1 (Cooking)","Basic Campfire: holds up to 3 camp features"),("Skill 20","Lodestone (quest) and Sharpening Wheel"),("Mining 140","Rock Garden (blueprint, dungeon drop): spawns a common mining node over time and includes the Lodestone buff"),("Mining 300","Molten Foundry: includes the Lodestone buff")],
   benefits=[("Sharpening Wheel: +6–34 Strength (level dependent), doesn't stack with Strength of Earth Totem",BZ),("Lodestone: +12/20/32/49/67/90 melee Attack Power by level, doesn't stack with Blessing of Might",GC),("Rock Garden: Mining 140, spawns a common mining node over time",WD)],
   alt="Paladin-specific: the Mana Well (Alchemy) doesn't stack with Blessing of Wisdom and the Fishing Bowl doesn't stack with Blessing of Kings. Each adds something only when you aren't running that Blessing yourself.",
   unconf=["Blacksmithing armor and weapon recipes worth crafting while leveling: no Forever recipe list confirmed","Trainer level requirements for Journeyman, Expert and Artisan"],scope="paladin"),
  "gold":dict(pair="Mining + Skinning",why=["Two gathering professions with no tracking conflict: Skinning needs no tracker, and Find Herbs can't run at the same time as Find Minerals in Forever.","You still get class value from your camp: the Lodestone (Attack Power) and Skinning's Camp Chair (+2% crit with spells and attacks).","The Camp Chair costs 3 Light Leather and 2 Simple Wood, so Skinning supplies it."],
   milestones=[("Skill 20","Lodestone (Mining) and Camp Chair (Skinning), both learned from a quest"),("Mining 140","Rock Garden blueprint: spawns a common mining node over time"),("Skinning 140","Field Guide (blueprint)")],
   benefits=[("Camp Chair: +2% crit with all spells and attacks, doesn't stack with Moonkin Aura",BZ),("Find Herbs and Find Minerals can't be tracked at the same time",WT),("Lodestone: up to +90 melee Attack Power",GC)],
   alt="Gold per hour and auction prices: not yet confirmed for Forever; check your realm's auction house.",
   unconf=["Ore, leather and herb prices on launch realms","Which ores and zones match which skill levels in Forever (Classic's table isn't confirmed)"],scope="paladin")},
 "war":{"class":dict(pair="Mining + Blacksmithing",why=["Both camp features give a Warrior melee stats: the Lodestone gives +12 to +90 Attack Power and the Sharpening Wheel +6 to +34 Strength, both by level.","Playing solo, no other player's buff overlaps them.","Mining supplies Blacksmithing's ore and bars."],
   milestones=[("Skill 1 (Cooking)","Basic Campfire: holds up to 3 camp features"),("Skill 20","Lodestone (quest) and Sharpening Wheel"),("Mining 140","Rock Garden (blueprint, dungeon drop)"),("Mining 300","Molten Foundry")],
   benefits=[("Lodestone: +12/20/32/49/67/90 melee Attack Power by level",GC),("Sharpening Wheel: +6–34 Strength (level dependent)",BZ),("Rock Garden: Mining 140, spawns a common mining node over time",WD)],
   alt="Alternative for leveling speed: Skinning + Leatherworking gives the Camp Chair (+2% crit) and the Camp Tent, which tops your rested experience up to 5% of a level.",
   unconf=["Blacksmithing armor and weapon recipes worth crafting while leveling: no Forever recipe list confirmed","Trainer level requirements for Journeyman, Expert and Artisan"],scope="warrior"),
  "gold":dict(pair="Herbalism + Skinning",why=["Dwarf: Find Herbs runs together with the Find Treasure racial in Forever, so you see herbs and treasure at once.","Big Game Hunter (+5% damage against Beasts) helps on the beasts you skin. That's an inference from the racial, not a tested gold rate.","Skinning needs no tracker, so nothing clashes with Find Herbs. Skinning's Camp Chair (+2% crit) helps a Warrior too."],
   milestones=[("Skill 20","Incense Candle (Herbalism) and Camp Chair (Skinning)"),("Herbalism 140","Greenhouse (blueprint): grows herbs from seeds you plant"),("Herbalism 300","Seed Hybridizer")],
   benefits=[("Find Herbs works alongside Find Treasure, but not alongside Find Minerals",WT),("Big Game Hunter: damage against Beasts +5%",RC),("Find Treasure: treasure on the minimap, and sometimes more treasure found",RC),("Greenhouse: Herbalism 140, grows herbs over time from seeds",GC),("Camp Chair: +2% crit with all spells and attacks",BZ)],
   alt="The Incense Candle's Intellect does little for a Warrior. Gold per hour: not yet confirmed for Forever.",
   unconf=["Herb and leather prices on launch realms","Whether Find Treasure also runs alongside Find Minerals","First Aid using herbs (reported by one beta source only)"],scope="dwarf")}}
DATA["PATHS"]=PATHS;DATA["PCAMP"]=CAMP;DATA["PSEC"]=SEC
# fixes elsewhere
for c in ("pal","war"):
  DATA["SOLO"][c]["down"]=[("First Aid's First Aid Kit camp feature gives Stamina; bandages heal between pulls" if "First Aid" in x else "Cooked Forever food gives 5% more kill XP while Well Fed (15 min)" if "Cooked" in x else x) for x in DATA["SOLO"][c]["down"]]
DATA["TOWN"]=[("Bandages (First Aid)" if "First Aid" in x else x) for x in DATA["TOWN"]]
DATA["LOG"]+= [["First Aid makes healing potions → wrong. First Aid makes bandages; the First Aid Kit camp feature gives Stamina, and Toxin Study (skill 140) contains healing potions","Corrected",BZ+" ; "+WD,"shared"],
 ["Herbalism + Mining 'track both at once' → wrong: Find Herbs can't run with Find Minerals","Corrected",WT,"shared"],
 ["'Fish Bowl' → Fishing Bowl (+8% stats, doesn't stack with Blessing of Kings)","Corrected",BZ,"paladin"],["'Fish Bowl' → Fishing Bowl (+8% stats)","Corrected",BZ,"warrior"],
 ["Lodestone doesn't stack with Blessing of Might: only useful to a Paladin who self-buffs another Blessing","Corrected",GC,"paladin"],
 ["Gathering skill and zone table, and rank skill and level gates: Classic values, not confirmed for Forever; removed","Unconfirmed","—","shared"],
 ["Engineering Reagent Bot (sells reagents) dropped as a Warrior class pick: Warriors use no reagents","Corrected",BZ,"warrior"],
 ["Find Herbs works with Find Treasure","Added",WT,"dwarf"]]
DATA["SRC"]+= [["Camping and camp features (sample table)","Blizzard News",BZ,"shared"],["Camp buffs by level","goldcap.gg",GC,"shared"],["Camping planner","wowdb.wiki",WD,"shared"],["Herbalism, tracking changes","Warcraft Tavern",WT,"shared"],["Cooking: XP food","Forever Changes",FC,"shared"]]
json.dump(DATA,open(ROOT+"/build/data.json","w"),ensure_ascii=False)
print("v6 paths ok")

# ---------------- v7: launch-week audit, checked 7 Nov 2026 ----------------
import hashlib
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-6-2026'
WH='https://www.wowhead.com/forever/guide/classes/paladin/retribution/dps-leveling-tips'
WA='https://wowhandbook.com/classes/warrior/leveling/'
WF='https://wowforever.be/guides/warrior-leveling/'
AH='https://ahledger.com/wow-forever/launch-week'
FA='https://wowfdb.com/professions/first-aid/recipes/'
FAR='https://foreverchanges.pro/professions/first-aid'
CON='https://us.forums.blizzard.com/en/wow/t/paladin-consecration-bugged-again/2403430'
SHI='https://us.forums.blizzard.com/en/wow/t/is-shield-spec-bugged-for-prot-paladins/2404010'
UNS='https://us.forums.blizzard.com/en/wow/t/anyone-tried-unsealed-wrath-yet/2403394'
SHA='https://us.forums.blizzard.com/en/wow/t/warrior-battle-shout/2403984'
CHECK='2026-11-07, 7:19 AM PST'
def article(scope,date,status,title,text,url):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url)
NEWS=[
 article('shared','2026-11-06','Blizzard confirmed','The first live fixes, not a new expansion','No new leveling zone, dungeon or level-cap increase was announced in the Nov 5–6 hotfix list reviewed here. Fixes include The Drowned City entrance, erroneous disengages there and in Blackmaw Hold, and Zaetar’s Spirit spawning in Maraudon.',HF),
 article('shared','2026-11-06','Blizzard confirmed','Legacy and quest reliability','Quick and the Dead and crowd-control duration display were fixed. Pelluk spawning, Riverglades party quest drops and Krek loot were corrected; Never Saddle on Quality spawns/drops are more plentiful. The Sleeper Has Awakened now starts you with the Horn of Awakening.',HF),
 article('shared','2026-11-06','Blizzard confirmed','Tanning Rack now requires skill 125','Leatherworking Tanning Rack requirement lowered from 140 to 125, with skill-ups shifted down by 15. This is an exception to the old blanket 140-skill camp tier description. Rough Wolf Pelts cancels when Skinning is unlearned.',HF),
 article('shared','2026-11-05','Blizzard confirmed','Temporary farms already changed','Mild Spices vendor resale is 1 copper, down from 2. Dustwallow Marsh murloc respawns were corrected. Do not plan a permanent income stream around accelerated spawns or vendor-price loops.',HF),
 article('paladin','2026-11-07','Audit / inference','Ret remains the default; no forced respec','The reviewed Nov 5–6 Blizzard list contains no direct Paladin talent or damage tuning. The fresh export has unchanged rank caps, rows and prerequisites for A, A-alt and B. All three targets remain valid. Planner popularity is not a live performance ranking.', 'https://talentsforever.com/paladin/changes'),
 article('paladin','2026-11-04','Guide recommendation','Earlier sustain and movement','Wowhead’s launch guide spends 17–19 in Sanctified Judgement, 20 in Seal of Command and 21–22 in Pursuit of Justice, before Conviction. v7 adopts that order for A and adapts it for A-alt: refunds earlier and less walking suit deliberate solo questing. Both endpoints remain 12/8/31. The guide’s 14/6/31 endpoint is a different option, not evidence your build is invalid.',WH),
 article('paladin','2026-11-06','Community report — unconfirmed','Prot caution: damage and mana reports','One bug report says rank-1 Consecration gives its enhanced damage to only one target, not four; another player suspects poor Shield Specialization mana returns. Neither was acknowledged as fixed in the reviewed Blizzard notes. Keep B for safety preference, not a promise of fast AoE leveling. Test small pulls and your combat log before risking a pack.',CON),
 article('paladin','2026-11-06','Community report — unconfirmed','Shield mana report source','The Deadmines report has no controlled block/mana log and does not establish a bug. The intended talent still returns 4% maximum mana per qualifying block, once every 3 seconds. Do not overwrite its tooltip with this report.',SHI),
 article('paladin','2026-11-06','Evidence limit','Unsealed Wrath still lacks a controlled live comparison','The forum thread asking for experiences offers no measured kill-time comparison. Wowhead describes storing 2–3 Seal of Command stacks then switching to Seal of Righteousness, but the amount of benefit versus swap mana remains gear-dependent. Beta stopped at 30; that is a historical limit, not today’s live cap.',UNS),
 article('warrior','2026-11-06','Blizzard confirmed','Reckless Swings triggers Gore Drinker','Blizzard corrected the Reckless Swings tooltip to mention Gore Drinker. This is a tooltip fix, not an announced new damage buff or heal-value increase. v7 preserves the export text and shows this newer official clarification alongside it.',HF),
 article('warrior','2026-11-06','Blizzard confirmed','Dun Morogh fixes','Grol’bolar Quarry troggs no longer respawn too quickly; Ammo for Rumbleshot loot visibility after another player interacts was fixed. Do not depend on the old quarry hyper-spawn rate.',HF),
 article('warrior','2026-11-07','Guide comparison / inference','Arms or two-handed Fury, not one universal winner','Keep Arms as the familiar default. v7 brings Bloodthrill online at 30–31 and Improved Slam at 38–39, then Mortal Strike at 40. It adds a complete 20/31/0 two-handed Fury alternative with Bloodthirst at 40; off-hand talents are intentionally omitted. Different guides favor Arms, Fury or a shield start; none supplies a controlled live solo race for these exact builds.',WA),
 article('warrior','2026-11-06','Community report + export','Battle Shout remains a maintenance buff','Players ask for a longer duration; that is not a hotfix. The export still says 3 minutes. Keep refreshing it. Booming Voice changes reach and Rage cost, not duration.',SHA),
 article('shared','2026-11-07','Research coverage','What was and was not found','Checked Blizzard’s combined Nov 5–6 list, fresh class exports, launch guides, dated official-forum reports, Reddit search and public X search. Reddit hits were mostly beta discussions, and public X search returned no usable dated leveling evidence. No verified Nov 7 class tuning was found in the official material reviewed; this is a bounded snapshot, not live monitoring.',HF)
]
WEEKLY='https://news.blizzard.com/en-us/article/24316097/the-adventure-begins-in-wow-forever-stay-connected-with-discord-and-taldramir-takes-shape-in-wow-weekly'
NEWS.append(article('shared','2026-11-06','Blizzard confirmed — launch features','Explore at your pace; optional launch event','The weekly update highlights refined gamepad support and Discord account linking/guild-chat mirroring. The Pouch of Violet Dust stream-drop toy is temporary: Nov 4–12, both endpoints 4:30 PM PST; it is removed after the Launch Celebration. This is optional, not a leveling requirement or a newly added leveling zone. No particular XP or combat bonus is claimed here.',WEEKLY))
DATA['NEWS']=NEWS;DATA['CHECKED']=CHECK
# Correct obsolete future tense and unsupported blanket claims.
DATA['WHY']['text']=[x for x in DATA['WHY']['text'] if not x.startswith('Caveat:')]
DATA['WHY']['text']+=['Evidence update (7 Nov): the beta stopped at 30, but live play now reaches beyond it. These scores remain subjective estimates, not measured launch-week rankings. Ret stays #1; the two Prot bug reports are unconfirmed.']
DATA['WHY']['text']=[x.replace('every guide (wowfdb, mobalytics, theforeverguides, wowforever.be) calls Ret the leveling spec','the reviewed launch guide recommends Ret for solo leveling') for x in DATA['WHY']['text']]
DATA['WHY']['text']=[('Prot #2: the defensive toolkit favors safety and controlled small packs. Live damage/mana reports are unconfirmed; no large-pull speed advantage is promised.' if x.startswith('Prot #2:') else x) for x in DATA['WHY']['text']]
# Paladin first 40 points: launch guide, preserving each exact target.
R='Retribution:';A='Arms:';F='Fury:'
head=[(R+'Benediction',5),(R+'Improved Judgement',2),(R+'Sanctified Judgement',3),(R+'Seal of Command',1),(R+'Pursuit of Justice',2),(R+'Conviction',2),(R+'Sacred Arbiter',1),(R+'Two-Handed Weapon Specialization',3),(R+'Conviction',1),(R+'Vengeance',3),(R+'Repentance',1),(R+'Unyielding Faith',1),(R+'Champion of the Light',5),(R+'Unsealed Wrath',1)]
for b in DATA['BUILDS']:
 if b['id']=='protB':
  b['blurb']+=' Live caution: Consecration and Shield Specialization have unconfirmed Nov 6 bug reports; avoid oversized pulls.'
  continue
 hh=list(head)
 if b['id']=='retAlt':hh=[(R+'Benediction',1),(R+'Deflection',4)]+hh[1:];hh=[(R+'Deflection' if t==R+'Unyielding Faith' else t,k) for t,k in hh]
 arr=seq([(t,k,'cons') for t,k in hh])
 for p in arr:
  p['note']='Launch-guide order (Wowhead, 4 Nov), checked against the export. Refunds at 17–19 and run speed at 21–22 take priority over early crit. Endpoint unchanged.'
  p['source']=WH
  if b['id']=='retAlt' and (p['lv'] in range(11,15) or p['lv']==34):p['src']='mine';p['note']='Preserve your Deflection target; this replaces the launch guide’s Benediction/Unyielding Faith point(s).'
 b['order']=arr+[dict(p) for p in b['order'] if p['lv']>40]
# build full Warrior plans, validated in tests with the exact export order.
def wseq(groups,reason):
 arr=seq([(t,k,'mine') for t,k in groups])
 for p in arr:p.update(note=reason,source=WA)
 return arr
arms=[(A+'Improved Rend',3),(A+'Deflection',2),(A+'Improved Tactical Mastery',3),(A+'Improved Overpower',2),(A+'Deep Wounds',3),(A+'Anger Management',1),(A+'Improved Heroic Strike',1),(A+'Two-Handed Weapon Specialization',3),(A+'Impale',2),(A+'Bloodthrill',2),(A+'Sweeping Strikes',1),(A+'Weaponmaster',5),(A+'Improved Slam',2),(A+'Mortal Strike',1),(F+'Cruelty',5),(F+'Lingering Rage',5),(F+'Enrage',5),(F+'Improved Execute',2),(F+'Blood Craze',3)]
fury=[(F+'Cruelty',5),(F+'Unbridled Wrath',5),(F+'Blood Craze',3),(F+'Enrage',5),(F+'Reckless Swings',1),(F+'Improved Execute',1),(F+'Improved Berserker Rage',2),(F+'Death Wish',1),(F+'Gore Drinker',2),(F+'Improved Whirlwind',2),(F+'Flurry',3),(F+'Bloodthirst',1),(A+'Deflection',3),(A+'Improved Rend',3),(A+'Improved Tactical Mastery',3),(A+'Improved Overpower',2),(A+'Anger Management',1),(A+'Deep Wounds',3),(A+'Two-Handed Weapon Specialization',3),(A+'Impale',2)]
wb=[dict(id='arms',name='Arms 2H (default)',short='Arms 2H',split='31/20/0',rank='Default',rot='war',blurb='One slow two-hander. Rend enables Bloodthrill/Overpower, Sweeping Strikes helps two-target pulls. Complete 10–60 plan; no respec required.',order=wseq(arms,'My solo adaptation of the current Arms toolkit and the guide’s 31/20/0 endpoint. Bloodthrill at 30–31; Sweeping Strikes 32; Improved Slam 38–39; Mortal Strike 40. Not a measured live-best order.')),
 dict(id='fury2h',name='Fury 2H (alternative)',short='Fury 2H',split='20/31/0',rank='Alternative',rot='warFury',blurb='One slow two-hander, no off-hand talents. Fury sustain and Flurry before Bloodthirst at 40; Arms utility afterward. Compare your own breaks and kill times rather than assuming it is faster.',order=wseq(fury,'Adapted from wowhandbook two-handed Fury: Reckless Swings replaces one Improved Execute point (28) for controllable Rage and the official Gore Drinker interaction. All other milestones follow its plan.'))]
wt=json.load(open(ROOT+'/build/exports/warrior.json'))['talents']['trees']
for b in wb:
 tal={}
 for p in b['order']:tal[p['t']]=tal.get(p['t'],0)+1
 seg=[''.join(str(tal.get(tr['name']+':'+t['name'],0)) for t in tr['talents']).rstrip('0') for tr in wt]
 b['url']='https://talentsforever.com/warrior/60/'+'-'.join(seg)+'-12'
DATA['WARBUILDS']=wb;DATA['ORDER']['war']=wb[0]['order'];DATA['ORDER']['pal']=DATA['BUILDS'][0]['order']
DATA['ROT']['warFury']={'single':[S(('Prepare','Battle Shout; use a slow two-hander'),('Open','Charge, Rend if it will live long enough; spend spare Rage on Heroic Strike')),
 S(('Survive','Victory Rush after an eligible kill from 20; keep Battle Shout up (3 min)'),('Rage','Bloodrage; Reckless Swings once talented. Inspect the live health cost before use; the Nov 2 official notes specified 25% base health. The export’s missing cost line is not proof it is free.'),('Cooldowns','Death Wish adds damage taken; do not use recklessly on a difficult solo pull')),
 S(('Priority','Bloodthirst on cooldown, Overpower when available (Battle Stance), Whirlwind from 36 when Rage permits'),('Sustain','Victory Rush; Gore Drinker heals 1% max health on each of the next 3 attacks at 2/2 after its triggers. Reckless Swings is a trigger per Blizzard Nov 6.'),('Rage dump','Heroic Strike only when you have excess Rage; Execute under 20% if worthwhile'))],
 'pack':[S(('Small pulls','One enemy until comfortable; Hamstring to escape')),S(('Caution','Whirlwind is trained at 36. Berserker Stance and Death Wish increase damage taken. Pull one or two, not an untested giant pack')),S(('AoE','Whirlwind hits with both equipped weapons at up to four enemies; this build uses only one weapon. Cleave spends spare Rage. No off-hand bonus is claimed'))], 'emerg':DATA['ROT']['war']['emerg']}
DATA['WWHY']=['Arms remains the familiar solo default, not a proven launch-week winner. Bloodthrill and Improved Slam replace the old order’s late control filler.','Two-handed Fury is a real alternative: no second weapon dependency, Bloodthirst at 40, Flurry, Gore Drinker sustain. New live tooltip clarification supports Reckless Swings as a heal trigger.','Dual-wield Fury: Furious Precision affects only the off hand (+10% at 3/3); Dual Wield Specialization adds off-hand damage and Rage. Needs two good weapons; the reviewed guide delays Bloodthirst to 49 for extra side talents. A guide’s delay is not a level requirement.','Sources disagree: wowforever.be favors Arms; wowhandbook favors shield-based leveling and offers Fury. Some text in both still says “no healing”, but Victory Rush exists. Keep the confirmed toolkit; do not import those contradictions.','Both plans assume one point per level from 10 and no Talented Legacy perk. 51 total at 60; every intermediate level is validated. Your actual points are never silently changed by an update.']
# Gold: verified mechanics vs fan-scanned sales vs our risk-aware plan.
GOLD=[
 article('shared','2026-11-07','Plan / inference','Slow-leveling income loop','Gather on your existing quest route; avoid long farming detours. Compare small stacks of raw materials with local vendor value and actual completed sales. Budget for training and bags before a profession power-leveling spree. Self-gathered materials still have an opportunity cost.',AH),
 article('shared','2026-11-07','Community market data — not independently verified','Live demand evidence, not a guaranteed price','AHledger says its launch-house scans estimate sales of Copper Ore, Light Leather and Linen Cloth. Different markets on the same page give very different prices; the weekly section also shows implausible high-profit examples. No per-realm gold/hour figure or listed sale-price quote is endorsed here. Use this as evidence to investigate staples, not to speculate on inventory.',AH),
 article('shared','2026-11-06','Blizzard confirmed','No spice/vendor-loop strategy','Mild Spices now vendors for 1 copper. Dustwallow Marsh respawn correction invalidates any assumption of permanent hyper-spawn income. Vendor normal unwanted drops, but do not invest in a bug or a fixed-rate loop.',HF),
 article('shared','2026-11-07','Confirmed recipes; profit unconfirmed','Camping demand: sell ingredients before betting on objects','Camp Chair uses 3 Light Leather + 2 Simple Wood; Lodestone uses 1 Rough Stone + 1 Copper Bar. Those recipes establish material uses, not a proven tradable finished-object market. No verified live sale-through or binding audit for finished camp items was found. Sell small raw-material lots; only craft stock after verifying the item is tradable and a buyer exists.',WD),
 article('shared','2026-11-06','Blizzard confirmed','Tanning Rack 125 is a real market change','The lower requirement may bring demand for rack materials and patterns forward. That is an inference, not measured price growth. Do not stockpile a blueprint solely because the threshold changed.',HF),
 article('shared','2026-11-07','Corroborated Forever recipe data','First Aid potions are real — v6 correction reversed','The Forever recipe database and launch guide list direct First Aid healing-potion crafts. Minor Healing Potion uses Peacebloom, Mild Spices and an Empty Vial. The camping article was a sample table, not an exhaustive recipe list. This resolves the v6 claim that only the skill-140 Toxin Study supplies potions. Exact trainer unlock levels remain unconfirmed because the recipe site warns its gates use Classic fallback.',FAR),
 article('paladin','2026-11-07','Recommendation / inference','Keep your two separate profession paths','Class benefit remains Mining + Blacksmithing. Gold only remains Mining + Skinning, selling excess stone, ore and leather in small lots. No confirmed launch buff changes the choice. Lodestone does not stack with Blessing of Might; one player can place only one camp object per shared cooldown.',BZ),
 article('warrior','2026-11-07','Recommendation / inference','Keep your two separate profession paths','Class benefit remains Mining + Blacksmithing. Gold only remains Herbalism + Skinning: gather while questing and keep Find Treasure active. Big Game Hunter helps kill beasts; it does not multiply skinning yield or guarantee extra gold. Artisan’s Precision is combat hit, not a crafting-skill bonus.',RC)
]
DATA['GOLD']=GOLD
RESOLVED=[
 article('shared','2026-11-06','Resolved — Blizzard','One camp threshold changed','Tanning Rack is skill 125, not 140. Do not apply 125 to Rock Garden, Greenhouse or every other advanced camp feature.',HF),
 article('shared','2026-11-07','Resolved — corroborated guides/data','First Aid healing potions','Direct First Aid healing-potion recipes exist in Forever; v6 incorrectly inferred otherwise from a sample camping table. Separate recipe existence from unverified trainer skill/level gates.',FA),
 article('shared','2026-11-07','Still unconfirmed','Prices, binding and trainer gates','Realm-specific gold/hour, camp-object saleability and demand, best Blacksmithing upgrades, gathering node skill/zone routes and trainer rank level requirements remain unverified. No Classic-only table is restored.',AH),
 article('shared','2026-11-07','Still unconfirmed','Other limits','No confirmed crafting cooldown business, full Merchant’s Favor unlock list or independent live yield benchmark was established. Do not substitute a promotional guide’s beta or Classic numbers for live results.', 'https://everythingwow.com/guides/forever/professions'),
 article('paladin','2026-11-07','Still unconfirmed','Prot bugs and swap efficiency','The Nov 6 Consecration and Shield Specialization reports lack an official resolution; Unsealed Wrath’s kill-speed/mana tradeoff has no controlled live comparison in the sources reviewed.',CON),
 article('dwarf','2026-11-07','Still unconfirmed','Treasure plus mineral tracking','Find Herbs with Find Treasure is documented; simultaneous Find Minerals with Find Treasure remains unverified. Do not extrapolate.',WT)
]
RESOLVED.append(article('warrior','2026-11-07','Still unconfirmed','Reckless Swings health cost','Blizzard’s Nov 2 notes specified 25% base health. The export now omits that cost line, but the Nov 6 tooltip note only confirms a Gore Drinker trigger. No authoritative removal of the live health cost was established; inspect it before use.', 'https://talentsforever.com/warrior/changes'))
DATA['RESOLVED']=RESOLVED
# Scope-sensitive profession copy, no promise of both buffs from a solo camper.
DATA['PCAMP'][0]=('Basic Campfire holds up to 3 additional objects, but each player may contribute only ONE; profession camp features share a 1 hour cooldown. Sit or craft nearby for 1 minute. A solo character cannot assume all its profession buffs at once.',BZ)
DATA['PCAMP'][1]=('First profession camp items unlock at skill 20. Higher-tier blueprints normally come from dungeons/raids; Tanning Rack is now 125 (Blizzard Nov 6), so the old universal 140 threshold is obsolete.',HF)
DATA['PSEC']=[('Cooking: many Forever Well Fed dishes add 5% kill XP for 15 min; quest XP is unchanged. If you enjoy taking your time, optional XP boosts can be skipped.',FC),('First Aid: bandages AND direct healing-potion crafts (Minor Healing Potion uses Peacebloom, Mild Spices and an Empty Vial). First Aid Kit at skill 20 supplies Stamina. Potion existence is corroborated; exact trainer gates are not confirmed.',FAR),DATA['PSEC'][2]]
for c in ['pal','war']:
 DATA['SOLO'][c]['down']=[x.replace('First Aid’s First Aid Kit camp feature gives Stamina; bandages heal between pulls','First Aid offers bandages and healing-potion crafts; its camp kit gives Stamina').replace("First Aid's First Aid Kit camp feature gives Stamina; bandages heal between pulls",'First Aid offers bandages and healing-potion crafts; its camp kit gives Stamina') for x in DATA['SOLO'][c]['down']]
 for mode in ['class','gold']:
  p=DATA['PATHS'][c][mode]
  p['why']=[x.replace('Both camp features give a Warrior melee stats:','Either camp option can give a Warrior melee stats:').replace('You still get class value from your camp:','Your choice of camp object can still give class value:') for x in p['why']]
  p['why']+=['Only one camp object per player per shared cooldown; choose the useful buff rather than assuming both profession objects simultaneously.']
  p['unconf']=[x for x in p['unconf'] if 'First Aid using herbs' not in x]
  p['unconf']+=['Finished camp-item saleability and profit: no verified live market audit']
# Follow-up: distinguish proven recipe existence from still-unverified gearing and live sales.
BSREC='https://wowfdb.com/professions/blacksmithing/recipes/'
BSSTONE='https://wowforever.ninja/professions/blacksmithing/2660-rough-sharpening-stone/'
BSCLAY='https://wowforever.ninja/professions/blacksmithing/9983-copper-claymore/'
CHAIR='https://foreverdb.net/item/279979'
CHAIRAH='https://ahledger.com/items/279979-camp-chair'
MING='https://bytetavern.com/wow-forever-mining-leveling-guide/'
for c in ['pal','war']:
 pp=DATA['PATHS'][c]['class']
 pp['benefits']+=[('Rough Sharpening Stone is a Forever recipe: one Rough Stone; sharp-weapon damage +2 for 30 minutes (not a blunt-weapon buff). Corroborated recipe/client data, not an invented profession passive.',BSSTONE),('Copper Claymore recipe exists: 10 Copper Bars, 2 Weak Flux, 1 Rough Grinding Stone, 1 Light Leather. No live trainer unlock or weapon-DPS upgrade guarantee is inferred from the recipe.',BSREC)]
 pp['unconf']=[('Which Blacksmithing gear beats quest rewards for its cost: recipes exist, but the best upgrade route is not benchmarked' if x.startswith('Blacksmithing armor') else x) for x in pp['unconf']]
 for mode in ['class','gold']:
  DATA['PATHS'][c][mode]['unconf']=[('Finished camp items: Camp Chair listings are community-reported; live binding audit, actual sale-through and profit remain unverified' if x.startswith('Finished camp-item') else x) for x in DATA['PATHS'][c][mode]['unconf']]
GOLD.append(article('shared','2026-11-07','Community market reports — partially resolved','Camp Chair listings reported, not guaranteed sales','ForeverDB reports Nov 5–6 live addon listings for Camp Chair (item 279979); AHledger also reports listings on Nov 7. This is evidence of a possible finished-item market, not an independent live binding audit. Its disappearance-based sales estimate can include cancellations. Verify the item can be auctioned on your realm and test one small batch; no price, profit or sales/day promise.',CHAIR))
RESOLVED.append(article('shared','2026-11-07','Partly resolved — Forever recipe data','Blacksmithing has verifiable starter recipes','Rough Sharpening Stone and Copper Claymore recipes are present in the Forever database; the stone also has a documented Forever in-game check. That resolves recipe existence, not a best-gear route. The Claymore item page explicitly labels its weapon stats as Classic fallback, so those DPS/level numbers are excluded.',BSCLAY))
RESOLVED.append(article('shared','2026-11-07','Evidence audit — still unconfirmed','Why the ore-zone table is not restored','ByteTavern’s Nov 6 update checks smelting against a live client but explicitly derives vein thresholds and map counts from Classic data. That is not sufficient confirmation of every Forever node requirement or spawn loop. Smelting and mining a vein are different; do not turn one into proof of the other.',MING))
DATA['SRC'] += [['Blacksmithing recipe table, client 70840','WoW Forever DB',BSREC,'shared'],['Starter stone, Forever check and client data','wowforever.ninja',BSSTONE,'shared'],['Claymore recipe; Classic fallback stats excluded','wowforever.ninja',BSCLAY,'shared'],['Camp Chair live listings reported Nov 5–6','ForeverDB',CHAIR,'shared'],['Camp Chair scans; cancellations can look like sales','AHledger',CHAIRAH,'shared'],['Mining update Nov 6; Classic vein-data limitation','ByteTavern',MING,'shared']]
# Now/Route talent hints are drawn dynamically from the selected plan (v7 renderer).
# Historical fact-check rows are corrected, not left contradicting today’s result.
DATA['LOG']=[r for r in DATA['LOG'] if not r[0].startswith('First Aid makes healing potions') and not r[0].startswith('Launch-day patch notes')]
DATA['LOG'] += [[x['title']+' — '+x['text'],x['status'],x['url'],x['scope']] for x in NEWS+RESOLVED]
DATA['SRC'] += [[title,pub,url,sc] for title,pub,url,sc in [
 ('WoW Weekly, Nov 6: launch features and optional event','Blizzard',WEEKLY,'shared'),('Live hotfixes, Nov 5–6','Blizzard',HF,'shared'),('Launch Ret guide, Nov 4','Wowhead',WH,'paladin'),('Warrior alternatives (retrieved Nov 7)','WoW Handbook',WA,'warrior'),('Warrior leveling, Nov 4 update','wowforever.be',WF,'warrior'),('Launch-house market scans (retrieved Nov 7)','AHledger',AH,'shared'),('First Aid recipes (retrieved Nov 7)','WoW Forever DB',FA,'shared'),('First Aid recipe data (client 70862)','Forever Changes',FAR,'shared'),('Consecration report, Nov 6','Player forum',CON,'paladin'),('Shield mana report, Nov 6','Player forum',SHI,'paladin')]]
# save reproducible hashes rather than imply the exports were published today
DATA['AUDIT']={c:dict(generated=json.load(open(ROOT+'/build/exports/'+c+'.json'))['generated'],sha256=hashlib.sha256(open(ROOT+'/build/exports/'+c+'.json','rb').read()).hexdigest(),retrieved='2026-11-07',url='https://talentsforever.com/export/'+c+'.json') for c in ['paladin','warrior']}
DATA['BG']['WarProtection']='data:image/jpeg;base64,'+base64.b64encode(open(ROOT+'/assets/bg/163.jpg','rb').read()).decode()
DATA['BG']['Fury']='data:image/jpeg;base64,'+base64.b64encode(open(ROOT+'/assets/bg/164.jpg','rb').read()).decode()
# Newer Blizzard clarification kept beside exported talent text, never hidden as a silent data edit.
DATA['OFFICIAL_NOTES']={'Reckless Swings':'Blizzard Nov 6: also activates Gore Drinker; tooltip correction, not a new numerical buff. Nov 2 notes specified 25% base health; the export’s missing cost line does not prove removal. Inspect the live cost.','Gore Drinker':'Blizzard Nov 6 confirms Reckless Swings as an additional trigger.'}
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v7 ready',[(b['id'],len(b['order']),b['url']) for b in DATA['WARBUILDS']])

# ======================= v8: research through 11 Nov 2026, 6:35 PM PST =======================
HF8='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-11-2026'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'
RAIDS='https://news.blizzard.com/en-us/article/24303009/world-of-warcraft-forever-raid-overviewlocations-raid-sizes-and-attunement'
TFP='https://talentsforever.com/paladin/changes';TFW='https://talentsforever.com/warrior/changes'
PLV='https://us.forums.blizzard.com/en/wow/t/forever-paladin-leveling/2405587'
BORING='https://eu.forums.blizzard.com/en/wow/t/paladin-leveling-is-painfully-boring/641408'
FVA='https://wowforeverleveling.com/guides/fury-vs-arms-warrior-wow-forever'
FURYG='https://wowforeverguides.com/leveling/warrior/fury'
AHCU='https://ahledger.com/items/2770-copper-ore';AHLL='https://ahledger.com/items/2318-light-leather';AHPB='https://ahledger.com/items/2447-peacebloom'
DATA['CHECKED']='2026-11-11, 6:35 PM PST'
DATA['CHECKED_PREV']='2026-11-07, 7:19 AM PST'
# v7 correction: the claim window and the usable window differ.
for x in DATA['NEWS']:
 if 'Pouch of Violet Dust' in x['text']:
  x['text']=x['text'].replace('The Pouch of Violet Dust stream-drop toy is temporary: Nov 4–12, both endpoints 4:30 PM PST; it is removed after the Launch Celebration.','The Pouch of Violet Dust stream-drop toy: claim window Nov 4–12 (4:30 PM PST both ends); usable until the Launch Celebration ends in early December (see the v8 alert).')
N8=[
 article('paladin','2026-11-11','Blizzard confirmed','Judgement is now a ranged attack','Judgement now uses your ranged hit chance and no longer counts as a melee attack for item and effect procs. Expect occasional Judgement misses and no weapon-enchant or melee-proc triggers from it. Rotation and talents are unchanged. Whether the Precision talent (“chance to hit by 3%”) also covers ranged hit is not stated; treat it as unconfirmed. No talent change is needed; your current target keeps its existing Precision points.',HF8),
 article('paladin','2026-11-11','Blizzard confirmed — group-only','Retribution Windfury Totem interaction','Alongside a fix that stops Holy Strike from triggering Windfury Totem, Blizzard changed “Unsealed Fury” so it no longer creates echoes from Windfury Totem attacks. That name is not in the Talents Forever export (your capstone there is Unsealed Wrath), so the exact talent is unconfirmed. Either way it only matters in a group with a Windfury Totem; solo play is unaffected.',HF8),
 article('paladin','2026-11-09','Blizzard confirmed','Consecration fix','Fixed: Consecration could stop dealing its increased damage after targets inside it had despawned. This likely explains at least part of the Nov 6 “only one target” report, but nobody has re-tested that exact case since. Partly resolved.',HF8),
 article('paladin','2026-11-10','Blizzard confirmed — display only','Redoubt and Seals in the Cooldown Manager','Redoubt can now be tracked in the Cooldown Manager (Nov 10), and Seals display correctly (Nov 9). Display fixes only; no damage or talent change.',HF8),
 article('paladin','2026-11-11','Data check','Talents Forever: no change to Paladin data','The Paladin changes page logs builds 70840, 70862 and 70888 plus the Nov 10 tuning hotfixes as “no change to Paladin data”. The re-fetched export (generated Nov 10) is byte-different only in its date. All three targets and their 10→60 orders are still valid. The Nov 11 Judgement change is too new to be in it.',TFP),
 article('paladin','2026-11-11','Community reports — not measured','Live view past 30: Ret still the solo pick','Paladin forum thread (Nov 7–11): replies say Ret is generally better solo and Prot shines in groups or once Shield Specialization, Consecration and Holy Shield are online. One player suggests Prot is “probably close” now that dungeon XP is higher, but that argument is about grouping, not solo. One level-28 player reports mixing in Prot for dungeons. Nobody posted timed comparisons. Ranking unchanged.',PLV),
 article('paladin','2026-11-10','Community report — opinion','“Two buttons” complaint','A Nov 10 thread calls solo Ret leveling repetitive; a level-34 reply says they take three mobs of their level using Consecration and Exorcism (on undead/demons). This is about how the playstyle feels, not a performance finding. Your slow, deliberate pace fits Ret’s low-downtime loop.',BORING),
 article('warrior','2026-11-10','Blizzard confirmed — buff to your plan','Sweeping Strikes keeps charges with one target','Sweeping Strikes no longer loses charges if no second target is hit. It now costs nothing to press early on a pull that may turn into two mobs. Arms point 32 already takes it; no order change. Talents Forever logs this as a Blizzard note with no data change.',HF8),
 article('warrior','2026-11-09','Blizzard confirmed — display only','Thunder Clap in the Cooldown Manager','The Cooldown Manager now shows only Thunder Clap’s cooldown, not its debuff duration. No damage change.',HF8),
 article('warrior','2026-11-11','Data check','Gore Drinker export now lists Reckless Swings','The re-fetched export (generated Nov 10) adds Reckless Swings to Gore Drinker’s trigger list, matching Blizzard’s Nov 6 tooltip fix. The v7 discrepancy is resolved. No other Warrior talent changed; all talent positions are the same, so both target links and orders are still valid.',TFW),
 article('warrior','2026-11-09','Guide comparison — not measured','Arms vs Fury: still no live timing','Guides updated Nov 8–9 still recommend Arms with one two-hander as the easier solo spec, and Fury once you own two good weapons. One says outright that it found no timed test; another says nobody has measured them on live servers. Arms stays the default and 2H Fury the alternative.',FVA),
 article('shared','2026-11-09','Blizzard confirmed','Dungeon kill XP +50%','Experience for all enemy kills in dungeons is up 50%. The Deathless Marrow encounter was made easier (25% less creature health), and The Drowned City was fixed (the Drowned City had been doing about 30% too much damage). Waylaid Crates and Craftsman’s Writs now drop in dungeons. Optional for solo players; it doesn’t affect questing XP. One third-party site dates this Nov 8; Blizzard lists it under Nov 9.',HF8),
 article('shared','2026-11-09','Blizzard confirmed','Crowded zones thinned','Blizzard lowered player population in congested zones, with a bigger change on PvP realms. Fewer competitors for mob tags and nodes, though Blizzard gave no numbers.',HF8),
 article('shared','2026-11-10','Blizzard confirmed','Quests 48+ now pay gold','Most quests level 48 and up now also reward gold. There is no XP-to-gold conversion at 60, so turn quests in as you go; hoarding them gains nothing.',HF8),
 article('shared','2026-11-11','Blizzard confirmed','Riverglades elites toned down','Twilight Enforcer’s Smash and Executioner Morg hit much less hard, and Twilight Forgemaster’s Mark of Flames is now +50 damage (was +1000). Elsewhere, several blocking quests were fixed: the Witherbark Mallet (Arathi), Freedom for All Creatures (Feralas) and Scarlet Diversions (Western Plaguelands). Item Restoration is temporarily disabled.',HF8),
 article('shared','2026-11-11','Research coverage','Nov 7–11 sweep','Checked: Blizzard’s rolling hotfix post (Nov 9, 10, 11 blocks; none dated Nov 7–8), both Talents Forever exports and changes pages, Blizzard forums, guide updates, Reddit and public X search. Reddit returned mostly older or beta threads. X returned nothing usable and dated. No new Blizzard weekly post was found after Nov 6.',HF8),
]
DATA['NEWS']=N8+DATA['NEWS']
# Time-limited items: rendered as a countdown banner; the save stores dismissals.
DATA['DEADLINES']=[
 dict(id='pouch-claim-2026-11-12',scope='shared',until='2026-11-13T00:30:00Z',title='Pouch of Violet Dust: last day to claim',text='Twitch drop claim window ends Nov 12, 4:30 PM PST. You need 4 hours of watching eligible streams with Twitch linked at account.battle.net/connections, then claim it in Twitch’s Drops Inventory. Delivery can take up to 24 hours. The toy turns a campfire purple and adds 1 hour to camp benefits for everyone resting there (2 hours total; fixed Nov 9). Optional: nothing in leveling requires it.',url=POUCH),
 dict(id='pouch-use-early-dec',scope='shared',until='2026-12-01T08:00:00Z',title='Pouch of Violet Dust stops working early December',text='Once claimed, the toy works until the Launch Celebration ends (“early December”; no exact date). Then it is removed from your collection. This banner uses Dec 1 as a conservative cutoff.',url=POUCH),
 dict(id='raids-2026-12-09',scope='shared',until='2026-12-09T08:00:00Z',title='Raids open Dec 9 (level 60)',text='Barrow Deeps (10), Hyjal Summit (20) and Onyxia’s Lair (40) open Dec 9. Not a solo leveling deadline; listed so the date doesn’t surprise you.',url=RAIDS),
]
G8=[
 article('shared','2026-11-10','Blizzard confirmed','Auction deposits now 1 copper minimum','The minimum auction deposit dropped from 1 silver to 1 copper. Listing small stacks of cheap materials no longer risks a silver for each relist; small-lot selling (the strategy here) gets cheaper. Auction mail now arrives after the intended 60 minutes; a bug had delivered some in about 2.',HF8),
 article('shared','2026-11-10','Blizzard confirmed','Don’t craft bind-on-pickup armor to vendor','Vendors now pay less for some BoP crafted armor from Leatherworking, Tailoring and Blacksmithing (meant to be crafted once for yourself). Minor Arcane Elixir now sells for 5c (was 25c); Engineering’s Iron Grenades vendor price is 1s 25c (was 5s). Craft-to-vendor loops keep getting closed; skill up on things you use or can auction.',HF8),
 article('shared','2026-11-11','Blizzard confirmed','Tailoring bags cost more cloth','Green/Red Woolen Bag: 5 bolts, 10 slots. Green Silk Pack: 5 bolts, 12 slots. Black Silk Pack: 6 bolts, 12 slots. Red Mageweave Bag: 5 bolts, 14 slots. Each bag now uses more cloth, which may raise wool, silk and mageweave demand and bag prices. That is an inference, not a measured price change.',HF8),
 article('shared','2026-11-11','Community market data — dated snapshot','US auction medians, Nov 11 ~6:25 PM PST','Per AHledger addon scans (US markets only, median per unit): Copper Ore 66c–1s 87c (vendor 5c). Light Leather 31c–53c (vendor 15c). Peacebloom 23c–1s 69c (vendor sells it at 40c, so paying more makes little sense). Prices vary a lot by realm, and AHledger’s sales estimates can count cancelled listings. Check your own house before selling; these are not guaranteed prices.',AHCU),
 article('shared','2026-11-10','Blizzard confirmed','Camp and profession fixes','Journeyman Campfire Kit now needs Cooking 90 to place (was 140, matching its recipe). Blacksmithing’s Coarse Grinding Stone gives skill-ups to 90 (was 75). Fishing Racks fail less often, but Blizzard says other Rack issues remain.',HF8),
]
DATA['GOLD']=G8+DATA['GOLD']
R8=[
 article('warrior','2026-11-11','Resolved — export + Blizzard','Gore Drinker trigger list','Export (generated Nov 10) now includes Reckless Swings as a trigger, matching Blizzard Nov 6.',TFW),
 article('paladin','2026-11-11','Partly resolved — Blizzard','Consecration multi-target damage','The Nov 9 fix covers Consecration losing its bonus after targets despawned. The exact Nov 6 rank-1 case hasn’t been re-tested publicly.',HF8),
 article('shared','2026-11-11','Partly resolved — community data','Live raw-material prices','Dated US medians for Copper Ore, Light Leather and Peacebloom are in Gold. They are realm-specific; still no gold/hour figure or profit guarantee.',AHCU),
 article('paladin','2026-11-11','New unconfirmed','Precision and Judgement’s ranged hit','Judgement now uses ranged hit (Blizzard Nov 11). Whether Precision raises ranged hit isn’t stated anywhere official, and the talent’s data hasn’t been updated.',HF8),
 article('paladin','2026-11-11','Still unconfirmed','Shield Specialization mana','A second player (Nov 8) agreed with the Nov 6 mana complaint; there is still no log and no Blizzard response.','https://us.forums.blizzard.com/en/wow/t/is-shield-spec-bugged-for-prot-paladins/2404010'),
]
DATA['RESOLVED']=R8+[r for r in DATA['RESOLVED'] if not (r['scope']=='paladin' and r['title']=='Prot bugs and swap efficiency')]+[article('paladin','2026-11-11','Still unconfirmed','Unsealed Wrath swap efficiency','Still no controlled live comparison of kill time versus swap mana.','https://us.forums.blizzard.com/en/wow/t/anyone-tried-unsealed-wrath-yet/2403394')]
# Official notes shown beside exported tooltips
DATA['OFFICIAL_NOTES']['Gore Drinker']='Export (Nov 10) now matches Blizzard Nov 6: Reckless Swings is a trigger.'
DATA['OFFICIAL_NOTES']['Judgement']='Blizzard Nov 11: Judgement is a ranged attack: it uses ranged hit and no longer triggers melee item/effect procs.'
DATA['OFFICIAL_NOTES']['Precision']='Blizzard hasn’t said whether this talent covers ranged hit (Judgement uses ranged hit since Nov 11). Unconfirmed.'
DATA['OFFICIAL_NOTES']['Consecration']='Blizzard Nov 9: fixed losing the increased damage after targets inside it despawned.'
DATA['OFFICIAL_NOTES']['Sweeping Strikes']='Blizzard Nov 10: no longer loses charges if no second target is hit.'
# Rotation reminders
for rid in [b['rot'] for b in DATA['BUILDS']]:
 em=DATA['ROT'][rid]['emerg']
 if not any('ranged attack' in x for x in em):em.append('Since Nov 11, Judgement is a ranged attack (ranged hit chance, no melee procs). A rare Judgement miss is expected, not a bug.')
for rid in ['war','warFury']:
 em=DATA['ROT'][rid]['emerg']
 if not any('Sweeping Strikes no longer' in x for x in em):em.append('Since Nov 10, Sweeping Strikes no longer loses charges if no second target is hit, so pressing it early is safe.')
DATA['WHY']['text'].append('Evidence update (11 Nov): Paladin forum replies posted Nov 7–11 still favor Ret for solo play, and Prot for groups or once its pack tools are online. The Judgement-to-ranged change hits all three builds equally. No timed data, so the ranking is unchanged and no respec.')
DATA['WWHY'].append('Evidence update (11 Nov): Sweeping Strikes keeps its charges with a single target (Blizzard Nov 10), which helps Arms a little. Guides updated Nov 8–9 still have no timed Arms vs Fury test. Ranking unchanged.')
DATA['LOG'] += [[x['title']+' — '+x['text'],x['status'],x['url'],x['scope']] for x in N8+R8]
DATA['LOG'].append(['v7 correction — the Pouch of Violet Dust claim window ends Nov 12, but the toy stays usable until the Launch Celebration ends in early December. v7 implied it was removed right after Nov 12.','Corrected','https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust','shared'])
DATA['LOG'].append(['v7 correction — the Gore Drinker official-note vs export discrepancy is closed: the Nov 10 export includes Reckless Swings.','Corrected',TFW,'warrior'])
DATA['SRC'] += [['Rolling Forever hotfixes, Nov 9–11 blocks','Blizzard',HF8,'shared'],['Pouch of Violet Dust (claim and use windows)','Blizzard',POUCH,'shared'],['Raid overview, Dec 9','Blizzard',RAIDS,'shared'],['Paladin changes log, checked Nov 10–11','Talents Forever',TFP,'paladin'],['Warrior changes log, checked Nov 10–11','Talents Forever',TFW,'warrior'],['Paladin leveling thread, Nov 7–11','Player forum',PLV,'paladin'],['Paladin leveling feel thread, Nov 10','Player forum',BORING,'paladin'],['Fury vs Arms, updated Nov 9','wowforeverleveling.com',FVA,'warrior'],['Copper Ore prices, Nov 11','AHledger',AHCU,'shared'],['Light Leather prices, Nov 11','AHledger',AHLL,'shared'],['Peacebloom prices, Nov 11','AHledger',AHPB,'shared']]
DATA['AUDIT']={c:dict(generated=json.load(open(ROOT+'/build/exports/'+c+'.json'))['generated'],sha256=hashlib.sha256(open(ROOT+'/build/exports/'+c+'.json','rb').read()).hexdigest(),retrieved='2026-11-11',url='https://talentsforever.com/export/'+c+'.json',prev_generated='2026-11-04') for c in ['paladin','warrior']}
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v8 data ready',len(DATA['NEWS']),len(DATA['GOLD']),len(DATA['RESOLVED']))

# ======================= v9: research Nov 11, 6:35 PM PST -> Nov 14, 9:35 AM PST =======================
HF9='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-13-2026'
USHF='https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-november-13-2026/2403040'
AHPULL='https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-november-13-2026/2403040/7'
SHAMLIVE='https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-november-13-2026/2403040/9'
EUHF='https://eu.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-november-11-2026/639885'
REFUND='https://us.forums.blizzard.com/en/wow/t/lost-training-purchase-refunds-november-13/2415068'
WEEKLY='https://news.blizzard.com/en-us/article/24315205/wow-weekly-highlights-the-wow-forever-podcast-a-new-short-story-this-weeks-videos-and-more'
DMF='https://www.wowhead.com/forever/guide/darkmoon-faire-event-overview-guide'
DMF2='https://clancamp.gg/wow/forever/news/wow-forever-darkmoon-faire-elwynn-november-9'
AHCC='https://clancamp.gg/wow/forever/news/wow-forever-auction-house-deposit-vendor-prices'
UWBAD='https://us.forums.blizzard.com/en/wow/t/unsealed-wrath-is-bad/2411707'
UWDIS='https://us.forums.blizzard.com/en/wow/t/disatisfied-with-unsealed-wrath/2414371'
PBORING='https://us.forums.blizzard.com/en/wow/t/paladin-is-boring/2415090'
SHOCKUW='https://us.forums.blizzard.com/en/wow/t/shockadin-or-unsealed-wrath/2410487'
JUDGWHY='https://us.forums.blizzard.com/en/wow/t/paladin-judgement-change-from-nov-11-uh-why/2412223'
PROTMANA='https://us.forums.blizzard.com/en/wow/t/prot-pally-threat-and-mana-issues/2407426'
SSMANA='https://us.forums.blizzard.com/en/wow/t/paladin-shield-specialization-mana-restore/2408643'
ARMSREW='https://us.forums.blizzard.com/en/wow/t/no-reward-for-playing-as-arms/2414415'
FURYRAGE='https://us.forums.blizzard.com/en/wow/t/loving-the-game-but-rage-for-warriors-is/2414598'
RAGEREGEN='https://us.forums.blizzard.com/en/wow/t/rage-regen/2404763'
RSABIL='https://us.forums.blizzard.com/en/wow/t/reckless-swings-melee-attack-doesnt-count-abilities/2411295'
PROTDATA='https://us.forums.blizzard.com/en/wow/t/the-dungeon-nerf-hasnt-made-me-want-to-quest-more-data/2415611'
AHLN='https://ahledger.com/items/2589-linen-cloth';AHWO='https://ahledger.com/items/2592-wool-cloth';AHSI='https://ahledger.com/items/4306-silk-cloth';AHML='https://ahledger.com/items/2319-medium-leather';AHSL='https://ahledger.com/items/765-silverleaf'
DATA['CHECKED']='2026-11-14, 9:35 AM PST'
DATA['CHECKED_PREV']='2026-11-11, 6:35 PM PST'
DATA['DATA_V']=9
DATA['NEW_LABEL']='New since Nov 11'
def a9(*x):
 r=article(*x);r['v']=9;return r

# ---- v8 corrections applied in place (kept visible, marked) ----
for x in DATA['NEWS']:
 if x['title']=='Judgement is now a ranged attack':
  x['title']='Judgement is now a ranged attack (corrected Nov 13: not Judgement of Command)'
  x['text']='Correction (v9): on Nov 13 Blizzard made Judgement of Command a melee attack again; it activates on-hit effects. Every other Judgement still uses ranged hit and no melee procs. Original Nov 11 note: '+x['text']
for x in DATA['GOLD']:
 if x['title']=='Auction deposits now 1 copper minimum':
  x['title']='Auction deposits: 1 copper minimum is planned, not live (corrected)'
  x['status']='Blizzard confirmed — delayed to Nov 17'
  x['text']='Correction (v9): Blizzard pulled this change on Nov 11 (4:48 PM PST) and says it goes live with US weekly maintenance on Nov 17 (EU Nov 18). Until then the minimum deposit is still 1 silver. The 60-minute auction-mail fix was pulled with it. Original Nov 10 note: the minimum auction deposit drops from 1 silver to 1 copper.'
  x['url']=AHPULL
DATA['MS']['pal']=[[l,("Verigan’s Fist (the Seal of Command talent comes at 20 in both Ret orders)" if t=="Seal of Command (talent); Verigan's Fist" else t)] for l,t in DATA['MS']['pal']]
for rid in ['pal']:
 for blk in DATA['ROT'][rid]['single']:
  for st in blk:
   if st['d']=='Seal of Command (talent, 22) or Seal of Righteousness':st['d']='Seal of Command (talent, level 20 in both Ret orders) or Seal of Righteousness'

N9=[
 a9('paladin','2026-11-13','Blizzard confirmed — corrects v8','Judgement of Command counts as melee again','Blizzard, Nov 13: “Judgement of Command now activates on-hit effects and counts as a melee attack.” Developer note: “All other judgements will continue to be considered Ranged attacks. This matches Command’s uniqueness across the Judgements, where it was the only one considered a Melee attack.” What changes for you: when you judge Seal of Command it can trigger on-hit effects again and counts as melee. Every other Judgement keeps ranged hit and no melee procs. v8 said all Judgements became ranged on Nov 11. That was true for two days and is now wrong for Command. Hit chance: Blizzard doesn’t say which hit chance it uses now. Because it “counts as a melee attack”, melee hit (so Precision) probably applies. That is an inference, not confirmed. Builds: both Ret targets (Ret A and your Deflection 12/8/31) take Seal of Command at 20 and Unsealed Wrath at 40, so this restores some of what Nov 11 took away. Prot B doesn’t take Seal of Command. No talent change, no respec.',HF9),
 a9('paladin','2026-11-13','Blizzard confirmed','Stuns on mobs now have diminishing returns','Blizzard fixed two bugs: players had no diminishing returns against creature stuns, and none when using stuns against creatures. In practice, a second Hammer of Justice (or Seal of Justice or Holy Wrath stun) on the same mob soon after the first can be shorter now. Mob stuns on you shorten the same way. Blizzard gave no timings. Your solo loop uses one Hammer of Justice per pull, so little changes. Judgement of Command’s bonus damage against stunned targets (export rank 1: 137–145, against 68–73 normally) still needs the stun to land first.',HF9),
 a9('paladin','2026-11-14','Data check','Talents Forever logs both Judgement notes, no data change','The Paladin changes page (checked Nov 14, 9:15 AM PST) now lists three Blizzard notes under build 70888: Judgement of Command as melee (Nov 13), Judgement as ranged (Nov 11), and the Unsealed Fury note, which it files under Unsealed Wrath. It still says “No change to Paladin data”. The re-fetched export is byte-identical to v8 (sha256 ac9c7b46…6375). Attack type is a game rule, not tooltip text, so it doesn’t show up as a data change. Closes v8’s “Judgement change missing from Talents Forever” item.',TFP),
 a9('paladin','2026-11-14','Talents Forever planner data — popularity, not performance','Most-planned Ret build on Talents Forever is 12/8/31','Talents Forever’s “What Paladins build” panel counts 18,620 planned builds of 41+ points since Oct 30: Protection 43%, Retribution 38%, Holy 19%. Its most-opened Ret build is 12/8/31 (840 opened, 244 saved) with the same points as this app’s Ret A. Your Deflection variant has the same 12/8/31 split. This shows what people plan, not how fast anyone levels. No ranking change.',TFP),
 a9('paladin','2026-11-14','Community reports — opinion, not measured','Unsealed Wrath at 40: mixed live reports','US forum, Nov 12–14. Several players at 40+ call Unsealed Wrath clunky and luck-dependent: three stored Seal of Command stacks can proc nothing, and the swapping costs mana. One reports it sometimes dealt one hit instead of three. A level-45 player says it “feels fine” and gives you more to do past 40. One Nov 13 reply says Holy Shock and Unsealed Wrath “sim very similarly” but links no sim. Nobody posted a controlled test, so swap efficiency stays unconfirmed. For your pace: at 40, try it on a training dummy or easy mobs before relying on it.',UWBAD),
 a9('warrior','2026-11-13','Blizzard confirmed','Berserker Rage now removes Sap','Blizzard, Nov 13: “Fixed an issue where Berserker Rage was not removing Sap.” Berserker Rage (30, Berserker Stance) already makes you immune to Fear and Incapacitate effects. Being sapped is mostly a player-versus-player situation, so solo leveling barely changes. A Nov 13 forum post (1:39 AM PST) had reported it still failing; the fix was posted that evening. No talent or order change.',HF9),
 a9('warrior','2026-11-13','Blizzard confirmed','Stuns on mobs now have diminishing returns','Blizzard fixed stun diminishing returns between players and creatures in both directions. Charge (1 sec, out of combat only) and Intercept (3 sec, from 30) are your stuns, so a quick second Intercept on the same mob can be shorter now. Mob stuns on you shorten the same way. Blizzard gave no timings. Little practical change for one-mob-at-a-time pulls.',HF9),
 a9('warrior','2026-11-13','Blizzard confirmed — group-only','Windfury Totem and Whirlwind’s off-hand','Blizzard’s Nov 13 note says off-hand strikes from abilities like Whirlwind can’t trigger Windfury Totem, but the main-hand strike still can. It only matters in a group with a Shaman. Your Arms and 2H Fury plans use one two-hander, so nothing changes.',HF9),
 a9('warrior','2026-11-14','Data check','Talents Forever: Berserker Rage note logged, no data change','The Warrior changes page (checked Nov 14, 9:15 AM PST) lists the Nov 13 Berserker Rage fix and the Nov 10 Sweeping Strikes fix as Blizzard notes under build 70888, with “No change to Warrior data”. The export is byte-identical to v8 (sha256 f8107166…5841). Both targets and their 10→60 orders still validate.',TFW),
 a9('warrior','2026-11-14','Community reports — not measured','Arms vs 2H Fury: still no timed test','US forum, Nov 12–14. One player leveling Fury with a two-hander says it “doesn’t seem bad really”. A level-29 Fury player finds Rage builds slowly. Another says Fury Rage is fine if you use Reckless Swings on cooldown. A Nov 12 poster tried Fury around 30, found it too early and went back to Arms. One self-measured post (Nov 14) says leveling at 40 is “30% slower than Vanilla”, but that player is Prot and compared Forever with Vanilla, not Arms with Fury. The guides haven’t been updated since Nov 9. Ranking unchanged.',ARMSREW),
 a9('shared','2026-11-11','Blizzard confirmed — corrects v8','Auction House changes pulled until Nov 17','Blizzard (US forums, Nov 11, 4:48 PM PST): “We’ve temporarily removed Auction House changes from yesterday’s update, as they will go live with scheduled weekly maintenance on November 17.” The EU copy says 18 November. The 1 copper minimum deposit and the 60-minute auction-mail fix aren’t live yet. v8 listed them as live. See Gold for what to do until then.',AHPULL),
 a9('shared','2026-11-12','Blizzard confirmed — other class, group-only','Delayed Shaman changes went live Nov 12','Blizzard, Nov 12: “Due to an unexpected delay in deployment, the following changes went live to all regions at 10:45 a.m. PST today.” That covers the Nov 10 Shaman list: weapon imbues and weapon totems now stack, plus Enhancement tuning. This only affects you when a Shaman is in your group.',SHAMLIVE),
 a9('shared','2026-11-13','Blizzard confirmed — group-only','Windfury Totem triggers from all melee abilities','“Windfury Totem is now correctly activated by all melee abilities even if it doesn’t involve your main hand weapon.” For abilities that also strike with the off-hand, only the main-hand strike can trigger it. Solo play isn’t affected.',HF9),
 a9('shared','2026-11-13','Blizzard confirmed — group-only','Dungeon kills: no XP if trivial to anyone in the party','“Killing enemies in dungeons now awards zero experience to all party members if the level of the enemy is trivial to the level of one or more of the party members.” Blizzard doesn’t define “trivial”. One over-leveled friend cancels kill XP for everyone, while quest XP isn’t mentioned. Running alone isn’t affected by the party rule. Also: Drowned City non-boss enemies now respawn after 2 hours (was 1). In the Deadmines, Sneed now ejects properly if his Shredder is stunned at 0%.',HF9),
 a9('shared','2026-11-13','Blizzard confirmed','Stun diminishing returns vs creatures fixed','Two fixes: “players to have no diminishing returns against creature stuns” and “no diminishing returns when using stuns against creatures”. Repeated stuns now shorten both ways. No timings were given. Class-specific notes are on each character’s page.',HF9),
 a9('shared','2026-11-13','Blizzard confirmed — one-way, optional','Blessed Band of Light → Channeler’s Ring','Blessed Band of Light lost its Hit stat, and Channeler’s Ring now has Spell Power (was Spirit). Owners of the Band can swap it for the Ring: until raids open (Dec 9), the swap is the first item on Pix Xizzix’s vendor list. Blizzard: “This exchange cannot be reversed.” Compare both tooltips before swapping. Blizzard doesn’t say whether the swap stays available after raids open.',HF9),
 a9('shared','2026-11-13','Blizzard confirmed','Fishing Extravaganza: many more winners','The weekly Stranglethorn Fishing Extravaganza now has “greatly increasing the number of players per ruleset who can win”. Blizzard says more performance fixes will come “in the weeks to come”.',HF9),
 a9('shared','2026-11-13','Blizzard confirmed','Route fixes worth knowing','Stranglethorn Vale tiger, panther and raptor spawns appear more often. So do Badlands Lesser Rock Elementals, and Gnomeregan’s Techbot respawns faster. In Stormwind, Garion Wendell accepts books again. Several quest drops (Deadwood Key, Ring of the Fallen Soldier and others) now drop for every party member on the quest. Action bar settings no longer reset on logout once you have Secondary Talents (dual spec, from 40). Pix Xizzix’s weekly dungeon quests now clear on weekly reset.',HF9),
 a9('shared','2026-11-13','Blizzard news — no gameplay change','WoW Weekly, Nov 13','Blizzard’s weekly post (Nov 13, 10:01 AM PST) covers the Forever podcast lore episode, the “Cost of Honor” short story and shop editions. It has no new dates, events or gameplay changes. The Launch Celebration still only ends “early December”, with no exact date.',WEEKLY),
 a9('shared','2026-11-14','Community calendar — not a Blizzard post','Darkmoon Faire in Elwynn Forest ends this weekend','Wowhead’s Forever guide (updated Nov 9) lists the Faire south of Goldshire from Mon Nov 9 to Sun Nov 15. Another site, citing client data, says it closes Monday at 4:00 AM realm time. Highlights: the Darkmoon Storage Box (14 slots, level 6, unique) costs 50 Prize Tickets, and Sayge’s fortunes last 2 hours. Next Elwynn visit: Jan 4–10, 2027 (Dec 7–13 is in Mulgore, on the far side). Optional; skipping it costs no leveling progress.',DMF),
 a9('shared','2026-11-14','Research coverage','Nov 11 (6:35 PM) – Nov 14 sweep','Checked: Blizzard’s rolling hotfix post (now titled Nov 13; it has no Nov 12 block), the US and EU forum copies (Kaivax replies on Nov 11, 12 and 13), Blizzard news (one weekly post), the training-refund notice, both Talents Forever changes pages and exports, guide pages, AHledger US prices (Nov 14, 9:12–9:17 AM PST), US forum threads, and public X search. Reddit returned nothing usable. On X, Icy Veins (Nov 12) confirmed the AH deposit delay; nothing else was dated and usable.',USHF),
]
DATA['NEWS']=N9+DATA['NEWS']

# Time-limited: Pouch claim is over (kept, marked ended); new AH and Darkmoon items.
for x in DATA['DEADLINES']:
 if x['id']=='pouch-claim-2026-11-12':
  x['ended']='Closed Nov 12, 4:30 PM PST. Expired: it can no longer be claimed. If you claimed it, the toy works until the Launch Celebration ends in early December.'
  x['expired']=True
 if x['id']=='pouch-use-early-dec':
  x['text']+=' The claim window closed Nov 12, 4:30 PM PST. As of Nov 14, Blizzard still hasn’t given an exact end date.'
 if x['id']=='raids-2026-12-09':x['ended']='Raids are open.'
DATA['DEADLINES']+=[
 dict(id='ah-deposit-2026-11-17',scope='shared',kind='starts',until='2026-11-18T08:00:00Z',when='Expected with US weekly maintenance on Tue Nov 17 (time not announced; EU Nov 18)',title='Auction House: 1 copper minimum deposit arrives Nov 17',text='Blizzard pulled this from the Nov 10 update (posted Nov 11, 4:48 PM PST). Until maintenance, every listing still costs at least 1 silver deposit. If a stack of cheap materials is worth only a few silver, holding it until after Tuesday’s maintenance is the low-risk choice. The 60-minute auction-mail fix arrives with it.',url=AHPULL,ended='Expected live since US maintenance Nov 17. Check the deposit on your first listing.'),
 dict(id='dmf-elwynn-2026-11-15',scope='shared',until='2026-11-16T07:59:00Z',title='Darkmoon Faire, Elwynn Forest: last full day Sun Nov 15',text='Community calendar (Wowhead Forever guide), not a Blizzard post. South of Goldshire. Darkmoon Storage Box: 14-slot bag for 50 Prize Tickets (level 6, unique). Sayge: free 2-hour fortune. Optional. Next Elwynn visit Jan 4–10, 2027.',url=DMF,ended='Faire has left Elwynn. Next Elwynn visit: Jan 4–10, 2027 (community calendar).'),
]

G9=[
 a9('shared','2026-11-14','Plan — until Nov 17 maintenance','Hold cheap stacks until the deposit drops','Until Tuesday’s maintenance, each auction still carries at least a 1 silver deposit (the 1 copper minimum arrives Nov 17, US). For stacks worth only a few silver, compare that deposit with the vendor price before listing. Holding low-value materials a few days costs nothing but bag space. This is a plan, not a measured result.',AHPULL),
 a9('shared','2026-11-14','Community market data — dated snapshot','US auction medians, Nov 14 ~9:15 AM PST','AHledger addon scans, median per unit across the 8 US houses (Alliance houses in brackets). Scanned Nov 14, 9:12–9:17 AM PST. Copper Ore 66c–2s 25c [66c–1s 30c], vendor 5c. Light Leather 29c–85c [38c–73c], vendor 15c. Peacebloom 35c–1s 24c [35c–1s 24c]; vendors sell it for 40c. Linen Cloth 25c–43c [28c–43c], vendor 13c. Wool Cloth 1s 34c–2s [1s 34c–1s 90c], vendor 33c. Silk Cloth 1s 98c–2s 73c [2s 12c–2s 73c], vendor 1s 50c. Medium Leather 95c–1s 45c [95c–1s 45c], vendor 50c. Silverleaf 18c–69c [18c–62c]; vendors sell it for 40c. Compared with v8 (Nov 11, ~6:25 PM PST): Copper Ore’s US low is still 66c, and its top is now 2s 25c on PvP Horde (was 1s 87c). Alliance houses top out at 1s 30c. Light Leather’s range is wider (was 31c–53c). Peacebloom’s range is narrower (was 23c–1s 69c). AHledger can count cancelled listings as sales. These are guides, not guaranteed prices; check your own house.',AHCU),
 a9('shared','2026-11-14','Inference — not measured','Wool and silk after the bag recipe change','The Nov 11 Tailoring change raised bolt counts for wool and silk bags. Today’s US medians are Wool 1s 34c–2s and Silk 1s 98c–2s 73c, against vendor values of 33c and 1s 50c. The app has no snapshot from before the change, so it can’t show that the change moved prices. Treat it as a reason to check, not a sure profit.',AHSI),
 a9('shared','2026-11-13','Blizzard confirmed','Refunds mailed for lost training (Nov 9 outage)','Blizzard (Nov 13, 5:36 PM PST): the cost of skill purchases made Mon Nov 9 between 1:17 and 2:17 PM PST, which some players lost in the server problems, has been refunded by in-game mail. If you trained in that hour, check your mailbox.',REFUND),
]
for x in DATA['GOLD']:
 if x['title'].startswith('US auction medians, Nov 11'):x['title']='US auction medians, Nov 11 ~6:25 PM PST (superseded by Nov 14)'
DATA['GOLD']=G9+DATA['GOLD']

R9=[
 a9('paladin','2026-11-14','Resolved — Talents Forever + Blizzard','Judgement change missing from Talents Forever','The changes page now logs both the Nov 11 and Nov 13 Judgement notes as Blizzard notes. The data stays unchanged because attack type isn’t tooltip text.',TFP),
 a9('paladin','2026-11-14','Mostly resolved — Talents Forever','Which talent “Unsealed Fury” is','Talents Forever files Blizzard’s Nov 11 “Unsealed Fury” note under Unsealed Wrath, your Ret capstone. Blizzard hasn’t corrected the name. Either way it only affects groups with a Windfury Totem.',TFP),
 a9('paladin','2026-11-13','Partly resolved — Blizzard Nov 13','Precision and Judgement’s hit','Judgement of Command counts as a melee attack again, so Precision probably covers it (inference). For the other Judgements, which use ranged hit, it’s still unconfirmed whether Precision helps. A Nov 13 forum reply claims only gear or potions raise Judgement hit now, but nobody showed a test.',JUDGWHY),
 a9('paladin','2026-11-14','Still unconfirmed','Shield Specialization mana','The export says blocks restore 4% of max mana, at most once every 3 sec. Forum posts (Nov 13–14) complain about that 3-second limit. One Nov 14 reply says the talent does trigger (it gives 3%). No log and no Blizzard response, so whether it works as written is still open.',SSMANA),
 a9('paladin','2026-11-14','Still unconfirmed','Unsealed Wrath swap efficiency','New opinion threads (Nov 12–14) and one unsourced claim that it “sims” like Holy Shock. Still no controlled kill-time vs mana comparison.',UWDIS),
 a9('warrior','2026-11-14','Still unconfirmed','Reckless Swings health cost','Nothing new since v8. Blizzard’s Nov 2 notes say 25% of base health, and the export has no cost line. Check your live tooltip before relying on it.',TFW),
 a9('warrior','2026-11-11','New unconfirmed — single community report','Reckless Swings and next-swing abilities','A Nov 11 forum post says Reckless Swings’ bonus Rage doesn’t apply to Heroic Strike or Cleave swings. The tooltip says “next 4 melee attacks”. One report, no test. Watch your Rage bar to check.',RSABIL),
 a9('paladin','2026-11-14','Still unconfirmed','Measured leveling rankings','Still no timed comparison of Paladin builds (Ret A, 12/8/31, Prot B). Talents Forever popularity counts show what people pick, not how fast it levels.',PROTDATA),
 a9('warrior','2026-11-14','Still unconfirmed','Measured leveling rankings','Still no timed comparison of Arms vs 2H Fury. The only self-measured post (Prot Warrior, Nov 14) compares Forever with Vanilla, not specs with each other.',PROTDATA),
 a9('shared','2026-11-14','Still unconfirmed','Trainer gates, node tables, realm profit figures','No Blizzard data. AHledger gives dated medians only, with no gold/hour figure. The ore-zone table stays withdrawn.',AHCU),
 a9('shared','2026-11-14','Partly resolved — community data','Live raw-material prices','Refreshed Nov 14 (US medians for 8 materials, see Gold). Still realm-specific and not a profit guarantee.',AHCU),
 a9('shared','2026-11-11','Corrected — Blizzard','Auction House deposit status','The 1 copper minimum and 60-minute mail were pulled on Nov 11 and come with Nov 17 maintenance (US). v8 showed them as live.',AHPULL),
]
drop={('paladin','Precision and Judgement’s ranged hit'),('paladin','Shield Specialization mana'),('paladin','Unsealed Wrath swap efficiency'),('warrior','Reckless Swings health cost'),('shared','Live raw-material prices')}
DATA['RESOLVED']=R9+[r for r in DATA['RESOLVED'] if (r['scope'],r['title']) not in drop]

DATA['OFFICIAL_NOTES']['Judgement']='Blizzard Nov 11: Judgement is a ranged attack (ranged hit, no melee procs). Corrected Nov 13: Judgement of Command is the exception. It counts as a melee attack and activates on-hit effects. All other Judgements stay ranged.'
DATA['OFFICIAL_NOTES']['Seal of Command']='Blizzard Nov 13: Judgement of Command counts as a melee attack and activates on-hit effects again. Other Judgements stay ranged attacks.'
DATA['OFFICIAL_NOTES']['Precision']='Since Nov 13, Judgement of Command counts as a melee attack, so this hit bonus probably applies to it (inference; Blizzard didn’t say which hit chance it uses). Unconfirmed: whether it helps the other Judgements’ ranged hit.'
DATA['OFFICIAL_NOTES']['Unsealed Wrath']='Blizzard Nov 11 (“Unsealed Fury”, filed under this talent by Talents Forever): no longer creates echoes from Windfury Totem attacks. Group-only.'
DATA['OFFICIAL_NOTES']['Berserker Rage']='Blizzard Nov 13: fixed Berserker Rage not removing Sap.'
for rid in [b['rot'] for b in DATA['BUILDS']]:
 em=DATA['ROT'][rid]['emerg']
 DATA['ROT'][rid]['emerg']=[('Since Nov 13, Judgement of Command counts as a melee attack again (on-hit effects, melee). Other Judgements stay ranged attacks (Nov 11), so an occasional miss on those is expected, not a bug.' if x.startswith('Since Nov 11, Judgement is a ranged attack') else x) for x in em]
DATA['WHY']['text'].append('Evidence update (14 Nov): Blizzard made Judgement of Command melee again on Nov 13, which helps both Ret targets (they take Seal of Command at 20) and doesn’t touch Prot B. Talents Forever’s most-planned Ret build is 12/8/31 (popularity, not speed). Forum views on Unsealed Wrath are mixed and unmeasured. No timed data: ranking unchanged, no respec. Your Deflection 12/8/31 stays valid.')
DATA['WWHY'].append('Evidence update (14 Nov): Berserker Rage now removes Sap (mostly a PvP matter). The Windfury off-hand rule doesn’t affect a two-hander. Forum views on Arms and 2H Fury (Nov 12–14) are anecdotal. Ranking unchanged.')
DATA['LOG'] += [[x['title']+' — '+x['text'],x['status'],x['url'],x['scope']] for x in N9+G9+R9]
DATA['LOG'] += [
 ['v8 correction — v8 said every Judgement became a ranged attack (Nov 11). Since Nov 13, Judgement of Command counts as a melee attack and activates on-hit effects again; only the other Judgements stay ranged.','Corrected',HF9,'paladin'],
 ['v8 correction — v8 listed the 1 copper auction deposit and the 60-minute auction-mail fix as live from Nov 10. Blizzard pulled both on Nov 11 (4:48 PM PST); they go live with US weekly maintenance Nov 17 (EU Nov 18).','Corrected',AHPULL,'shared'],
 ['v8 correction — the level-22 milestone and the Ret rotation said Seal of Command comes at 22; both Ret talent orders take it at level 20.','Corrected',TFP,'paladin'],
 ['v8 follow-up — the Pouch of Violet Dust claim window closed Nov 12, 4:30 PM PST; the app now marks the claim expired and keeps the early-December use banner.','Corrected',POUCH,'shared'],
]
DATA['SRC'] += [['Rolling Forever hotfixes, Nov 13 block','Blizzard',HF9,'shared'],['AH changes pulled until Nov 17 (US forum reply)','Blizzard',AHPULL,'shared'],['Delayed Shaman changes live Nov 12 (US forum reply)','Blizzard',SHAMLIVE,'shared'],['EU copy of the hotfix thread (Nov 18 date for EU)','Blizzard',EUHF,'shared'],['Lost training refunds, Nov 13','Blizzard',REFUND,'shared'],['WoW Weekly, Nov 13','Blizzard',WEEKLY,'shared'],['Darkmoon Faire schedule (community)','Wowhead',DMF,'shared'],['AH deposit timeline (community)','Clan Camp Gaming',AHCC,'shared'],['Paladin changes log, checked Nov 14','Talents Forever',TFP,'paladin'],['Warrior changes log, checked Nov 14','Talents Forever',TFW,'warrior'],['Unsealed Wrath threads, Nov 12–14','Player forum',UWBAD,'paladin'],['Paladin Judgement thread, Nov 12–13','Player forum',JUDGWHY,'paladin'],['Shield Specialization mana thread, Nov 14','Player forum',SSMANA,'paladin'],['Arms/Fury threads, Nov 12–14','Player forum',ARMSREW,'warrior'],['Reckless Swings and abilities, Nov 11','Player forum',RSABIL,'warrior'],['Linen, Wool, Silk, Medium Leather, Silverleaf prices, Nov 14','AHledger',AHWO,'shared']]
DATA['AUDIT']={c:dict(generated=json.load(open(ROOT+'/build/exports/'+c+'.json'))['generated'],sha256=hashlib.sha256(open(ROOT+'/build/exports/'+c+'.json','rb').read()).hexdigest(),retrieved='2026-11-14',url='https://talentsforever.com/export/'+c+'.json',prev_generated='2026-11-04',prev_retrieved='2026-11-11',unchanged_since='2026-11-11') for c in ['paladin','warrior']}
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v9 data ready',len(DATA['NEWS']),len(DATA['GOLD']),len(DATA['RESOLVED']),len(DATA['DEADLINES']))

# ======================= v10: stat priorities + Paladin weapon path (researched Nov 15, 2026, ~3:30 PM PST) =======================
DATA['STATS_CHECKED']='2026-11-15, 3:30 PM PST'
DEEP='https://news.blizzard.com/en-us/article/24303313/world-of-warcraft-forever-deep-dive-panel-recap'
DEV2='https://us.forums.blizzard.com/en/wow/t/wow-forever-beta-development-notes-%E2%80%93-updated-november-2/2360696'
WAROCT='https://us.forums.blizzard.com/en/wow/t/warrior-updates-in-todays-beta-build/2369360'
HF13='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-13-2026'
FDB='https://foreverdb.net/stats'
WTAV='https://www.warcrafttavern.com/forever/guides/stats/'
SENSE='https://senseos.gg/guides/wow-forever/stats-explained/'
WH_RET='https://www.wowhead.com/forever/guide/classes/paladin/retribution/stat-priority-pve-dps'
IV_RET='https://www.icy-veins.com/wow-forever/retribution-paladin-melee-dps-pve-stat-priority'
ME_RET='https://www.method.gg/wow-forever/class-guides/retribution-paladin/bis-gear-and-stats'
MOB_PAL='https://mobalytics.gg/wow-forever/classes/paladin-leveling-guide'
HB_RET='https://wowhandbook.com/bis/paladin/retribution/'
ME_PROT='https://www.method.gg/wow-forever/class-guides/protection-paladin/bis-gear-and-stats'
IV_PROT='https://www.icy-veins.com/wow-forever/protection-paladin-tank-pve-stat-priority'
WH_ARMS='https://www.wowhead.com/forever/guide/classes/warrior/arms/stat-priority-pve-dps'
WH_FURY='https://www.wowhead.com/forever/guide/classes/warrior/fury/stat-priority-pve-dps'
IV_ARMS='https://www.icy-veins.com/wow-forever/arms-warrior-melee-dps-pve-stat-priority'
IV_FURY='https://www.icy-veins.com/wow-forever/fury-warrior-melee-dps-pve-stat-priority'
HP_WAR='https://hearthproof.com/classes/warrior/leveling/'
HB_WAR='https://wowhandbook.com/classes/warrior/stat-priority/'
TFX_P='https://talentsforever.com/export/paladin.json';TFX_W='https://talentsforever.com/export/warrior.json'
TAG={'Blizzard':'Blizzard confirmed','Export':'Talents Forever export','Guides':'Guides agree (not Blizzard)','Datamine':'Client datamine via guides','Inference':'Inference (my reasoning)','Unconfirmed':'Unconfirmed','Split':'Guides disagree'}
DATA['STAT_TAGS']=TAG
P=dict(
 rules=[
  ['Hit and critical strike are each one stat for spells, melee and ranged attacks. Blizzard names Retribution Paladins as a beneficiary.','Blizzard',DEEP],
  ['Weapon skill still works, but each item gives less of it. A new item stat reduces the chance your attacks are dodged or parried (guides call it Expertise).','Blizzard',DEEP],
  ['Bonus healing also adds one third as much bonus damage; caster weapons now carry spell damage and healing.','Blizzard',DEEP],
  ['Judgement is a ranged attack and uses ranged hit (Nov 11). Judgement of Command counts as melee again and triggers on-hit effects (Nov 13). Hit is one merged stat, so the same hit gear covers both.','Blizzard',HF13],
  ['Retribution Aura’s damage updates with your spell power (Nov 2 notes).','Blizzard',DEV2],
 ],
 conv=[
  ['Strength','2 melee attack power per point; 14 attack power = +1 weapon DPS; 20 Strength = 1 block value with a shield','Datamine',FDB],
  ['Agility','No attack power for Paladins. About 19.8 Agility = 1% crit at 60 (fewer at lower levels); 2 armor per point','Datamine',FDB],
  ['Intellect','15 mana per point. Spell crit per point at 60: ~59.9 Intellect per 1% (client datamine) vs ~54 (Wowhead) — exact value unconfirmed','Split',FDB],
  ['Intellect → spell damage','Champion of the Light 5/5: spell damage up to 60% of your Intellect','Export',TFX_P],
  ['Stamina','10 health per point','Datamine',FDB],
  ['Spirit','Health and mana regeneration out of casting; the regen formula is server-side and not published','Unconfirmed',FDB],
  ['Ratings on gear','Items show points (e.g. “hit by 10”). One datamine says 10 hit = 1% and 14 crit = 1%; another guide says Blizzard hasn’t published the conversion','Unconfirmed',SENSE],
 ],
 race=[
  ['Ruthless (Human)','+1% critical strike chance with all spells and attacks, always on','Export',TFX_P],
  ['The Human Spirit (Human)','+10% Spirit, so Spirit gear goes a little further between pulls','Export',TFX_P],
  ['Conviction (Ret, 23–25)','+6% crit with all spells and attacks at 3/3','Export',TFX_P],
  ['Vengeance (Ret, 30–32)','After a non-periodic crit: +3% Physical and Holy damage per stack, up to 5, for 30 sec. This is why crit gains value from 30','Export',TFX_P],
  ['Two-Handed Weapon Specialization (Ret, 26–28)','+6% Physical and Holy damage with a two-hander','Export',TFX_P],
  ['Seal of Command (20)','Procs deal Holy damage equal to 70% of normal weapon damage, so weapon damage per swing drives it','Export',TFX_P],
  ['Holy Strike','Deals a % of weapon damage (25% at rank 1 up to 50% at rank 8, Nov 2 notes) plus Holy damage','Blizzard',DEV2],
  ['Divine Strength (Ret 41–45; Prot 46–50)','+10% Strength','Export',TFX_P],
  ['Champion of the Light (Ret 35–39)','Intellect becomes spell damage (60%). Before 35, Intellect is mana only','Export',TFX_P],
  ['Divine Intellect (Ret 53–57)','+10% total Intellect','Export',TFX_P],
  ['Precision (Ret 58–60; Prot 15–17)','+3% hit. Covers Judgement of Command (melee); whether it covers the other, ranged Judgements is unconfirmed','Export',TFX_P],
  ['Shield Specialization (Prot 21–22)','Blocks restore 4% of maximum mana (once per 3 sec), so a bigger mana pool returns more per block (inference from the tooltip)','Export',TFX_P],
 ],
 builds={
  'retA':dict(diff='Recommended target. Benediction 5/5 (−10% instant mana costs) means mana is rarely the limit while leveling.',phases=[
   dict(lo=10,hi=34,label='Levels 10–34',order=[
    ['Weapon damage: highest-DPS slow two-hander','Seal of Command (70% of weapon damage), Holy Strike and every swing scale from weapon damage; Two-Handed Weapon Specialization adds 6% at 26. Every guide checked ranks the weapon first.','Export'],
    ['Hit and Expertise, whenever an item offers them','A miss, dodge or parry also loses that swing’s Seal proc. Merged hit covers swings, Judgement of Command and ranged Judgements alike. Rare on leveling gear, and no leveling cap is confirmed, so don’t chase it.','Guides'],
    ['Strength','2 attack power per point: more swing, Holy Strike and Seal of Command damage.','Datamine'],
    ['Stamina','Solo, staying alive and resting less is kill speed. Mobalytics ranks it right after the weapon for leveling.','Inference'],
    ['Crit and Agility','Ruthless gives 1% and Conviction 6% from 23, and Vengeance (30) turns crits into stacking damage. 20 Agility ≈ 1% crit.','Export'],
    ['Spell power','Adds to the Holy part of Seals, Judgement and Holy Strike. Forever coefficients aren’t published (Wowhead estimates ~0.43 per point on most).','Unconfirmed'],
    ['Intellect and Spirit','Mana only until Champion of the Light at 35. Pick them over nothing, not over the stats above.','Export'],
   ]),
   dict(lo=35,hi=60,label='Levels 35–60 (after Champion of the Light)',order=[
    ['Weapon damage: slow two-hander','Still your biggest upgrade by far.','Guides'],
    ['Hit and Expertise when offered','Same reasons as before; more of it appears on gear in the 40s–50s.','Guides'],
    ['Strength ≈ spell power','Guides split here: Wowhead and Method put spell power above Strength, Icy Veins the reverse. Divine Strength (+10%) at 41 tilts it toward Strength for this build. Compare whole items.','Split'],
    ['Intellect','60% becomes spell damage, plus mana; Divine Intellect adds 10% from 53. Items with Strength and Intellect together are strong.','Export'],
    ['Crit and Agility','Keeps Vengeance stacks rolling.','Export'],
    ['Stamina, then Spirit','Survival and downtime.','Inference'],
   ])]),
  'retAlt':dict(diff='Same order as Ret A with one difference: Benediction is only 1/5 (−2% instant costs) and Deflection adds 5% parry. Instants cost more mana, so Intellect and Spirit sit one step higher before 35 (inference). Parry is defensive and doesn’t change the damage stats.',phases=[
   dict(lo=10,hi=34,label='Levels 10–34',order=[
    ['Weapon damage: highest-DPS slow two-hander','Same reasons as Ret A.','Export'],
    ['Hit and Expertise, whenever offered','Lost swings also lose Seal procs.','Guides'],
    ['Strength','2 attack power per point.','Datamine'],
    ['Stamina','Survival and less resting.','Inference'],
    ['Intellect and Spirit','With only 1/5 Benediction your instants cost more, so a bigger pool means fewer drinks (inference). The Human Spirit adds 10% Spirit.','Inference'],
    ['Crit and Agility','Ruthless 1%, Conviction 6% at 23, Vengeance at 30.','Export'],
    ['Spell power','Holy part of your damage; coefficients unpublished.','Unconfirmed'],
   ]),
   dict(lo=35,hi=60,label='Levels 35–60',order=[
    ['Weapon damage: slow two-hander','Biggest upgrade.','Guides'],
    ['Hit and Expertise when offered','Same reasons.','Guides'],
    ['Strength ≈ spell power','Guides disagree; Divine Strength at 41 favors Strength.','Split'],
    ['Intellect','Spell damage (60%) and the mana this variant needs; Divine Intellect from 53.','Export'],
    ['Crit and Agility','Vengeance uptime.','Export'],
    ['Stamina, then Spirit','Survival and downtime.','Inference'],
   ])]),
  'protB':dict(diff='Shield-and-one-hander leveling build. No Champion of the Light, so Intellect stays a mana stat; Shield Specialization makes that mana pool pay back on every block.',phases=[
   dict(lo=10,hi=29,label='Levels 10–29',order=[
    ['One-hand weapon damage, plus a shield with good armor','Seals and Holy Strike still scale with weapon damage; Toughness adds 4% armor from items.','Export'],
    ['Stamina and armor','You pull more mobs at once than Ret does; health and armor keep pulls safe.','Inference'],
    ['Strength','2 attack power per point and 1 block value per 20 with a shield.','Datamine'],
    ['Intellect','Mana for Consecration-based pulls. From 21, Shield Specialization returns 4% of maximum mana per block, so more Intellect means more mana back (inference from the tooltip).','Inference'],
    ['Spell power','Consecration and Seal damage; Forever coefficients unpublished.','Unconfirmed'],
    ['Hit and Expertise when offered','Precision already gives 3% from 15.','Export'],
    ['Defense and block','Anticipation (+12 Defense) arrives at 29. Small value solo next to Stamina and armor.','Inference'],
    ['Crit and Agility','Ruthless gives 1%. Reckoning triggers on blocks and crits you receive, not crits you deal.','Export'],
   ]),
   dict(lo=30,hi=60,label='Levels 30–60 (Holy Shield and up)',order=[
    ['One-hand weapon damage and shield armor','Same as before.','Export'],
    ['Stamina and armor','Same as before.','Inference'],
    ['Spell power ≈ Strength','Holy Shield (30) and Consecration add Holy damage on every pack, so spell power rises (inference); Divine Strength (+10%) arrives at 46.','Inference'],
    ['Intellect','Mana pool and Shield Specialization returns.','Inference'],
    ['Hit and Expertise when offered','Same as before.','Guides'],
    ['Defense, block, then crit and Agility','Defense matters for dungeon tanking at 60, much less solo.','Inference'],
   ])]),
 },
 n60=[
  ['Wowhead (Ret, updated Oct 31): weapon skill > weapon DPS and speed > hit (9%) > Expertise (6.5%) > spell damage > Intellect > Strength and attack power > Agility and crit > Stamina.','Guides',WH_RET],
  ['Icy Veins (Unsealed Wrath Ret, reviewed Nov 4): weapon damage > hit (8%) > Expertise (6.5%) > Strength > spell power.','Guides',IV_RET],
  ['Method (Ret, “early assumption”): hit (8%) > Expertise (6.5%) > spell power > Strength and attack power > Intellect > crit.','Guides',ME_RET],
  ['Prot at 60 is about raid tanking. Method: Defense to 440 > Stamina > hit > Expertise > spell power. Icy Veins: Stamina, Defense to 440, spell power, Intellect, Strength.','Guides',ME_PROT],
  ['Every list is built from beta data capped at 30 and says it will change. The hit and Expertise caps are carried over from Classic math; Blizzard hasn’t published them.','Unconfirmed',WH_RET],
 ],
 unconf=[
  ['Hit cap. Guides say 8% or 9% against raid bosses and 5% against same-level mobs; Blizzard hasn’t published one.',WH_RET],
  ['Expertise cap (guides say 6.5%) and how many points equal 1%.',SENSE],
  ['How many rating points equal 1% hit or crit on items.',SENSE],
  ['Spell power coefficients for Seals, Judgement and Holy Strike in Forever.',WH_RET],
  ['Whether Precision covers the ranged Judgements (it covers Judgement of Command, which is melee).',HF13],
  ['Intellect per 1% spell crit (59.9 vs ~54) and Spirit regeneration values.',FDB],
  ['Haste: it exists on a few items; nobody has measured it for Ret.',WH_RET],
 ],
)
W=dict(
 rules=[
  ['Hit and critical strike are each one stat for spells, melee and ranged attacks; Blizzard says this makes Warriors’ Taunts more reliable.','Blizzard',DEEP],
  ['Weapon skill still works, but each item gives less of it. A new item stat reduces the chance your attacks are dodged or parried (guides call it Expertise).','Blizzard',DEEP],
  ['Critical strikes generate 100% more Rage (was 75%), from the Oct 1 PT beta notes.','Blizzard',WAROCT],
  ['Racials no longer raise weapon skill. The Dwarf list in the live export is Find Treasure, Stoneform, Artisan’s Precision and Big Game Hunter; the Mace Specialization described at BlizzCon isn’t in it.','Export',TFX_W],
 ],
 conv=[
  ['Strength','2 melee attack power per point; 14 attack power = +1 weapon DPS','Datamine',FDB],
  ['Agility','No melee attack power. About 20 Agility = 1% crit at 60 (fewer at lower levels); 2 armor per point','Datamine',FDB],
  ['Stamina','10 health per point','Datamine',FDB],
  ['Spirit','Health regeneration out of combat only; formula not published','Unconfirmed',FDB],
  ['Rage per swing','Guides say white-swing Rage is normalized: about weapon speed × 4.5 for a two-hander, doubled on a crit. Not in Blizzard’s notes','Guides',IV_ARMS],
  ['Ratings on gear','Items show points. One datamine says 10 hit = 1% and 14 crit = 1%; another guide says the conversion isn’t published','Unconfirmed',SENSE],
 ],
 race=[
  ['Artisan’s Precision (Dwarf)','+1% hit with spells and attacks, always on','Export',TFX_W],
  ['Big Game Hunter (Dwarf)','+5% damage against Beasts; situational, not a stat','Export',TFX_W],
  ['Two-Handed Weapon Specialization (Arms 25–27; Fury 56–58)','+6% damage with two-handed weapons','Export',TFX_W],
  ['Deep Wounds (Arms 20–22; Fury 53–55)','Your crits apply a bleed for 60% of average weapon damage over 12 sec','Export',TFX_W],
  ['Improved Overpower (Arms 18–19)','+50% crit chance on Overpower','Export',TFX_W],
  ['Impale (Arms 28–29; Fury 59–60)','+20% crit damage bonus on abilities','Export',TFX_W],
  ['Weaponmaster (Arms 33–37)','Axe or polearm: +5% crit. Mace or staff: ignore 15% armor. Sword: 5% extra-attack chance. Your weapon type changes what crit is worth','Export',TFX_W],
  ['Cruelty (Fury 10–14; Arms 41–45)','+5% melee crit','Export',TFX_W],
  ['Unbridled Wrath (Fury 15–19)','60% chance for +1 Rage when you deal melee damage, so landed hits matter','Export',TFX_W],
  ['Flurry (Fury 37–39)','+30% attack speed for 3 swings after a melee crit','Export',TFX_W],
  ['Bloodthirst (Fury 40)','Damage equal to 45% of attack power plus a flat amount, so Strength scales it directly','Export',TFX_W],
 ],
 builds={
  'arms':dict(diff='Default. Mortal Strike, Overpower and Slam all hit for weapon damage plus a flat amount, so a slow two-hander is the core.',phases=[
   dict(lo=10,hi=32,label='Levels 10–32',order=[
    ['Weapon damage: slow two-hander with a high top end','Overpower, Slam and later Mortal Strike deal weapon damage plus a bonus; Two-Handed Weapon Specialization adds 6% at 25. Every guide checked puts the weapon first.','Guides'],
    ['Strength','2 attack power per point; all damage scales with it.','Datamine'],
    ['Hit (and Expertise) when offered','Artisan’s Precision already gives 1%. Guides say a miss or dodge also costs that swing’s Rage. No leveling cap is confirmed.','Guides'],
    ['Crit','Blizzard: crits give 100% more Rage. Deep Wounds (20), Improved Overpower (18) and Impale (28) all feed on crit.','Blizzard'],
    ['Agility','20 Agility ≈ 1% crit, plus armor and dodge.','Datamine'],
    ['Stamina','Survival; Victory Rush heals a share of maximum health.','Inference'],
   ]),
   dict(lo=33,hi=60,label='Levels 33–60 (Weaponmaster, Mortal Strike, Cruelty)',order=[
    ['Weapon damage: slow two-hander','Still first. Weaponmaster makes the type matter: an axe or polearm adds 5% crit, a mace ignores 15% armor.','Export'],
    ['Strength ≈ crit','Crit climbs with Weaponmaster (axe/polearm) and Cruelty (+5% at 41). Wowhead’s rule of thumb: an item with 1.5× more Agility than Strength usually wins (a guide estimate).','Split'],
    ['Hit and Expertise when offered','Same reasons; more appears on gear late.','Guides'],
    ['Agility','Crit, armor and dodge.','Datamine'],
    ['Stamina','Survival.','Inference'],
   ])]),
  'fury2h':dict(diff='Alternative. Cruelty first makes crit valuable from level 10, and Bloodthirst at 40 scales with attack power.',phases=[
   dict(lo=10,hi=39,label='Levels 10–39',order=[
    ['Weapon damage: two-hander','White swings and every weapon ability scale with it.','Guides'],
    ['Strength','2 attack power per point.','Datamine'],
    ['Crit','Cruelty +5% from 10, 100% more Rage on crits (Blizzard), Flurry at 37 adds 30% attack speed after a crit.','Blizzard'],
    ['Hit (and Expertise) when offered','Unbridled Wrath only adds Rage on hits that land; Artisan’s Precision gives 1%.','Export'],
    ['Agility','≈1% crit per 20.','Datamine'],
    ['Stamina','Blood Craze heals you after big hits; more health makes that worth more.','Inference'],
   ]),
   dict(lo=40,hi=60,label='Levels 40–60 (Bloodthirst and up)',order=[
    ['Weapon damage: two-hander','Still first.','Guides'],
    ['Strength ≈ crit','Bloodthirst deals 45% of attack power; Flurry, Deep Wounds (53) and Impale (59) reward crit. Wowhead World of handbook-style weights rank crit first for Fury; Icy Veins puts hit and Expertise first.','Split'],
    ['Hit and Expertise when offered','Same reasons.','Guides'],
    ['Agility','Crit, armor and dodge.','Datamine'],
    ['Stamina','Survival.','Inference'],
   ])]),
 },
 n60=[
  ['Wowhead (Arms, Nov 4): hit to 8% > Expertise to 6.5% > crit > Strength > Agility > haste. Says it’s speculative because beta stopped at 30.','Guides',WH_ARMS],
  ['Wowhead (Fury, Oct 29): weapon skill to 305 > hit to 9% > crit > Strength > Agility > Stamina.','Guides',WH_FURY],
  ['Icy Veins (Arms and Fury, Nov 4): weapon DPS > hit > Expertise > crit > Strength.','Guides',IV_ARMS],
  ['Hearthproof (leveling Arms/Fury): two-hand weapon DPS > Strength > hit > crit > Agility > Stamina; hit before Strength against higher-level mobs.','Guides',HP_WAR],
  ['The 8% / 9% hit and 6.5% Expertise caps are carried over from Classic math; Blizzard hasn’t published them.','Unconfirmed',WH_ARMS],
 ],
 unconf=[
  ['Hit cap. Guides say 8% or 9% against raid bosses and 5% against same-level mobs; Blizzard hasn’t published one.',WH_ARMS],
  ['Expertise cap (guides say 6.5%) and how many points equal 1%.',SENSE],
  ['How many rating points equal 1% hit or crit on items.',SENSE],
  ['Normalized Rage per swing (guides’ formula, not in Blizzard notes).',IV_ARMS],
  ['Wowhead’s “1.5× Agility beats Strength” rule of thumb.',WH_ARMS],
  ['Haste value: rare on gear and unmeasured.',WH_ARMS],
 ],
)
# fix wording slip in fury 40-60 Split note
for ph in W['builds']['fury2h']['phases']:
 for r in ph['order']:
  r[1]=r[1].replace('Wowhead World of handbook-style weights rank crit first for Fury','One stat-weight site (wowhandbook) ranks crit first for Fury')
DATA['STATS']={'pal':P,'war':W}
DATA['STAT_SRC']={'pal':[['Deep Dive panel recap (stat merge, Expertise-type stat, weapon skill)','Blizzard',DEEP],['Beta development notes, updated Nov 2 (Holy Strike %, Retribution Aura)','Blizzard',DEV2],['Hotfixes Nov 13 (Judgement of Command melee)','Blizzard',HF13],['Paladin talent export (Nov 10, build 70888)','Talents Forever',TFX_P],['Stats explained (client datamine)','foreverdb.net',FDB],['Stats & attributes','Warcraft Tavern',WTAV],['Ret stat priority (Oct 31)','Wowhead',WH_RET],['Ret stat priority (Nov 4)','Icy Veins',IV_RET],['Ret stats','Method',ME_RET],['Paladin leveling stats','Mobalytics',MOB_PAL],['Ret stat weights','wowhandbook',HB_RET],['Prot stats','Method',ME_PROT],['Prot stats','Icy Veins',IV_PROT],['Stats explained','SenseOS',SENSE]],
 'war':[['Deep Dive panel recap (stat merge, Expertise-type stat, weapon skill)','Blizzard',DEEP],['Warrior beta update, Oct 1 PT (crit Rage +100%)','Blizzard',WAROCT],['Warrior talent export (Nov 10, build 70888)','Talents Forever',TFX_W],['Stats explained (client datamine)','foreverdb.net',FDB],['Stats & attributes','Warcraft Tavern',WTAV],['Arms stat priority (Nov 4)','Wowhead',WH_ARMS],['Fury stat priority (Oct 29)','Wowhead',WH_FURY],['Arms stat priority (Nov 4)','Icy Veins',IV_ARMS],['Fury stat priority (Nov 4)','Icy Veins',IV_FURY],['Warrior leveling','Hearthproof',HP_WAR],['Warrior stat weights','wowhandbook',HB_WAR],['Stats explained','SenseOS',SENSE]]}
TIW='https://www.todayinwow.com/forever/item/verigans-fist-6953'
FORG='https://forg.gg/en/forever/tips/verigans-fist'
CWF='https://classicwowforever.com/weapons/paladin/'
IVQ='https://www.icy-veins.com/wow-forever/paladin-class-quests'
LOCK1='https://us.forums.blizzard.com/en/wow/t/verigans-fist-questbreadcrumb-quests-not-offered-locked-out/2406103'
LOCK2='https://us.forums.blizzard.com/en/blizzard/t/tome-of-valor-bug/60505'
LOCK3='https://us.forums.blizzard.com/en/wow/t/test-of-righteousness-quest-bug/2416375'
DATA['WEAPONS']={'pal':dict(
 path=[
  [14,'Ironforge Greathammer','Two-hand mace 3.10 · 16.0 DPS · chance on hit: 42 Fire damage','Quest “Old Ironforge Incursion”, The Hall of Thanes (new in Forever)',CWF],
  [16,"Rhahk'Zor's Hammer",'Two-hand mace 3.20 · 18.4 DPS · +8 Stamina, +8 spell power · bind on pickup','Rhahk’Zor, The Deadmines',CWF],
  [18,"Smite's Mighty Hammer",'Two-hand mace 3.50 · 19.7 DPS · +11 Strength, +4 Agility','Mr. Smite, The Deadmines',CWF],
  [20,"Verigan's Fist",'Two-hand mace 3.20 · 65–99 · 25.6 DPS · +6 Intellect, +5 Stamina, +10 Spirit · item level 31 · Holy Forgefire: chance on hit for 39–59 Holyfire damage, tripled against Fire and Earth Elementals','Paladin class quest chain (checklist below); Forever Live data',TIW],
  [26,'Strike of the Hydra','25.6 DPS, same as Verigan’s Fist, so not an upgrade on DPS alone; compare stats in game','Aku’mai, Blackfathom Deeps',CWF],
  [28,"Guardian's Dualblade",'Two-hand axe 3.50 · 27.9 DPS · when damaged, 33% chance for +1080 armor for 12 sec (1 min cooldown)','Unstable Sentinel, City of Dalaran (new in Forever)',CWF],
  [29,'Corpsemaker','Two-hand axe 3.80 · 28.9 DPS · +15 Strength, +8 Stamina','Overlord Ramtusk, Razorfen Kraul',CWF],
  [31,'Heavehammer','27.7 DPS · quest reward (choose one); required level not listed, guides place it around 28–31','Quest “Prehistoric Prism”, Excavation Site: Wetlands (quest level 31)',CWF],
 ],
 notes=[
  ['Verigan’s Fist is the best two-hander you can get at 20 by DPS (25.6, about 6 more than Smite’s Mighty Hammer) and stays your best until about 28–29. It has no Strength or spell power, so the stat lines on Smite’s and Rhahk’Zor’s hammers narrow the gap a little.','Guides',CWF],
  ['The level-20 stats changed in Forever: +5 Stamina and +10 Spirit (were +7 and +12), with the new Holy Forgefire proc added in the Oct 1 beta build. Nobody has published its proc rate.','Datamine',TIW],
  ['Paladins can use two-handed axes, so Guardian’s Dualblade and Corpsemaker count.','Guides',CWF],
  ['Icy Veins: the chain opens at 20, but guides suggest 22 or higher before the dungeon steps.','Guides',IVQ],
 ],
 chain=[
  ['Reach level 20','Guides suggest 22+ before the dungeon steps; leveling slowly helps.'],
  ['The Tome of Valor: Duthorian Rall, Cathedral of Light, Stormwind (50.5, 47.5)','Or Brandur Ironhammer, Mystic Ward, Ironforge. Turn it in, use the Tome, then talk to Duthorian Rall again.'],
  ['Find Daphne Stilwell in southern Westfall (41.7, 89.2)','Accepting her quest brings Defias attackers to her house.'],
  ['Defend Daphne Stilwell, then report back to Duthorian Rall','The quest fails if either of you dies. Fight next to her.'],
  ['The Test of Righteousness: Jordan Stilwell outside the Ironforge gate (52.5, 36.9)','He gives you Jordan’s Weapon Notes listing four materials.'],
  ['Whitestone Oak Lumber: Goblin Woodcarvers in The Deadmines','They’re near Sneed.'],
  ['Pick up Bailor’s Ore Shipment from Bailor Stonehand in Thelsamar (36.0, 44.9)','Get this quest before going to the ogres.'],
  ['Jordan’s Ore Shipment from Mo’grosh Stronghold, Loch Modan (71.6, 21.6); Bailor refines it','Ore pile or elite ogres (levels 18–20). Don’t delete the refined ore (see the warning).'],
  ['Jordan’s Smithing Hammer: click Jordan’s Hammer inside Shadowfang Keep',''],
  ['Seeking the Kor Gem: Thundris Windweaver in Auberdine (37.4, 40.1)','Take this before hunting the gem; Thundris purifies it.'],
  ['Corrupted Kor Gem: Blackfathom Tide Priestesses and Oracles around the Blackfathom Deeps entrance, Zoram Strand (13.3, 12.6)','Sea Witches inside the dungeon drop it too. Bring it to Thundris for the Purified Kor Gem.'],
  ['Hand all four materials to Jordan Stilwell and take Verigan’s Fist','Wait for him to finish forging.'],
 ],
 warn=[
  ['Nov 8, 1:10 AM PST','An addon abandoned some quests; afterwards none of the breadcrumb quests were offered by Duthorian Rall or the trainers (“locked out”).',LOCK1],
  ['Nov 11','After failing The Tome of Valor, the Stormwind quest-giver wouldn’t offer it again.',LOCK2],
  ['Nov 14, 5:53 PM PST','Deleting a duplicate refined ore abandoned the ore quest, and the whole Test of Righteousness chain was lost.',LOCK3],
 ],
 warnsum='Three player reports (Nov 8, 11 and 14), with no Blizzard reply yet: don’t abandon any step, don’t delete chain items, and turn off addons that auto-abandon quests. If you fail the Daphne defense, try a GM ticket rather than abandoning.',
 srcs=[["Verigan's Fist item page (Forever Live)",'Today in WoW',TIW],["Verigan's Fist chain guide",'ForG',FORG],['Paladin weapons 1–60 (checked Nov 8, build 70862)','classicwowforever.com',CWF],['Paladin class quests (reviewed Nov 4)','Icy Veins',IVQ],['Lockout report, Nov 8','Player forum',LOCK1],['Tome of Valor retake report, Nov 11','Player forum',LOCK2],['Test of Righteousness lost-chain report, Nov 14','Player forum',LOCK3]],
)}
DATA['SRC'] += [[t+' ('+p+')','Stat research',u,'paladin'] for t,p,u in DATA['STAT_SRC']['pal']]+[[t+' ('+p+')','Stat research',u,'warrior'] for t,p,u in DATA['STAT_SRC']['war']]+[[t,p,u,'paladin'] for t,p,u in DATA['WEAPONS']['pal']['srcs']]
DATA['LOG'] += [
 ['v10 — stat priorities added for Ret A, Ret A-alt (Deflection 12/8/31) and Prot B. Each step is tagged Blizzard, Talents Forever export, guides, datamine, inference or unconfirmed. No hit or Expertise cap is presented as confirmed.','Added',DEEP,'paladin'],
 ['v10 — stat priorities added for Arms and 2H Fury. Each step is tagged Blizzard, Talents Forever export, guides, datamine, inference or unconfirmed. No hit or Expertise cap is presented as confirmed.','Added',DEEP,'warrior'],
 ['v10 — Dwarf racials re-checked against the export: Artisan’s Precision (+1% hit) and Big Game Hunter are live; the Mace Specialization described at BlizzCon is not in the live list.','Checked',TFX_W,'warrior'],
 ['v10 — Verigan’s Fist weapon path and a 12-step autosaving chain checklist added, with three player lockout reports (Nov 8, 11, 14).','Added',TIW,'paladin'],
]
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v10 data ready',len(DATA['STATS']['pal']['builds']),len(DATA['STATS']['war']['builds']),len(DATA['WEAPONS']['pal']['chain']))

# ======================= v11: Jordan plays Ret A (Benediction); the Deflection variant is removed (Nov 15, 2026) =======================
_alt=[b for b in DATA['BUILDS'] if b['id']=='retAlt']
DATA['LEGACY_ALT']=dict(id='retAlt',code='050050002-503-51233001201301351-11',order=[x['t'] for x in _alt[0]['order']]) if _alt else DATA.get('LEGACY_ALT')
DATA['BUILDS']=[b for b in DATA['BUILDS'] if b['id']!='retAlt']
RA=DATA['BUILDS'][0];assert RA['id']=='retA'
RA.update(name='Ret 2H Benediction (your build)',short='Ret 2H Benediction (your build)',rank='#1',
 blurb='Your build: a slow two-hander with Seal of Command and Benediction 5/5 (−10% mana on every instant). The fastest solo kills with the least downtime.')
for p in RA['order']:
 if p['note'].startswith('wowfdb puts this at 55–59. Its last point goes into Deflection'):
  p['note']='wowfdb puts this at 55–59; this build spends 58–60 on Precision instead. +10% Int feeds Champion of the Light'
DATA['ORDER']['pal']=RA['order']
DATA['TARGET']={'pal':{'name':'Your build: Ret 2H Benediction 12/8/31','url':RA['url']}}
DATA['STATS']['pal']['builds'].pop('retAlt',None)
DATA['STATS']['pal']['builds']['retA']['diff']='Your build. Benediction 5/5 (−10% instant mana costs) means mana is rarely the limit while leveling.'
# Route/Now band talent text regenerated from your build's order
for band in DATA['PAL']:
 seg=[p for p in RA['order'] if band['min']<=p['lv']<=band['max']]
 if not seg:continue
 runs=[]
 for p in seg:
  n=p['t'].split(':')[1]
  if runs and runs[-1][2]==n:runs[-1][1]=p['lv']
  else:runs.append([p['lv'],p['lv'],n])
 cnt={};txt=[]
 for a,b,n in runs:
  before=sum(1 for p in RA['order'] if p['t'].split(':')[1]==n and p['lv']<a);k=before+(b-a+1)
  mx=sum(1 for p in RA['order'] if p['t'].split(':')[1]==n)
  txt.append(f"{a}{'–'+str(b) if b>a else ''}: {n} {k}/{mx}" if mx>1 else f"{a}: {n}")
 band['talents']='. '.join(txt)
REPL={
 'The Judgement-to-ranged change hits all three builds equally.':'The Judgement-to-ranged change hits both builds equally.',
 'All three targets and their 10→60 orders are still valid.':'Both targets and their 10→60 orders are still valid.',
 ' Builds: both Ret targets (Ret A and your Deflection 12/8/31) take Seal of Command at 20 and Unsealed Wrath at 40,':' Builds: your Ret build takes Seal of Command at 20 and Unsealed Wrath at 40,',
 ' with the same points as this app’s Ret A. Your Deflection variant has the same 12/8/31 split.':' with the same points as your build (Ret A).',
 'unchanged rank caps, rows and prerequisites for A, A-alt and B. All three targets remain valid.':'unchanged rank caps, rows and prerequisites for both Paladin targets. Both remain valid.',
 ' v7 adopts that order for A and adapts it for A-alt: refunds earlier and less walking suit deliberate solo questing. Both endpoints remain 12/8/31.':' v7 adopts that order for your Ret build: refunds earlier and less walking suit deliberate solo questing. The endpoint remains 12/8/31.',
 'which helps both Ret targets (they take Seal of Command at 20)':'which helps your Ret build (Seal of Command at 20)',
 ' Your Deflection 12/8/31 stays valid.':'',
 'v10 — stat priorities added for Ret A, Ret A-alt (Deflection 12/8/31) and Prot B.':'v10 — stat priorities added for Ret A and Prot B.',
 '(the Seal of Command talent comes at 20 in both Ret orders)':'(the Seal of Command talent comes at 20 in your Ret order)',
 '(talent, level 20 in both Ret orders)':'(talent, level 20 in your Ret order)',
 'both Ret talent orders take it at level 20.':'the Ret talent order takes it at level 20.',
}
def _fix(o):
 if isinstance(o,dict):
  for k in list(o):
   if k in('IMG','BG','TREES','ABIL','AICON','TICON','LEGACY_ALT'):continue
   o[k]=_fix(o[k])
  return o
 if isinstance(o,list):return [_fix(x) for x in o]
 if isinstance(o,str):
  for a,b in REPL.items():o=o.replace(a,b)
 return o
DATA=_fix(DATA)
DATA['LOG'].append(['v11 — your build is Ret A (Benediction 5/5, 12/8/31). The other 12/8/31 variant was removed from the build selector, talent orders, stat priorities, news and docs. Saves that targeted it switch to Ret A; a talent allocation that exactly followed that variant’s order is converted to Ret A’s order at the same point count, and any other manual allocation is kept as is.','Changed',RA['url'],'paladin'])
# guard: nothing Paladin-visible still names the removed variant (Warrior Arms:Deflection is a different talent)
_s=json.dumps({k:v for k,v in DATA.items() if k not in ('IMG','BG','TREES','ABIL','AICON','TICON','LEGACY_ALT','WAR','WARBUILDS','ORDER')},ensure_ascii=False)
for bad in ['all three builds','All three targets','retAlt','A-alt','51233001201301351','your original','Deflection variant','Deflection 12/8/31']:
 assert bad not in _s,bad
_pal=json.dumps([DATA['PAL'],DATA['BUILDS'],DATA['ORDER']['pal'],DATA['STATS']['pal'],[x for k in ('NEWS','GOLD','RESOLVED') for x in DATA[k] if x['scope']!='warrior'],[r for r in DATA['LOG'] if r[3]!='warrior'],DATA['WHY'],DATA['ROT']['pal'],DATA['MS']['pal']],ensure_ascii=False)
assert 'Deflection' not in _pal,_pal[_pal.find('Deflection')-200:_pal.find('Deflection')+50]
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v11 data ready',[b['id'] for b in DATA['BUILDS']],len(DATA['LEGACY_ALT']['order']))

# ======================= v12: Nov 14–19 news sweep + level 25 / Legacy perks (researched Nov 19, 2026, ~8:45 AM PST) =======================
HF17='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-november-17-2026'
LEGBZ='https://news.blizzard.com/en-us/article/24307383/get-to-know-the-world-of-warcraft-forever-legacy-system'
LEGTF='https://talentsforever.com/legacy'
LEGWH='https://www.wowhead.com/forever/guide/legacy-system-overview-rewards'
TALQ='https://eu.forums.blizzard.com/en/wow/t/question-about-talented-legacy-points/641315'
TALDEF='https://us.forums.blizzard.com/en/wow/t/unlearning-your-talented-legacy-perk-would-put-you-at-a-talent-point-deficit/2420302'
TALDEF2='https://eu.forums.blizzard.com/en/wow/t/resetting-legacy-points-at-60-issues-with-talented-perk/643244'
TALWH='https://www.wowhead.com/forever/spell=1225474/talented'
LEGSF='https://speedingfines.gg/guides/legacy-system/'
TIERL='https://wowforevertierlist.com/legacy/perks/best-for-leveling'
AHWH='https://www.wowhead.com/forever/news/auction-house-minimum-deposit-reduced-to-1-copper-in-wow-forever-383917'
AHBE='https://wowforever.be/news/1-copper-deposit-waits-until-17-november/'
AHTO='https://teamoverpowered.com/forever/news/auction-house-minimum-deposit-1-copper-november-17/'
TFP12='https://talentsforever.com/paladin/changes';TFW12='https://talentsforever.com/warrior/changes'
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-11-19, 8:45 AM PST'
DATA['DATA_V']=12;DATA['NEW_LABEL']='New since Nov 14';DATA['NEW_LABELS']={'9':'New since Nov 11','12':'New since Nov 14'}
def a12(*x):
 r=article(*x);r['v']=12;return r
N12=[
 a12('paladin','2026-11-19','Your level 25 — Blizzard confirmed (challenge list)','Level 25 earned your first Legacy point','“Novice Paladin: reach level 25 for the first time on a Paladin” is a Legacy challenge worth 1 account-wide point (Blizzard’s Legacy post; Talents Forever’s list of 65 challenges). Experienced Paladin (45) and Master Paladin (60) add one each. Open the Legacy panel with Y or the shield on the menu. What to buy and why: Talents tab → “Level 25”.',LEGBZ),
 a12('paladin','2026-11-17','Blizzard confirmed — tank set; Prot B only','Soulforge Armor now has Spell Power; Blizzard leans Paladin tanks toward Spell Power','Blizzard, Nov 17: “Soulforge Armor (upgraded Dungeon Set for tanks) now has Spell Power (was Strength).” Developer note: “We are leaning more into Paladin tanks favoring Spell Power as their primary stat for dealing damage.” Your Ret A build is unaffected. The Prot B stat list now ranks spell power above Strength for damage.',HF17),
 a12('paladin','2026-11-19','Data check','Talents Forever: no Paladin talent change since Nov 10','The Paladin export re-fetched Nov 19 is byte-identical to Nov 14 (sha256 ac9c7b46…). The changes page is still checked against build 70888 (Nov 10). Blizzard’s Nov 16–17 notes have no Paladin talent or spell change. Your Ret A order and target stay as they are; no respec.',TFP12),
 a12('warrior','2026-11-16','Blizzard confirmed','Fury: Cleave and Heroic Strike now trigger Unbridled Wrath and Reckless Swings','Blizzard, Nov 16: fixed Unbridled Wrath not being activated by Cleave or Heroic Strike, Flurry stacks being consumed by Cleave or Heroic Strike, and Reckless Swings not being activated by Cleave or Heroic Strike. This helps the 2H Fury plan (more Rage from Unbridled Wrath, Flurry kept for auto-attacks). Arms is unaffected. No timed data, so the ranking is unchanged.',HF17),
 a12('warrior','2026-11-16','Blizzard confirmed','Legacy of Valor is offered again','Blizzard, Nov 16: “Fixed an issue that prevented the Revered Champion from offering Legacy of Valor to qualified Warriors.” Blizzard doesn’t give the requirements; if it was missing for you, check the Revered Champion again.',HF17),
 a12('warrior','2026-11-19','Data check','Talents Forever: no Warrior talent change since Nov 10','The Warrior export re-fetched Nov 19 is byte-identical (sha256 f8107166…). The changes page is still checked against build 70888 (Nov 10). Both targets and their orders stay valid.',TFW12),
 a12('shared','2026-11-17','News sites report it live — Blizzard notes not updated yet','Auction deposit is 1 copper again','Wowhead (Nov 18) and wowforever.be (updated Nov 18) report the 1 copper minimum went live with the Nov 17 weekly reset (EU Nov 18). The deposit follows the vendor price: 5% for 2 hours, 20% for 8 hours, 60% for 24 hours. Blizzard promised to re-list it in the hotfix notes; as of Nov 19, 8:45 AM PST the Nov 17 notes don’t mention it. One player report (unconfirmed) says items still can’t be listed below 1 silver.',AHWH),
 a12('shared','2026-11-17','Blizzard confirmed','Legacy: Reagent Economy fixed','Blizzard, Nov 17: “Reagent Economy should no longer randomly stop working.” It needs 10 points in Resourcefulness first.',HF17),
 a12('shared','2026-11-17','Blizzard confirmed','Questing fixes on the route','Wetlands: more Fen Creepers for “Blisters on the Land”. Thousand Needles: mobs no longer spawn or path inside rocks. “Agamaggan’s Blood” is no longer a dungeon quest and can be done in the elite area outside Razorfen Downs. Necromancers’ Summon Undead Ravager can now be interrupted. Fewer ability casts from Bristleback Skullcrushers and Decrepit Pylon Protectors. Nov 16: “Blood Red Bandanas” drop more often, and the repeatable “Water Pouch Bounty” no longer gives experience.',HF17),
 a12('shared','2026-11-17','Blizzard confirmed','Camping: Sleeping Bag and Fishing Rack','Nov 17: the Cozy Sleeping Bag shows a Resting aura when you are in range, can be placed in more spots, and no longer works while mounted. Nov 16: the Fishing Rack gives lures to everyone, and its Bloated Fish drop more often.',HF17),
 a12('shared','2026-11-17','Blizzard confirmed — group content','Upper Blackrock Spire back to full difficulty','Blizzard fixed UBRS enemy health and damage being far too low; it “again requires a full complement of diligent players”. Nov 16: in The Drowned City, Captain Dreadrise can be stunned and his Abyssal Bubble can no longer block, dodge or parry. Not part of a solo route.',HF17),
 a12('shared','2026-11-18','Community reports — player forum','Legacy respec: Talented blocks the reset if your talent points are spent','Player threads (Nov 16 EU, Nov 18 US) quote the game: “Unlearning your Talented legacy perk would put you at a talent point deficit. You must unlearn your class talents first.” One player says resetting both specs and the Legacy perks cost over 35 gold. Blizzard hasn’t commented; the reset itself is done at your class trainer (Wowhead).',TALDEF),
 a12('shared','2026-11-19','Research coverage','Nov 14 (9:35 AM) – Nov 19 sweep','Checked: Blizzard’s rolling hotfix post (now titled Nov 17; blocks for Nov 13, 16 and 17, none for Nov 14–15 or 18–19), Blizzard news, both Talents Forever exports (byte-identical) and changes pages, Talents Forever’s Legacy page, Wowhead’s Legacy guide (updated Nov 15) and Forever news, US and EU forums, and auction-change coverage. No new event dates: raids still open Dec 9 and the Launch Celebration still ends “early December”.',HF17),
]
DATA['NEWS']=N12+DATA['NEWS']
for x in DATA['DEADLINES']:
 if x['id']=='ah-deposit-2026-11-17':
  x['ended']='Live since the Nov 17 weekly reset (US; EU Nov 18), as reported by Wowhead and wowforever.be on Nov 18. Blizzard hasn’t re-listed it in the hotfix notes as of Nov 19.'
 if x['id']=='pouch-use-early-dec':x['text']+=' As of Nov 19 there is still no exact end date.'
G12=[
 a12('shared','2026-11-18','News sites report it live — plan, not measured','Deposit is 1 copper: list cheap stacks again','Cheap stacks (low-level cloth, herbs, leather) no longer cost a full silver to list. The deposit is now 5% (2 h), 20% (8 h) or 60% (24 h) of the vendor price, and you only lose it if the item doesn’t sell. A short listing risks the least. If the game still refuses a price under 1 silver (one player report), sell those to a vendor.',AHWH),
 a12('shared','2026-11-17','Blizzard confirmed','Bronze Mace is Bind on Equip now','Blizzard, Nov 17: “Bronze Mace is now Bind on Equip (was unbound).” A blacksmith can still sell it on the Auction House. Whether it sells well depends on your realm.',HF17),
]
for x in DATA['GOLD']:
 if x['title']=='Hold cheap stacks until the deposit drops':x['title']+=' (superseded Nov 17: deposit is 1 copper now)'
DATA['GOLD']=G12+DATA['GOLD']
R12=[
 a12('shared','2026-11-18','Resolved — news sites; Blizzard notes not updated yet','Auction House deposit status','Wowhead and wowforever.be report the 1 copper minimum live since the Nov 17 reset (US). Blizzard hasn’t re-added it to the notes yet. A sub-1-silver listing price is still unconfirmed.',AHWH),
 a12('warrior','2026-11-16','Resolved — Blizzard Nov 16','Reckless Swings and next-swing abilities','The Nov 11 community report was right: Blizzard fixed Reckless Swings (and Unbridled Wrath) not being activated by Cleave or Heroic Strike.',HF17),
 a12('shared','2026-11-18','Mostly resolved — community reports + Talents Forever','Does Talented help a character already past 10?','Yes, by player reports: a Nov 10 forum answer says a level-35 character with Talented 5/5 gets its level-40 talent at 35. The Nov 16–18 “talent point deficit” error when unlearning it shows the points are granted to existing characters. Talents Forever’s guides count a level-30 character’s points as 26 with Talented. A beta-era guide (Oct 8) said it only helps new characters; live reports contradict that. Blizzard hasn’t said either way.',TALQ),
 a12('shared','2026-11-19','Still unconfirmed','Legacy reset cost','Done at the class trainer (Wowhead). Wowhead doesn’t know whether the cost scales. One player paid over 35 gold for both specs plus Legacy.',LEGWH),
]
drop12={('shared','Auction House deposit status'),('warrior','Reckless Swings and next-swing abilities')}
DATA['RESOLVED']=R12+[r for r in DATA['RESOLVED'] if (r['scope'],r['title']) not in drop12]
# Prot B stat list: Blizzard's Nov 17 developer note on Paladin tanks and Spell Power
for ph in DATA['STATS']['pal']['builds']['protB']['phases']:
 o=ph['order']
 if ph['lo']==10:
  sp=[r for r in o if r[0]=='Spell power'][0];st=[r for r in o if r[0]=='Strength'][0]
  sp[1]='Consecration and Seal damage. Blizzard, Nov 17: “We are leaning more into Paladin tanks favoring Spell Power as their primary stat for dealing damage.” Forever coefficients are still unpublished.';sp[2]='Blizzard'
  o.remove(sp);o.insert(o.index(st),sp)
 else:
  for r in o:
   if r[0]=='Spell power ≈ Strength':r[0]='Spell power, then Strength';r[1]='Blizzard, Nov 17: Paladin tanks are meant to favor Spell Power for damage (the tank dungeon set switched Strength to Spell Power). Holy Shield (30) and Consecration add Holy damage on every pack; Divine Strength (+10%) arrives at 46.';r[2]='Blizzard'
DATA['STATS']['pal']['builds']['protB']['diff']+=' Updated Nov 19 for Blizzard’s Nov 17 note that Paladin tanks favor Spell Power.'
DATA['OFFICIAL_NOTES']['Reckless Swings']=DATA['OFFICIAL_NOTES'].get('Reckless Swings','')+' Blizzard Nov 16: now activated by Cleave and Heroic Strike.'
DATA['OFFICIAL_NOTES']['Unbridled Wrath']='Blizzard Nov 16: now activated by Cleave and Heroic Strike.'
DATA['OFFICIAL_NOTES']['Flurry']='Blizzard Nov 16: Cleave and Heroic Strike no longer consume Flurry stacks.'
DATA['WHY']['text'].append('Evidence update (19 Nov): no Paladin talent or spell change since Nov 13; Talents Forever data unchanged. Blizzard’s Nov 17 note moves Paladin tanks toward Spell Power (Prot B’s stat list updated). Ranking unchanged, no respec.')
DATA['WWHY'].append('Evidence update (19 Nov): Blizzard’s Nov 16 fixes let Cleave and Heroic Strike trigger Unbridled Wrath and Reckless Swings and stop them eating Flurry stacks, which helps 2H Fury. No timed data. Ranking unchanged.')
# ---- Legacy perks (Paladin page only) ----
_L=json.load(open(ROOT+'/build/exports/paladin.json'))['legacy']
for t in _L['trees']:
 for p in t['perks']:
  if not p.get('placeholder'):IM.setdefault('__legacy_'+p['icon'],p['icon'])
 IM.setdefault('__legacy_'+t['icon'],t['icon'])
for n in set(v for k,v in IM.items() if k.startswith('__legacy_')):
 DATA['IMG'][n]="data:image/jpeg;base64,"+base64.b64encode(open(ROOT+f"/assets/icons/{n}.jpg","rb").read()).decode()
REC=['Adventure:Well Rested']*5+['Adventure:Talented']*5+['Adventure:Field Guide']*3+['Adventure:Frequent Flier']+['Adventure:Thrill of Adventure']*2
DATA['LEGACY']=dict(scope='paladin',cap=16,source=_L['source'],
 trees=[dict(name=t['name'],icon=t['icon'],perks=[dict(n=p['name'],max=p['max'],row=p['row'],col=p['col'],gate=p.get('gate',0),req=p.get('req'),icon=p['icon'],ranks=p['ranks']) for p in t['perks'] if not p.get('placeholder')]) for t in _L['trees']],
 rec=REC,
 what=[['What it is','Account-wide perks in three trees (Adventure, Resourcefulness, Professions). Points come from 65 challenges, one point each, shared by all your non-Hardcore characters. Each character spends them separately, up to 16 at launch.','Blizzard',LEGBZ],
  ['Your points','Level 25 on a Paladin is 1 point (Novice Paladin); 45 and 60 add one each. Any other class you take to 25, 45 and 60 adds points to the same account, and so do 150, 225 and 300 in a crafting profession (not Herbalism, Mining or Skinning). Enter your account total below; the panel shows it in game (Y).','Blizzard',LEGBZ],
  ['Rules','Some perks need 5 or 10 points in their own tree first; the 10-point ones (and Talented) also need a named perk at full rank. Ranks and values below are the client’s (Talents Forever export, build 1.60.1.70425).','Export',LEGTF],
  ['Changing them','Reset at your class trainer for gold (Wowhead). If Talented gave you talent points you have spent, the game blocks the reset until you unlearn your class talents (player reports, Nov 16 and 18).','Guides',TALDEF]],
 picks=[
  dict(pts='1–5',perk='Well Rested 1→5',why='You level slowly and swap characters, so your Paladin often sits at the rested-XP cap. +4% per rank to the cap and to how fast it fills means more double-XP kills per session. It is also the required step before Talented.',tag='Inference',url=LEGWH),
  dict(pts='6–10',perk='Talented 1→5',why='Each rank moves your talent points one level earlier, and live reports say it counts on a character already past 10: at 25 with 5/5 you would have 21 points, not 16 (Ret A through level 30: Two-Handed Weapon Specialization 3/3, Conviction 3/3 and Vengeance 1/3 now). Your 51-point total doesn’t change. The biggest combat gain in the Legacy trees for a leveling Ret.',tag='Guides',url=TALQ),
  dict(pts='11–14',perk='Field Guide 1→3, then Frequent Flier',why='Frequent Flier halves flight costs and makes flights 20% faster. It needs 10 Adventure points and Field Guide at 3/3, which you’ll have by then. Field Guide also cuts camp-feature cooldowns by up to 25%.',tag='Export',url=LEGTF),
  dict(pts='15–16',perk='Thrill of Adventure 1→2',why='2% of your maximum health and mana back over 10 sec after each non-trivial kill, outdoors only. Benediction already keeps your mana costs low, so this is small and comes last. Wowhead rates it the best pick if you have fewer than 5 points; take it first instead if you don’t expect more points soon.',tag='Guides',url=LEGWH)],
 skip='Not in the plan: Reagent Economy (needs 10 Resourcefulness points; Blizzard fixed it on Nov 17), High Alert and Field Medicine (narrow), For Great Honor and Diplomat (for later goals), and Professions perks, unless you are leveling a profession (then Working Overtime, +4% skill-up chance per rank, is the pick).',
 srcs=[['Get to Know the Legacy System','Blizzard',LEGBZ],['Legacy perks, points and challenges (export, build 70425)','Talents Forever',LEGTF],['Legacy System Overview (updated Nov 15)','Wowhead',LEGWH],['Talented tooltip','Wowhead',TALWH],['Talented on a level-35 character (Nov 10)','Player forum',TALQ],['Talented blocks unlearning (Nov 18)','Player forum',TALDEF],['Talented reset at 60 (Nov 16)','Player forum',TALDEF2],['Legacy tree rules (checked Oct 31)','Speeding Fines',LEGSF],['Best leveling perks (beta-era, Oct 8)','WoW Forever Tier List',TIERL]])
DATA['LV25']=dict(scope='paladin',checked=DATA['CHECKED'],
 intro='At 25 you have 16 talent points (one per level from 10). On your Ret A build they sit like this. The Legacy system also opens today.',
 next=[['26–28','Two-Handed Weapon Specialization 3/3','+6% Holy and Physical damage with your two-hander.'],['29','Conviction 3/3','+6% crit total; completes 20 points in rows 1–4.'],['30','Vengeance 1/3 (2/3 at 31, 3/3 at 32)','Up to +15% damage after a crit, for 30 sec.']])
import re as _re
for x in N12+G12+R12:
 if x['scope']=='shared':assert not _re.search(r'Paladin|Warrior|Human|Dwarf',x['title']+x['text']),x['title']
DATA['LOG'] += [[x['title']+' — '+x['text'],x['status'],x['url'],x['scope']] for x in N12+G12+R12]
DATA['LOG'].append(['v12 — level 25 guide and Legacy perk planner added on the Paladin page; Talented ranks now raise your talent budget in the planner; Nov 14–19 news added.','Added',LEGTF,'paladin'])
for c in ['paladin','warrior']:
 DATA['AUDIT'][c].update(prev_retrieved=DATA['AUDIT'][c]['retrieved'],retrieved='2026-11-19',unchanged_since='2026-11-11')
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v12 data ready',len(N12),len(G12),len(R12),len(DATA['LEGACY']['trees']))

# ======================= v12b: Cooking past 150 and leveling food (shared; both characters are Alliance) =======================
WCAMP='https://wowcamp.fun/en/guides/cooking/';RBF='https://rankedboost.com/world-of-warcraft/forever/buffs/food/';MDPS='https://maxdps.com/forever/buff-food'
DATA['STAT_TAGS']['Community']='Community guide'
DATA['COOK']=dict(scope='shared',checked='2026-11-19',
 train=[['1–150','Cooking trainer in any city.','Community',WCAMP],
  ['150 → 225','Expert Cookbook from Shandrina, northeast of the Talondeep Path in Ashenvale (Alliance). Costs 1 gold and needs Cooking 125. Reading it raises your cap to 225. It is tradeable, so it can also show up on the Auction House.','Community',WCAMP],
  ['136 → ~186','Goblin Deviled Clams (sold by the trainer from skill 125) is the cheap way through this stretch. The clams drop from Wetlands murlocs.','Community',WCAMP],
  ['225 → 300','Quest “Clamlette Surprise”, turned in to Dirge Quikcleave in Gadgetzan (Tanaris). Needs level 35, Cooking 225, 12 Giant Eggs, 10 Zesty Clam Meat and 20 Alterac Swiss. Finishing it raises your cap to 300. You can gather the items before picking up the quest.','Community',WCAMP]],
 rules=[['Almost any Well Fed food also gives +5% experience from kills for 15 minutes, as long as you sit and eat for at least 10 seconds.','Community',RBF],
  ['Only one Well Fed buff at a time, and it is lost on death, so eat again after dying. The Gourmand Legacy perk makes food buffs last longer.','Community',MDPS],
  ['Eat Strength food while leveling: you level faster by killing faster. Stamina food (Heavy Kodo Stew, Giant Scrambled Eggs) is only for stretches where you keep dying.','Community',RBF]],
 food=[['25','Plain Ol’ Paletusk','+10 Strength. Recipe from Martha Wellsworth in Riverglades.',RBF],['25','Mithril Head Trout','+20 attack power, about the same as +10 Strength for a melee fighter. Eat whichever you have.',MDPS],['35','Savory Stag Sliders','+15 Strength.',RBF],['45','Smoked Desert Dumplings or Steaming Stag Steak','+20 Strength.',MDPS],['Any','Heavy Kodo Stew, Giant Scrambled Eggs','Stamina food. Only when you keep dying.',RBF]],
 srcs=[['Cooking guide','WoW Camp (community guide)',WCAMP],['Buff food','RankedBoost (community guide)',RBF],['Buff food','MaxDPS (community guide)',MDPS]])
_c=json.dumps(DATA['COOK'],ensure_ascii=False)
assert not re.search(r'Paladin|Warrior|Human|Dwarf',_c)
DATA['LOG'].append(['v12 — shared Cooking section: Expert Cookbook (Shandrina, Ashenvale, 1g, Cooking 125 → 225), Clamlette Surprise for 300, Goblin Deviled Clams for 136–186; leveling food guide (Strength food, +5% kill XP Well Fed) in Stats & gear. Community guides, not Blizzard.','Added',WCAMP,'shared'])
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v12b cooking ready')

# ---- v13: UI reorganisation only. No facts added or removed. ----
# Items replaced by a later entry go to the News "Archive" view (still shown, never deleted).
ARCH13=['Hold cheap stacks until the deposit drops (superseded Nov 17: deposit is 1 copper now)',
 'Auction deposits: 1 copper minimum is planned, not live (corrected)',
 'US auction medians, Nov 11 ~6:25 PM PST (superseded by Nov 14)',
 'Auction House changes pulled until Nov 17']
_t13={x['title']:x for k in ['NEWS','GOLD'] for x in DATA[k]}
for t in ARCH13:
  assert t in _t13,t
  _t13[t]['arch']=True
DATA['ARCH_WHY']='Replaced by a newer entry; kept for the record.'
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v13 data ready: archived',len(ARCH13))

# ---- v14: Druid and Nov 19–24 news live in data14.py ----
import runpy as _rp;_rp.run_path(ROOT+'/build/data14.py')

# ---- v15: Nov 24–28 news live in data15.py ----
import runpy as _rp15;_rp15.run_path(ROOT+'/build/data15.py')

# ---- v16: Nov 28-Dec 3 news and Add-ons live in data16.py ----
import runpy as _rp16;_rp16.run_path(ROOT+'/build/data16.py')

# ---- v17: Gnome Mage and Dec 3-4 news live in data17.py ----
import runpy as _rp17;_rp17.run_path(ROOT+'/build/data17.py')

# ---- v18: Dec 4-5 news (class tuning, build 71309, Dec 5 prices) live in data18.py ----
import runpy as _rp18;_rp18.run_path(ROOT+'/build/data18.py')

# ---- v18.1: every unconfirmed item confirmed or dropped (reads build/data18.json, a frozen copy of the v18 data) ----
import runpy as _rp181;_rp181.run_path(ROOT+'/build/data181.py')

# ---- v18.2: post-launch leveling-spec sources live in data182.py ----
import runpy as _rp182;_rp182.run_path(ROOT+"/build/data182.py")
