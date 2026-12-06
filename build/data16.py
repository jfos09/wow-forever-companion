# ======================= v16: Nov 28 – Dec 3 news =======================
# Run after data15.py. Main items: Blizzard's Dec 1 hotfixes (Stamina 15 health per point, +25% food/bandage/potion healing,
# outdoor enemies +20% damage), Blizzard's Dec 3 raid article (Dec 9, 3:00 PM PST), dated prices (ForeverDB, Dec 3 2:04 PM PST),
# and a short Add-ons section (ForeverAuras). Unchecked items stay unconfirmed.
import json,os,re
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA=json.load(open(ROOT+'/build/data.json'))
HF='https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-1-2026'
RAIDGO='https://news.blizzard.com/en-us/article/24320506/world-of-warcraft-forever-raids-go-live-december-9'
POUCH='https://news.blizzard.com/en-us/article/24317678/set-your-campfire-ablaze-with-the-pouch-of-violet-dust'
POUCHBUG='https://us.forums.blizzard.com/en/wow/t/pouch-of-violet-dust-effect-wearing-off-right-away/2408859'
POD9='https://us.forums.blizzard.com/en/wow/t/the-wow-forever-podcast-episode-9-get-ready-for-raiding-ft-joardee/2437758'
WHONY='https://www.wowhead.com/forever/news/blizzard-clarifies-onyixia-encounter-in-latest-wow-forever-podcast-384076'
WHREP='https://www.wowhead.com/forever/news/blizzard-confirms-reputation-locked-bosses-in-new-wow-forever-raid-384066'
WHLEG='https://www.wowhead.com/forever/news/wow-forevers-first-legendary-weapon-confirmed-to-be-healer-staff-384072'
WHDM='https://www.wowhead.com/forever/news/dire-maul-tribute-buffs-no-longer-persist-through-death-384088'
WHALC='https://www.wowhead.com/forever/news/break-into-alcaz-prison-new-dungeon-in-wow-forever-384055'
WHREAG='https://www.wowhead.com/forever/news/bugged-reagent-economy-legacy-talent-stops-working-after-death-in-wow-forever-384014'
VFORUM='https://us.forums.blizzard.com/en/wow/t/judgement-crits-dont-trigger-vengeance/2417686'
DUALF='https://us.forums.blizzard.com/en/wow/t/balance-druids-with-dual-spec-did-not-get-talent-reset/2429849'
LAYERF='https://us.forums.blizzard.com/en/wow/t/finally-blizzard-getting-rid-of-layer-swap-and-layer-addons/2423386'
WHSUN='https://www.wowhead.com/forever/news/players-reporting-that-sunder-armor-effects-dont-work-in-wow-forever-dungeons-383969'
TFB='https://talentsforever.com/druid/builds'
TFL='https://talentsforever.com/druid/leveling'
FDB='https://foreverdb.net/auction-house/us-normal-alliance/market'
FACF='https://www.curseforge.com/wow/addons/foreverauras'
FAGH='https://github.com/neroxrw/foreverauras/releases'

# ---------- deadlines ----------
for d in DATA['DEADLINES']:
  if d['id']=='raids-2026-12-09':
    d['title']='Raids open Wed Dec 9, 3:00 PM PST (level 60)'
    d['until']='2026-12-09T23:00:00Z'
    d['url']=RAIDGO
    d['text']=('Barrow Deeps (10), Hyjal Summit (20) and Onyxia\u2019s Lair (40) open December 9 at 3:00 PM PST, globally (Blizzard, Dec 3). '
      'Weekly reset: Tuesdays 7:00 AM PST (NA). Onyxia\u2019s Lair needs the Drakefire Amulet from a long Alliance quest chain that starts in the Burning Steppes. '
      'Barrow Deeps: the last 3 of 8 bosses are behind a door that needs reputation (developers, Dec 3 podcast). Not a solo leveling deadline. Re-checked Nov 28: still Dec 9.')
  if d['id']=='pouch-use-early-dec':
    d['text']+=' Re-checked Dec 3: still only \u201cearly December\u201d, so whether the toy still works today is unknown. Players keep reporting (through Dec 3) that its purple flames fade within a minute; no Blizzard reply.'

