# Research notes: v19.1 weekly refresh (Sat Dec 12, 2026, PST)

Checked Dec 12, about 9:20–9:50 AM PST. Raw sources from the Saturday routine are in `/workspace/wfc-research-dec12/`; every claim below was checked against those files or the live pages on Dec 12. Data layer: `build/data191.py` reads the frozen `build/data1901.json` (v19.0.1) and writes `build/data.json`. Save schema stays 19 (no save-shape change).

## Sources
- Blizzard hotfix notes (Dec 7, 8, 9, 10, 11 blocks; latest post Dec 11, 5:07 PM PST): https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-11-2026/2403040
- Blizzard, “WoW Forever Class Tuning Incoming – December 15” (Kaivax, Dec 11, 9:55 PM PST): https://us.forums.blizzard.com/en/wow/t/wow-forever-class-tuning-incoming-december-15/2447984
- Blizzard, “WoW Forever Raid Items Update Incoming” (Kaivax, Dec 11, 5:35 PM PST): https://us.forums.blizzard.com/en/wow/t/wow-forever-raid-items-update-incoming/2447823
- ForeverDB world events (client calendar, realm time): https://foreverdb.net/events
- Talents Forever builds pages, counted Dec 12 (live re-read Dec 12): https://talentsforever.com/{paladin,warrior,druid,mage}/builds
- Talents Forever exports generated Dec 8 (still the newest on Dec 12), kept in `build/exports191/`; Dec 4 exports in `build/exports18/`.
- ForeverDB auction house, US Normal Alliance, read Dec 12, 8:29 AM PST: farming and market tabs.
- ForeverAuras GitHub releases: https://github.com/neroxrw/foreverauras/releases

## Fact-check log
| Claim (routine) | Result | Evidence |
|---|---|---|
| Dec 15 class tuning, Tue Dec 15 | Confirmed as announced, not live | Blizzard post: “With scheduled weekly maintenance next week”; “We’ll confirm in the hotfixes update post once the changes are live.” Hotfix thread has nothing after the Dec 11 block. |
| Warrior Dec 15: Mortal Strike 150%, Spearing Strike +15 Rage, Enrage rework, Iron Will 3 ranks | Confirmed | Post 2. Spearing Strike line is duplicated in the post. |
| Paladin Dec 15: Holy only | Confirmed | Post 1: Holy Shock, Oath of Light, Infusion of Light, Illumination, Light’s Vigil. |
| Druid and Mage: no Dec 15 changes | Confirmed | Neither class is named in the post. |
| Raid loot rework Mon Dec 14, level 60 only | Confirmed | Blizzard: “We expect this work to be complete on Monday, December 14”; majority of raid drops. |
| Stranglethorn Fishing Extravaganza Sun Dec 13, 2–4 PM realm time | Confirmed | ForeverDB events. |
| Darkmoon Faire ends Dec 14 | Confirmed (until Mon Dec 14, 4:00 AM realm time) | ForeverDB events. |
| Darkmoon Faire **in Mulgore** | **Dropped** | No location on ForeverDB’s events page (saved or live). |
| Feast of Winter Veil Dec 15 – Jan 2 | Confirmed | Tue Dec 15, 6:00 AM to Sat Jan 2, 6:00 AM, realm time. |
| Arathi Basin Call to Arms Dec 15–22 | Confirmed | Tue Dec 15, 8:00 AM to Tue Dec 22, 8:00 AM, realm time. |
| Paladin: Dec 7 tuning live | Confirmed | Dec 7 hotfix block lists every Paladin line. |
| Paladin: Dec 8 class-mount riding and quest-item replacement | Confirmed | Dec 8 hotfix block. |
| Paladin: Ret A 12/8/31 stays #1; split Prot 42 / Ret 35 / Holy 23 | Confirmed | TF Paladin builds, counted Dec 12, 39,866 plans. |
| Warrior: nothing live this week | Confirmed | No Warrior line in Dec 7–11 hotfixes; TF: “8 Dec 2026 · no change to Warrior data”. |
| Warrior: Dec 15 helps Arms 31/20/0 | Confirmed in part | The Arms buffs help any Arms build; the post does not name 31/20/0. TF lists Arms / Fury 31/20/0 as #5. |
| Warrior: split flipped to Fury 39 / Prot 38 / Arms 23 | Confirmed | TF Warrior builds, counted Dec 12, 28,709 plans. |
| Druid: Bear tuning Dec 7 | Confirmed | Dec 7 hotfix block. |
| Druid: ForeverAuras 1.4.53 / 1.4.55 form display fixes | Confirmed | GitHub releases, Dec 11 PST. Latest 1.4.55. |
| Druid: Feral Cat 9/32/10 default; Feral 47 / Balance 29 / Resto 24 | Confirmed | TF Druid builds, counted Dec 12; 9/32/10 still #3. |
| Mage: Dec 11 low-rank Ice Barrier, Mana Shield, Ward buffs | Confirmed | Dec 11 hotfix block. |
| Mage: Frost 5/0/46 default; Frost 48 / Arcane 27 / Fire 25 | Confirmed | TF Mage builds, counted Dec 12. |
| Gold: Dec 11 Alchemy reagent cuts and 1-hour elixirs | Confirmed | Dec 11 hotfix block. |
| Gold: herb prices down | Confirmed (category level) | ForeverDB market: Herbs 85 (100 = usual). Black Lotus −15%, Death Lotus −66% on the week. |
| Gold: Dec 8 Craftsman’s Writs one-time, bigger rewards | Confirmed | Dec 8 hotfix block. |
| Gold: Paladin Blacksmithing, no recipe changes | Confirmed | No Blacksmithing or Mining line in Dec 7–11 hotfixes. |
| Gold: Arcanite Bar down | Confirmed | Farming tab: 24g 77s 99c, −21% on the week. |
| Gold: Dec 9 capital world buffs in all six capitals | Confirmed | Dec 9 hotfix block. |

## Other decisions
- Oath of Light: the Dec 8 export’s talent entry reads 600/175/345, but its spellbook entry reads 380/110/218. Blizzard’s Dec 15 post gives the current max-level values as 345 (Holy Shock bonus) and 175 (Flash of Light bonus), so the talent entry is used for both.
- Mage Polymorph: the app’s Polymorph text is the Turtle variant; the export’s Pig variant was not applied (unrelated wording).
- Tooltip notes that said the Dec 4 tuning was “expected Mon Dec 7” now say it is live since the Dec 7 hotfix notes. The expired Dec 7 tuning banners were removed.
- New dated “coming” banners: Warrior Dec 15 tuning (Warrior only), Paladin Dec 15 tuning (Paladin only), raid loot Dec 14 (shared). Event banners are shared. Realm-time events carry end times shown in PST by the app; the text says realm time.
- Wowhead and Mobalytics guides could not be re-read (Wowhead returned 403; Mobalytics showed a bot check), so no guide-based change was made. The Arms / two-handed Fury note is unchanged.
- Tests: smoke’s old “Dec 7 tuning banner” check could not pass once those banners expired (baseline on main: 66/67). It now checks the Dec 15 banners on a fixed Dec 12 clock. The Pouch check’s “Dec 1” test matched “Dec 13”, so it now matches “Dec 1” as a whole word.
