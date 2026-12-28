# Research notes: v19.2 weekly refresh (Sat Dec 19, 2026, PST)

Checked Dec 19, about 9:15–10:00 AM PST. The Saturday routine left no research files, so every source was fetched again on Dec 19 and saved in `/workspace/wfc-research-dec19/`. Data layer: `build/data192.py` reads the frozen `build/data1910.json` (v19.1) and writes `build/data.json`. Save schema stays 19.

## Sources
- Blizzard hotfix notes, Dec 14, 15, 16, 17 and 18 blocks: https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-18-2026/2403040
- Blizzard, “A Letter From the WoW Forever Team” (Dec 18, 5:26 PM PST): https://us.forums.blizzard.com/en/wow/t/a-letter-from-the-wow-forever-team/2455660
- ForeverDB world events (client calendar, realm time): https://foreverdb.net/events
- ForeverDB auction house, US Normal Alliance, read Dec 19, 8:32 AM PST: market and farming tabs.
- Talents Forever builds pages, counted Dec 19: https://talentsforever.com/{paladin,warrior,druid,mage}/builds
- Talents Forever exports generated Dec 12 (newest on Dec 19), kept in `build/exports192/`.
- ForeverAuras GitHub releases: https://github.com/neroxrw/foreverauras/releases

## Fact-check log
| Claim (routine) | Result | Evidence |
|---|---|---|
| Stranglethorn Fishing Extravaganza Sun Dec 20, 2–4 PM | Confirmed | ForeverDB events, realm time. |
| Arathi Basin Call to Arms until Tue Dec 22, 8 AM | Confirmed | ForeverDB events. |
| Warsong Gulch Dec 22–29 | Confirmed | Tue Dec 22, 8:00 AM to Tue Dec 29, 8:00 AM, realm time. |
| Darkspear Islands Dec 29–Jan 5 | Confirmed | Tue Dec 29, 8:00 AM to Tue Jan 5, 8:00 AM, realm time. |
| Feast of Winter Veil until Sat Jan 2, 6 AM | Confirmed | ForeverDB events. |
| Next Darkmoon Faire Jan 4–11 | Confirmed | Mon Jan 4, 4:00 AM to Mon Jan 11, 4:00 AM, realm time. |
| Dec 17: Winter hats cosmetic, any class | Confirmed | Dec 17 holidays block. |
| Paladin: Dec 15 Holy tuning live | Confirmed | Dec 15 hotfix block lists all five Holy changes. |
| Paladin: Dec 18 free Apprentice Riding from Lord Grayson Shadowbreaker | Confirmed | Dec 18 mounts block (Alliance Paladins). |
| Paladin: Ret A 12/8/31 #1; Prot 42 / Ret 35 / Holy 23 | Confirmed | TF Paladin builds, counted Dec 19, 42,125 plans. |
| Warrior: Dec 15 tuning live | Confirmed | Dec 15 hotfix block. Spearing Strike also got a 15 sec cooldown (was 20). |
| Warrior: Enrage fix Dec 16, Iron Will fix Dec 18 | Confirmed | Dec 16 and Dec 18 class blocks. |
| Warrior: Arms stays the 2H leveling path | Kept | No new guide evidence; note unchanged. |
| Warrior: Fury 40 / Prot 37 / Arms 23; #1 Prot 7/5/39 | Confirmed | TF Warrior builds, counted Dec 19, 31,044 plans. #3 single build is now Arms 32/18/1. |
| Druid: no class tuning | Confirmed | No Druid class line in Dec 14–18 hotfixes. |
| Druid: Dec 17 Leader of the Pack and Moonkin Aura **now stack** with Camp Chair | **Wrong; corrected** | Blizzard: “Fixed an issue where Leader of the Pack and Moonkin Aura were stacking with the Camp Chair camping buff.” They no longer stack. |
| Druid: Feral Cat 9/32/10 default; Feral 47 / Balance 28 / Resto 25 | Confirmed | TF Druid builds, counted Dec 19; 9/32/10 still #3. |
| Mage: Dec 14 Winter’s Chill scales with Frostbolt cast time | Confirmed | Dec 14 hotfix block. |
| Mage: Dec 17 Arcane Wrath benefits from Eureka! and Arcane Subtlety; Counterspell from Arcane Subtlety | Confirmed | Dec 17 Mage block. Shown only on the Gnome Mage. The news text names it as “the Arcane talent in row 5 of the Arcane tree”, because the cross-character check flags the Druid spell “Wrath” inside “Arcane Wrath” on the Mage page. |
| Mage: Frost 5/0/46 default; Frost 48 / Arcane 27 / Fire 25 | Confirmed | TF Mage builds, counted Dec 19. |
| Gold: Dec 17 herbs per node +100%, 1–3% bonus Black Lotus, mana potions twice as often, recipes no longer BoP | Confirmed | Dec 17 professions block. The recipes are Cooking recipes and one Enchanting formula. |
| Gold: herbs 51, potions/elixirs 69, Black Lotus 10g 91s (−35%), ore 97, Arcanite Bar 24g 14s | Confirmed | ForeverDB market and farming, Dec 19. |
| Dec 18: camping buffs pause under a similar class buff | Confirmed | Dec 18 camping block. Blizzard’s example names a Paladin Blessing; the shared text leaves the example out so no class name shows on other characters. |
| ForeverAuras 1.4.73 | Confirmed | Latest release, Dec 18, 5:41 PM PST. No class-specific fixes. |
| Holiday letter Dec 18 | Confirmed | Letter text. |
| Raid loot rework live Dec 14 | Confirmed | Dec 14 items block. |

## Other decisions
- Oath of Light: the Dec 12 export’s spellbook entry (380/221/380) still conflicts with its talent entry (600/350/600) and Blizzard’s Dec 15 values (600 Holy Shock, 350 Flash of Light). The talent entry is used.
- Mortal Strike and Iron Will tooltips are unchanged in the Dec 12 export, so their notes carry the live values. Iron Will stays a 5-rank talent slot in the data; the note says it is now 3 points.
- Removed expired banners: Dec 13 fishing, Dec 14 Darkmoon Faire, Dec 14 raid loot, and the two Dec 15 “coming” tuning banners.
- Tooltip notes that said “Coming Tue Dec 15” now say the changes are live.