# ---------- news Nov 28 – Dec 3 ----------
def A(scope,date,status,title,text,url,v=16):return dict(scope=scope,date=date,status=status,title=title,text=text,url=url,v=v)
N16=[
 A('shared','2026-12-01','Blizzard confirmed','Stamina gives 15 health per point (was 10)','Above 20 points of Stamina, each point now gives 15 health (was 10). Bandages, food and healing potions heal 25% more; drinks restore 25% more mana. Blizzard: a typical leveling character gains about 25% health. Outdoor enemies do 20% more damage, and enemies in level 50+ dungeons do 10% more (lower-level dungeons unchanged). Strength food stays the leveling pick.',HF),
 A('shared','2026-12-03','Blizzard confirmed','Raids open Dec 9 at 3:00 PM PST; weekly lockout','Blizzard (Dec 3): all three level-60 raids open December 9 at 3:00 PM PST globally and reset weekly (NA: Tuesdays 7:00 AM PST). Onyxia\u2019s Lair requires the Drakefire Amulet (Alliance chain from Helendis Riverhorn in the Burning Steppes; it only needs to be in your bags). Podcast (Dec 3, via Wowhead): Onyxia is \u201cnot 1:1\u201d from Vanilla (tuned up, Deep Breath cleaned up); Barrow Deeps\u2019 last 3 bosses sit behind a reputation door, \u201cprobably more than a week\u201d.',RAIDGO),
 A('shared','2026-12-03','Blizzard confirmed (re-checked)','Pouch of Violet Dust: still only \u201cearly December\u201d','Re-read Dec 3: no exact end date. Players report (through Dec 3) the purple flames wear off within about a minute; no Blizzard reply.',POUCH),
 A('shared','2026-12-03','Community report (Wowhead), unconfirmed','Tribute buffs in the North dungeon wing lost on death','Wowhead (Dec 3): with \u201cthe latest hotfixes\u201d the tribute-run buffs in the North wing (Slip\u2019kik\u2019s Savvy, Fengus\u2019 Ferocity, Mol\u2019dar\u2019s Moxie) are removed on death. Not in Blizzard\u2019s Dec 1 hotfix list, so unconfirmed.',WHDM),
 A('shared','2026-12-03','Community report (Wowhead)','Alcaz Prison: level 48\u201353 dungeon','Wowhead describes Alcaz Prison in Dustwallow Marsh, level 48\u201353, 5 bosses, 4 quests per faction. A guide, not a Blizzard post.',WHALC),
 A('shared','2026-11-27','Player forum reports, unconfirmed','Layer addons: no new word','Re-checked Dec 3: the last post in the thread is Nov 27 (LayerSwap still swaps but no longer shows the layer, and won\u2019t swap while dead). Still no Blizzard note.',LAYERF),
 A('shared','2026-12-03','Community report (Wowhead), unconfirmed','Legacy Reagent Economy stops working after death','Wowhead (about Nov 30): the Legacy perk stops working after you die; logging out and back in fixes it. Only matters if you took it.',WHREAG),
 A('druid','2026-12-01','Blizzard confirmed','Demoralizing Roar taps; Feral Charge (Cat) keeps Prowl','Demoralizing Roar now correctly taps targets to you. Feral Charge (Cat) no longer breaks Prowl when it fails with No Path Available or No Line of Sight.',HF),
 A('druid','2026-12-01','Blizzard confirmed','Plated Armorfish armor no longer multiplied in Bear Form','Item fix: The Plated Armorfish no longer has its Armor multiplied by Bear Form and Dire Bear Form.',HF),
 A('druid','2026-12-03','Talents Forever (counted Dec 3)','Feral now leads Druid builds: 43%','Since the Nov 25 hotfixes, of 10,811 Druid builds with 41+ points: Feral 43%, Balance 33%, Restoration 24% (Nov 28: Balance 41%, Feral 36%). The #1 single build is Feral/Restoration 11/24/16 (level-60 count). The most-used Balance build is still 38/0/13. Leveling counts were not refreshed.',TFB),
 A('druid','2026-12-03','Sources disagree, unconfirmed','Cat Form: trainer or quest?','Talents Forever\u2019s Druid leveling page says \u201cCat Form from the trainer at 20\u201d; leveling guides list the quest chain The Great Cat Spirit \u2192 The Great Windborne Cat Spirit. Still not settled; check at your trainer.',TFL),
 A('paladin','2026-11-16','Player forum, single report, unconfirmed','Vengeance and Judgement crits: still open (Dec 3 re-check)','Re-checked Dec 3: still 2 posts, no Blizzard reply, and nothing in the Dec 1 hotfixes.',VFORUM),
 A('warrior','2026-11-23','Community report (Wowhead), unconfirmed','Sunder Armor in dungeons: no new word','No Blizzard reply found and nothing in the Dec 1 hotfixes. Still unconfirmed.',WHSUN)]
