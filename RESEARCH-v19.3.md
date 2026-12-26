# Research notes: v19.3 weekly refresh (Sat Dec 26, 2026, PST)

Checked Dec 26, from about 9:09 AM PST. Research files are in `/workspace/wfc-research-dec26/` (see its `NOTES.md`). Data layer: `build/data193.py` reads the frozen `build/data1920.json` (v19.2) and writes `build/data.json`. `build/data192.py` now chains to `data193.py`, so `python3 build/data.py` still rebuilds the latest data where the `assets/` icons are present. Save schema stays 19.

## Sources
- Blizzard blue post, “Mage Tuning Incoming - December 22” (Dec 21, 10:54 AM PST): https://us.forums.blizzard.com/en/wow/t/mage-tuning-incoming-december-22/2457893
- Blizzard Forever hotfixes thread: no new dated block after Dec 18 (last staff post Dec 18, 5:17 PM PST): https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-18-2026/2403040
- ForeverDB live build 1.60.1.71619 datamine (Dec 24): https://foreverdb.net/news/wow-forever-live-build-71619-datamine and https://foreverdb.net/changelog/1.60.1.71619
- ForeverDB world events (client build 1.60.1.71619, extracted Dec 24, realm time): https://foreverdb.net/events
- ForeverDB auction house, US Normal Alliance, read Dec 26, 8:15 AM PST: market and farming tabs.
- Talents Forever builds pages and /popular, counted Dec 26: https://talentsforever.com/{paladin,warrior,druid,mage}/builds
- Talents Forever exports generated Dec 21, kept in `build/exports193/`. Changes pages checked against build 1.60.1.71542, 21 Dec 2026.
- Wowhead Forever news: Shaper’s Terrace (Dec 21) https://www.wowhead.com/news=384321/another-mage-gold-farm-removed-shapers-terrace-hotfixed-in-wow-forever ; Dragonbreath Chili and oils (Dec 22) https://www.wowhead.com/news=384329/nerfs-to-dragonbreath-chili-and-oil-consumables-in-wow-forever ; Arcanum of Rapidity (Dec 22) https://www.wowhead.com/news=384328/arcanum-of-rapidity-enchant-buffed-for-casters-in-wow-forever-hotfix ; weekly gold quest (Dec 22) https://www.wowhead.com/news=384325/complete-stratholme-and-scholomance-for-this-weeks-gold-quest-in-wow-forever
- ForeverAuras GitHub releases: https://github.com/neroxrw/foreverauras/releases
- Leveling guides re-checked: Wowhead (none dated after Dec 19 for these classes), Mobalytics (all updated Dec 17; Warrior still “Arms … two-hander … dual-wield … Fury”), Icy Veins changelog (Dec 25; only new leveling entry is Dec 20 Protection Warrior tank leveling).

