# Research notes: v19.4 biweekly refresh (Fri Jan 1, 2027, PST)

Checked Jan 1, 2027. Baseline: v19.3 (researched Dec 26, 2026; PR #6 merged Dec 28). Data layer: `build/data194.py` reads frozen `build/data1930.json` (v19.3) and writes `build/data.json`; `build/data193.py` chains to it. Save schema stays 19.

## Sources
- Blizzard Forever hotfixes thread, still titled December 18, 2026; last post Dec 18, 5:17 PM PST: https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-18-2026/2403040
- Blizzard news list: https://worldofwarcraft.blizzard.com/en-us/news — no new Forever hotfixes, patch notes, class-tuning or weekly posts since the last release. The latest Kaivax post found is still the Dec 21 Mage tuning post: https://us.forums.blizzard.com/en/wow/t/mage-tuning-incoming-december-22/2457893 (that post's opening text was last edited Dec 21).
- Talents Forever exports, all generated Dec 25, 2026 (repo copies: Dec 21), saved in `build/exports194/`: https://talentsforever.com/export/{paladin,warrior,druid,mage}.json
- Talents Forever changes pages, last checked against build 1.60.1.71542 on 22 Dec 2026: https://talentsforever.com/{paladin,warrior,druid,mage}/changes
- Talents Forever builds pages, counted Jan 1, 2027: https://talentsforever.com/{paladin,warrior,druid,mage}/builds
- Mobalytics Forever leveling guides, all four still updated Dec 17, 2026; recommendations unchanged: https://mobalytics.gg/wow-forever/classes/{paladin,warrior,druid,mage}-leveling-guide . Warrior remains: Arms for a two-hander, Fury for dual-wield.

## Fact-check log
| Claim | Result | Evidence |
|---|---|---|
| Paladin: judging Seal of Fury deals 71–77 (rank 4), 91–99 (rank 5), 115–123 (rank 6), 126–136 (rank 7) Holy damage | Confirmed | Paladin export spell_desc; previous values 67–73, 75–83, 97–105, 120–130. The app's spell card shows rank 1, which is unchanged, so the higher-rank values are in the Paladin What's-new item. Presented as corrected values, not a new buff. |
| Paladin: Human Paladin learns Sense Undead from The Tome of Valor, from level 20 | Confirmed | Paladin export, Sense Undead note. |
| Paladin: level 60 books teach Blessing of Wisdom rank 6, Holy Light rank 9, Blessing of Might rank 7 | Confirmed | Paladin export ns=book. Redemption rank 1 from quest was already in the app. |
| Warrior: Defensive Stance, Sunder Armor, Taunt (10), Berserker Stance, Intercept (30) from quests; level 60 books teach Heroic Strike rank 9, Battle Shout rank 7, Revenge rank 6 | Confirmed | Warrior export ns=quest/book. Berserker Stance already marked as a quest. |
| Warrior: Thunder Clap lasts 10 sec at rank 1 to 30 sec at rank 6 | Confirmed, no app change | Warrior class_abilities note; each Thunder Clap rank already had its own duration. |
| Druid: Gift of the Wild from books at 50 (rank 1) and 60 (rank 2); level 60 books also teach Starfire rank 7, Ferocious Bite rank 6, Healing Touch rank 11, Rejuvenation rank 11 | Confirmed | Druid export ns=book. Druid quests newly marked in the export were already listed as quests. |
| Mage: Dec 22 base damage increases for all ranks of Pyroblast, Fire Blast, Fireball, Scorch, Arcane Missiles, Arcane Blast and the row-5 Arcane talent | Confirmed | Mage export, server hotfix 2026-12-22; Blizzard Dec 21 post. Seven spell cards and three talent entries updated. |
| Mage: Cone of Cold rank 5 at level 58, 555 Mana, instant, 10 sec cooldown, 328–358 Frost damage | Confirmed | Mage export, game client 1.60.1.71619 (live build). |
| Racials for Human, Dwarf, Gnome and High Order Skyborne | No gameplay change | Dwarf Artisan's Precision icon only; Gnome Eureka! trailing commentary removed. Other racial changes are Horde-only. |
| Build counts Jan 1 | Confirmed | See below. No build recommendation changed. |
| Druid added Primal Fury to list of talents removed from Classic | Omitted | Comparison against Classic only; the talent itself is unchanged in Forever. |

## Builds, counted Jan 1, 2027
- Paladin: 45,343 plans; Protection 42% / Retribution 34% / Holy 24%. #1 Retribution 12/8/31; #2 Protection 0/35/16; #3 Retribution/Holy 21/0/30.
- Warrior: 31,649 plans; Fury 40% / Protection 36% / Arms 24%. #1 Protection 7/5/39; #2 Arms 32/18/1; #3 Fury 17/33/0.
- Druid: 24,455 plans; Feral Combat 49% / Balance 26% / Restoration 25% (was 48/27/25). #1 Feral/Restoration 11/24/16; #2 Restoration/Balance 21/0/30; #3 Feral Cat 9/32/10; #5 Balance 38/0/13.
- Mage: 42,461 plans; Frost 48% / Arcane 27% / Fire 25%. #1 Arcane 34/8/9; #2 Arcane 36/12/3; #3 Frost 18/0/33; #4 Arcane 32/16/3; fifth listed is Fire 17/31/3.

## Other decisions
- Remaining export differences are wording, removed source commentary, or comparisons with Classic; not applied as new gameplay.
- Polymorph variants remain skipped; Arcane talent naming on the Mage follows v19.3 to avoid cross-character leak matches.
- Removed expired Dec 27 fishing and Dec 22–29 Warsong Gulch banners.
- No provenance banners added. Armory profile cards unchanged; no live lookups. `.github/workflows/pages.yml` untouched.
- New items use data version 24, labeled “New since Jan 1”.