N16.append(A('druid','2026-11-26','Player forum, single report, unconfirmed','Inactive second spec after the Druid reset: still open','Re-checked Dec 3: still one post, no Blizzard reply.',DUALF))
G16=[
 A('shared','2026-12-03','Market data (ForeverDB, Blizzard auction feed, US Normal Alliance, read Dec 3, 2:04 PM PST)','Prices Dec 3: ore and herbs','Lowest listing (Nov 28 in brackets): Copper Ore 1s 4c (79c), Copper Bar 1s 10c (1s), Tin Ore 2s (1s 98c), Tin Bar 1s 98c (1s 97c), Bronze Bar 1s 74c (1s 78c), Silver Ore 7s 55c (9s 96c), Iron Ore 3s 43c (2s 97c), Coarse Stone 1s 10c (84c). Peacebloom 75c (76c), Silverleaf 25c (14c), Earthroot 68c (63c), Mageroyal 1s (70c), Briarthorn 3s 59c (1s 69c), Bruiseweed 1s 8c (85c), Stranglekelp 1s 88c (1s 98c), Swiftthistle 7s (3s). Potions: Lesser 25c, Healing 95c (84c). Smelting copper or tin still adds little.',FDB),
 A('warrior','2026-12-03','Market data (ForeverDB, US Normal Alliance, read Dec 3, 2:04 PM PST)','Arcanite Bar 32g 95s','Arcanite Bar 32g 94s 94c (Nov 28: 31g 90s 98c), Arcane Crystal 14g 20s (12g 10s), Thorium Bar 17s 78c (24s 97c). Material amounts per transmute in Forever are still unconfirmed, so no profit figure.',FDB)]
for x in N16+G16:
  s=x['title']+x['text']
  if x['scope']=='shared':assert not re.search(r'Paladin|Warrior|Human|Dwarf|Druid|Skyborne|Zephras|Ret A|Arms|Feral|Balance',s),x['title']
  if x['scope'] in('paladin','human'):assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Warrior|Dwarf|Arms|Moonkin',s),x['title']
  if x['scope'] in('warrior','dwarf'):assert not re.search(r'Druid|Skyborne|Zephras|Feral|Balance|Paladin|Human|Ret A|Moonkin',s),x['title']
  if x['scope'] in('druid','skyborne'):assert not re.search(r'Paladin|Warrior|Human|Dwarf|Ret A|Arms',s),x['title']
for x in DATA['GOLD']:
  if x.get('v')==15 and x['title'].startswith('Prices Nov 28'):x['arch']=True
DATA['NEWS']+=N16;DATA['GOLD']+=G16