## Fact-check log
| Claim | Result | Evidence |
|---|---|---|
| Stranglethorn Fishing Extravaganza Sun Dec 20 expired; next Sun Dec 27, 2–4 PM | Confirmed | ForeverDB events, realm time. |
| Arathi Basin Call to Arms ended Tue Dec 22, 8 AM; next Tue Jan 5, 8 AM – Tue Jan 12, 8 AM | Confirmed | ForeverDB events. |
| Warsong Gulch Call to Arms until Tue Dec 29, 8 AM | Confirmed | ForeverDB events, running now. |
| Darkspear Islands Tue Dec 29, 8 AM – Tue Jan 5, 8 AM | Confirmed | ForeverDB events. |
| Feast of Winter Veil until Sat Jan 2, 6 AM | Confirmed | ForeverDB events. |
| Darkmoon Faire Mon Jan 4, 4 AM – Mon Jan 11, 4 AM | Confirmed | ForeverDB events. |
| Mage: Dec 22 Fire and Arcane base damage buffs (Pyroblast +11%, Fire Blast +9%, Fireball +13%, Scorch +12%, Arcane Missiles +13%, Arcane Blast +14%, row-5 Arcane talent +19%); Frost unchanged | Confirmed | Blizzard Dec 21 post. Shown only on the Gnome Mage. The news text names the talent as “the Arcane talent in row 5 of the Arcane tree”, because the cross-character check flags the Druid spell “Wrath” inside “Arcane Wrath” on the Mage page. |
| Mage: Blizzard expects more class changes in January | Confirmed | Same post. Shared item avoids the class name. |
| Mage: Dec 21–22 Shaper’s Terrace Lashers now cast Poison Bolt | Confirmed (Wowhead report) | Wowhead Dec 21. Not in a Blizzard hotfix post. |
| Mage: 41,342 plans; Frost 48 / Arcane 27 / Fire 25; #1 Arcane 34/8/9 | Confirmed | TF Mage builds, counted Dec 26. Frost 5/0/46 stays default; Arcane 38/10/3 alt. |
| Warrior: Dec 21 Bastion ranks 1–5 “all damage” → “all Physical damage” with a shield | Confirmed | TF Dec 21 export (hotfix 2026-12-21) and ForeverDB build 71619. |
| Warrior: Dec 24 Reckless Swings global cooldown 1.5 sec (was 1) | Confirmed | ForeverDB build 71619 datamine. |
| Warrior: 30,445 plans; Fury 40 / Prot 36 / Arms 24; #1 Prot 7/5/39, #2 Arms 32/18/1, #3 Fury 17/33/0 | Confirmed | TF Warrior builds, counted Dec 26. |
| Warrior: Arms stays the 2H leveling path; guides treat Fury as dual-wield | Kept | Mobalytics Dec 17 wording unchanged; no new guide support for two-handed Fury. |
| Paladin: Dragonbreath Chili, Shadow Oil, Frost Oil no longer scale with spell power | Confirmed (Wowhead report) | Wowhead Dec 22, names Retribution and Protection Paladins. |
| Paladin: Reliquary of Tyr Epic → Rare | Confirmed | ForeverDB build 71619. |
| Paladin: mount rule naming “The Tome of Nobility” | Omitted | Files do not say which mount the rule belongs to. |
| Paladin: 43,761 plans; Prot 42 / Ret 34 / Holy 24; #1 Ret 12/8/31 | Confirmed | TF Paladin builds, counted Dec 26. Ret A stays default; Prot B alt; Deflection not brought back. |
| Druid: no new Druid class tuning or Skyborne racial changes Dec 19–26 | Confirmed | No Druid line in sources; Dec 21 Druid export differs only by generated date; Skyborne racials unchanged. |
| Druid: 22,589 plans; Feral 48 / Balance 27 / Resto 25; #3 Feral Cat 9/32/10, #5 Balance 38/0/13 | Confirmed | TF Druid builds, counted Dec 26. |
| Shared: biscuits, rations and drinks restore 25% more mana | Confirmed | ForeverDB build 71619 (Dec 24). |
| Shared: Arcanum of Rapidity now also grants 1% spell haste | Confirmed (Wowhead report) | Wowhead Dec 22. |
| Shared: ForeverAuras 1.4.78 (Dec 23) | Confirmed | Published Dec 23, 6:23 PM PST; options window first-click fix and display freeze fix; includes 1.4.77. |
| Gold: herbs 89 (was 51), potions/elixirs 92 (was 69), ore 99 (was 97), Black Lotus 7g 37s 99c (−26%, 744 listed), Arcanite Bar 24g 89s 99c | Confirmed | ForeverDB US Normal Alliance, Dec 26, 8:15 AM PST. App rounds to 7g 38s and 24g 90s, as earlier versions rounded. |
| Gold: weekly gold quest In Demand - Plague Records | Confirmed | Wowhead Dec 22. |
| Rogue Dire Maul Tribute Sap change | Omitted | Rogue-only. |
| /leveling pages | Unchanged | All four still “Counted on 5 Nov 2026 … not recounted since.” |

## Other decisions
- Oath of Light: the Dec 21 export’s spellbook entry now reads 600/350/600, matching the talent entry and Blizzard’s Dec 15 values. The special case is no longer needed; the script asserts the spellbook entry, the talent entry and the stored tooltip are identical. Polymorph variants (Pig/Turtle share the spell name) stay skipped because the difference is wording only.
- The Dec 21 exports also carry Dec 11–15 changes that were already described in notes but not yet in tooltips: Warrior Mortal Strike, Spearing Strike, Enrage and Iron Will; Mage Winter’s Chill, Ice Barrier, Mana Shield, Fire Ward and Frost Ward; Paladin Infusion of Light wording and Light’s Vigil rank 1 cost (584 → 585 Mana). These tooltips are now updated. Iron Will’s max ranks changed from 5 to 3 to match the export, so the talent slot now matches the live 3-point talent.
- The Dec 21 Mage export does not include the Dec 22 damage buffs; those are carried in the Mage news item.
- Removed expired banners: Stranglethorn Fishing Extravaganza Sun Dec 20 and Arathi Basin Call to Arms Dec 15–22. Added Sun Dec 27 fishing and the next Arathi Basin week (Jan 5–12).
- Gold prices follow v19.2 scopes: herbs on the Dwarf Warrior (Herbalism/Alchemy), ore and Arcanite Bar on the Human Paladin (Mining/Blacksmithing); the weekly gold quest is shared.
- Fact-check log rows are shown in the app and filtered by scope, so shared rows avoid other classes’ names, and the Paladin export row no longer mentions Polymorph.
- No provenance or disclaimer banners were added. Armory profile cards unchanged; no live lookups. `.github/workflows/pages.yml` untouched.
- New items use data version 23, labeled “New since Dec 26”.