# ---------- Add-ons: ForeverAuras (Library) ----------
WHF='https://wago.io/browse/foreverauras'
DATA['ADDONS']={'checked':'Dec 3, 2026',
 'shared':[
  ['What it is','ForeverAuras is an unofficial WeakAuras fork for Forever by Neroxrw. Open it with /fa. It is not an official WeakAuras or Blizzard product.','Community',FACF],
  ['Where to get it','CurseForge (main file 1.4.31, uploaded Dec 3) or GitHub releases (latest listed 1.4.28, Dec 1, 10:11 PM PST). Prefer these over mirror sites.','Community',FACF],
  ['Install','Put the five folders (ForeverAuras, ForeverAurasOptions, ForeverAurasTemplates, ForeverAurasModelPaths, ForeverAurasArchive) directly in World of Warcraft\\_forever_\\Interface\\AddOns\\, then fully restart the game.','Community','https://github.com/neroxrw/foreverauras'],
  ['Old WeakAuras imports','Many import strings work, but Forever hides some information in combat, so auras that read the combat log may never trigger. Since 1.4.7, imported aura code can no longer delete macros, quests or mail.','Community','https://github.com/neroxrw/foreverauras/releases/tag/1.4.7'],
  ['Open bug reports (GitHub, Dec 3)','Masque skin missing in Modern Aura Groups (#205); some auras vanish on dungeon bosses (#214); GCD bar keeps the previous name (#234). The Warsong Gulch empty-icons report (#216) and the Auctioneer Spell-trigger error (#217) are closed.','Unconfirmed','https://github.com/neroxrw/foreverauras/issues']],
 'pal':[
  ['Seal-twisting trackers','Holy Power Bar - Seal Twisting (backhz) and Holy Power Seal Twisting; both track Unsealed Wrath stacks. No pack is made for Ret A (Benediction two-hander).','Community','https://wago.io/k_XmWiFib']],
 'war':[
  ['Vivianus-Warrior','Best-documented Warrior pack built to work in combat: shout reminders, Overpower/Revenge/Execute/Victory Rush procs, rage and swing timer. Known limit (GitHub #235, open): cooldown icons for Bloodrage, Last Stand and a few other abilities only appear after combat ends.','Community','https://wago.io/v3imDqHk5']],
 'dru':[
  ['Mortuus - Forever Druid','Covers Cat, Bear and Balance and lists Skyborne racials once known. Needs ForeverAuras only.','Community','https://classic.wago.io/FtSdQpNTY'],
  ['Shapeshift stutter','GitHub #201 (open, partly fixed): a CPU spike and stutter when shifting forms with a Modern Aura Group that tracks Cooldown Manager entries.','Unconfirmed','https://github.com/neroxrw/foreverauras/issues/201']]}
_a=json.dumps(DATA['ADDONS']['shared'],ensure_ascii=False)
for w in ['Paladin','Warrior','Human','Dwarf','Druid','Skyborne']:assert w not in _a,w

DATA['LOG']+=[[x['title']+' \u2014 '+x['text'],x['status'],x['url'],x['scope']] for x in N16+G16]
DATA['LOG'].append(['v16 \u2014 Add-ons section (ForeverAuras) added to the Library: general parts shared, aura picks per character. Version re-checked Dec 3: CurseForge 1.4.31, GitHub 1.4.28.','Added',FACF,'shared'])
DATA['SRC']+=[['Forever hotfixes Dec 1','Blizzard',HF,'shared'],['Raids go live Dec 9 (Dec 3)','Blizzard',RAIDGO,'shared'],['ForeverAuras','CurseForge (Neroxrw)',FACF,'shared']]
DATA['CHECKED_PREV']=DATA['CHECKED'];DATA['CHECKED']='2026-12-03, 2:45 PM PST'
DATA['DATA_V']=16;DATA['NEW_LABEL']='New since Nov 28';DATA['NEW_LABELS']['16']='New since Nov 28'
json.dump(DATA,open(ROOT+'/build/data.json','w'),ensure_ascii=False)
print('v16 data ready: news',len(N16),'gold',len(G16))
