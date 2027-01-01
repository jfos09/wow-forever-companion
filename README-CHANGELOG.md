# WoW Forever Leveling Companion v19.4
Double-click `index.html`. It needs no server, no internet and no install.

**Saving**
- Everything autosaves in your browser under the `wowfc.save` key (schemaVersion 19; v1–v18 saves migrate automatically).
- Browser storage for a file opened from disk belongs to that one browser on that one machine. To move progress to a new version, another browser or another PC, go to Library → Save and backup → Export save, then use Import on the other side (from a file, or paste the text).
- Saves from older versions are migrated automatically, including the old Page's `FV1-…` codes. Fields the app doesn't recognize are kept.

**Shortcuts:** 1–7 tabs (Home, Build, Leveling, Gear & food, Professions, News, Library) · P/W/D/M character · ←/→ level (Shift: ±5) · / search · Space play talent order · E export · ? help

`build/` holds the generator (`data.py`, `app.html`) and the headless test (`test.py`). To rebuild after editing content, run `python3 build/data.py` and then `python3 build/make.py`. Talent data comes from the talentsforever.com exports generated 2026-11-27 for all three classes (snapshots bundled under `build/exports/`, fetched Nov 28; client 1.60.1.71139; they include Blizzard's Nov 25 Balance rework). `data.py` runs `data14.py` and then `data15.py` automatically. Build scripts use paths relative to the app folder (override with the `WF_ROOT` environment variable); run `python3 build/test.py` from the app folder.

## v19.4: biweekly refresh (Jan 1, 2027, PST)
Research notes and fact-check log: `RESEARCH-v19.4.md`. Checked Jan 1, 2027.
- **Paladin:** corrected Seal of Fury ranks 4–7 Judgement damage; Sense Undead from The Tome of Valor; level 60 book ranks. Ret A 12/8/31 stays the default; Prot B stays the alternative.
- **Warrior:** marked abilities learned from quests and books. Arms stays the two-hander path; two-handed Fury stays your option.
- **Druid:** marked Gift of the Wild and level 60 ranks learned from books. Feral Cat 9/32/10 stays the default.
- **Mage:** tooltips now show the Dec 22 Fire and Arcane damage; Cone of Cold rank 5 added at level 58. Frost 5/0/46 stays the default.
- Builds counts refreshed to Jan 1; expired Dec 27 fishing and Dec 22–29 Warsong Gulch banners removed. Save schema stays 19.
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v19.3: weekly refresh (Dec 26, 2026, PST)
Research notes and fact-check log: `RESEARCH-v19.3.md`. Checked Dec 26. Includes v19.1 and v19.2 (PR #5).
- **Events:** Stranglethorn Fishing Extravaganza Sun Dec 27; Warsong Gulch Call to Arms until Dec 29; Darkspear Islands Dec 29 – Jan 5; Feast of Winter Veil until Jan 2; next Darkmoon Faire Jan 4 – 11; next Arathi Basin Call to Arms Jan 5 – 12. Expired Dec 20 fishing and Dec 15–22 Arathi Basin banners removed.
- **Paladin:** Dragonbreath Chili, Shadow Oil and Frost Oil no longer scale with spell power (Dec 22); Reliquary of Tyr is Rare now (Dec 24). Ret A 12/8/31 stays #1; Prot B stays the alternative.
- **Warrior:** Bastion now increases Physical damage only (Dec 21); Reckless Swings uses a 1.5 sec global cooldown (Dec 24). Arms stays the two-hander path; two-handed Fury stays your option.
- **Druid:** no new Druid class tuning or Skyborne racial changes Dec 19–26. Feral Cat 9/32/10 stays the default.
- **Mage:** Dec 22 Fire and Arcane damage buffs; Shaper’s Terrace Lashers now cast Poison Bolt. Frost 5/0/46 stays the default.
- **Shared:** biscuits, rations and drinks restore 25% more mana (Dec 24); Arcanum of Rapidity adds 1% spell haste (Dec 22); ForeverAuras 1.4.78 (Dec 23); more class changes expected in January.
- **Gold:** Dec 26 prices and the weekly gold quest In Demand - Plague Records.
- Talents Forever Dec 21 exports applied and builds counts refreshed to Dec 26. Save schema stays 19.
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v19.2: weekly refresh (Dec 19, 2026, PST)
Research notes and fact-check log: `RESEARCH-v19.2.md`. Checked Dec 19. Includes v19.1 (PR #4).
- **Events:** Stranglethorn Fishing Extravaganza Sun Dec 20; Arathi Basin Call to Arms until Dec 22; Warsong Gulch Dec 22 – 29; Darkspear Islands Dec 29 – Jan 5; Feast of Winter Veil until Jan 2; next Darkmoon Faire Jan 4 – 11. Expired Dec 13–15 banners removed.
- **Paladin:** Dec 15 Holy tuning live, Holy tooltips updated; Dec 18 free Apprentice Riding from Lord Grayson Shadowbreaker. Ret A 12/8/31 stays #1.
- **Warrior:** Dec 15 tuning live (Mortal Strike, Spearing Strike, Enrage, Iron Will), with Dec 16 and Dec 18 fixes. Arms stays the two-hander path; two-handed Fury stays your option.
- **Druid:** Dec 17 fix: Leader of the Pack and Moonkin Aura no longer stack with the Camp Chair buff. Feral Cat 9/32/10 stays the default.
- **Mage:** Dec 14 Winter’s Chill change; Dec 17 Arcane row 5 talent now benefits from Eureka! and Arcane Subtlety. Frost 5/0/46 stays the default.
- **Shared:** raid loot rework live (Dec 14), Winter hats cosmetic (Dec 17), camping buffs pause under similar buffs (Dec 18), holiday letter (Dec 18).
- **Gold:** Dec 17 herb changes and Dec 19 prices.
- Talents Forever builds counts refreshed to Dec 19. Save schema stays 19.
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v19.1: weekly refresh (Dec 12, 2026, PST)
Research notes and fact-check log: `RESEARCH-v19.1.md`. Checked Dec 12.
- **Coming up (banners):** Tue Dec 15 class tuning (Warrior; Paladin Holy only), Mon Dec 14 raid loot rework (level 60), and events from the client calendar: Stranglethorn Fishing Extravaganza Sun Dec 13, Darkmoon Faire until Dec 14, Feast of Winter Veil Dec 15 – Jan 2, Arathi Basin Call to Arms Dec 15 – 22.
- **Paladin:** Dec 7 tuning marked live; Holy Shield, Seal of Fury and Oath of Light tooltips updated to Talents Forever’s Dec 8 export; Dec 8 mount riding and quest-item fixes; Dec 15 Holy-only tuning listed as coming. Ret A 12/8/31 stays #1.
- **Warrior:** no live changes this week; Dec 15 Arms buffs, Enrage rework and Iron Will listed as coming. Arms stays the recommended two-hander spec; two-handed Fury stays your option.
- **Druid:** Dec 7 Bear tuning marked live; Thick Hide tooltip updated; ForeverAuras 1.4.53/1.4.55 Druid fixes. Feral Cat 9/32/10 stays the default.
- **Mage:** Dec 11 low-rank absorb buffs. Frost 5/0/46 stays the default.
- **Gold:** Dec 11 Alchemy changes and Dec 12 prices (Warrior), Blacksmithing unchanged and Arcanite Bar down (Paladin), Dec 8 Craftsman’s Writs (shared).
- Talents Forever builds counts refreshed to Dec 12. Save schema stays 19.
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v2 changes
- **Paladin calculator:** all three trees (Holy, Protection, Retribution) with a 51-point cap at 60. "Plan at 60" ignores your current level.
- **Target build:** "★ Load target build 12/8/31" loads Jordan's build (press T on the Talents tab).
- **Leveling order:** the Paladin order runs 10→60 and ends exactly at the target build. Each point is labelled "Talents Forever" or "my choice".
- **Talents Forever links:** paste a talentsforever.com build link to import it, or use "Open on Talents Forever ↗" for the current build.
- **Data caveat:** the talent text is from the beta client plus Blizzard's Nov 2 changes, so treat it as the beta build.

## v3 changes
- **Real icons:** WoW talent, spell and racial icons replace the emoji. Talent tree backgrounds come from the same artwork Talents Forever uses.
- **Offline:** every image is embedded in `index.html`, so it still works offline. `assets/` keeps the original files for reference.
- **Where the images came from:**
  - Icon names come from Talents Forever's export (`talents[].icon`, `spellbook.icons`, `class_abilities`, `racials`).
  - Icon images were downloaded from `wow.zamimg.com/images/wow/icons/large/` (Wowhead's image server).
  - Tree backgrounds come from `talentsforever.com/assets/bg/` (381 Retribution, 382 Holy, 383 Protection, 161 Arms).
- **For personal, local use only:** the artwork is © Blizzard Entertainment.

## v4 changes
- **Target build selector** (Talents tab): #1 Ret 2H 12/8/31 (Benediction 5) and #2 Prot Consecration 12/31/8 (v4 also carried a second Ret variant; removed in v11). Each one has its own 10→60 order, playback, "Follow order to level N", target loading and a Talents Forever link.
- **Order labels:** every point is marked "consensus" (it names the agreeing sources) or "my choice" (it gives the reason). Every point also passes the row and prerequisite rules from the Talents Forever export.
- **Why this build:** a panel with the 18/18 scores, the kill speed and downtime tie-break, and the beta caveat (testing only went to level 30).
- **Rotation tab:** follows the selected build. Prot shows Seal of Fury, Consecration packs and Bulwark.
- **Save:** schema 4 stores `chars.pal.build`. Every v3 save migrates to the Ret build (since v11, a tree that followed the removed variant is converted to Ret A).
- **Tests:** 54 headless checks (39 from v3, 4 of them updated for schema 4 and the new default URL, plus 15 new).

## v5 changes
- **Per-character content:** every race- and class-specific item shows only on its own character, Human Paladin or Dwarf Warrior. Data rows carry a scope tag (paladin, warrior, human, dwarf or shared) and the app renders the active character's tags plus shared ones. This covers the racials card, header subtitle, route column, the fact-check log, sources, the professions gold notes and ability tooltip links. Search follows the active character too.
- **Shared note:** a neutral "Both characters" card replaces the mixed lines.
- **Tests:** a word-boundary leak scan of every tab and every tooltip, for each character at levels 1, 25 and 60, using a denylist built from the other character's racial, spell and talent names. 68 checks in total. Save schema 5 migrates v4 saves automatically.

## v6 changes
- **Professions:** each character has its own toggle between "Class benefit" and "Gold only". Each path shows a recommended pair, why, leveling milestones, confirmed benefits with source links, and a "Not yet confirmed for Forever" list. Every claim was fact-checked against Blizzard's camping article and Forever-specific sources (see the fact-check log).
- **Removed:** the Classic gathering skill and zone table and the rank skill and level gates, because they aren't confirmed for Forever.
- **Save:** schema 6. The toggle is stored per character in `chars.<c>.pm`, and a v5 save's global choice carries over to both characters.
- **Tests:** 79 checks.

## v7 changes — research through 7 November 2026, 7:19 AM PST
- Scoped **What's new since launch** on Now: individual class updates plus shared world/profession changes. Every entry has a date, evidence type and source. News is a bundled snapshot, not live monitoring.
- Official Nov 5–6 fixes: Reckless Swings/Gore Drinker tooltip clarification, Tanning Rack skill 125, spice vendor-price and overfast-spawn corrections, quest/dungeon reliability.
- Point labels now say **guide-backed** rather than implying multiple-source/live-performance consensus; every adaptation remains **my choice**.
- Paladin targets retained. Ret early order now follows Wowhead's Nov 4 launch guide (17–19 refunds, 21–22 movement). Prot reports are clearly unconfirmed.
- Warrior has all three current trees and full selectable Arms 31/20/0 and two-handed Fury 20/31/0 plans, validated point-by-point. No Talented Legacy extra point assumed. Rotation follows target. Your existing allocation is not changed by loading the update.
- Current Warrior links use the calculator's **-12** talent-order version suffix. All five target URLs were loaded and their exact point splits/zero remaining points verified. Older no-suffix Warrior links can refer to an obsolete tree order; use current links for Fury.
- New gold evidence cards distinguish confirmed mechanics, reported market scans and our recommendations. Camp Chair live listings now have dated community reports (not verified sales); starter Blacksmithing recipes are partially resolved without importing Classic-only weapon stats. No guaranteed prices or gold/hour; no RMT recommendation. The two per-character profession path toggles remain independent.
- **Correction to v6:** direct First Aid healing-potion recipes do exist. The camping article was only a sample, not an exhaustive recipe list. Exact trainer gates remain unconfirmed. Also, a solo camper contributes one object, not three or both profession buffs together.
- Schema 7 adds the Warrior target selection and retains v6 paths, talent points, notes, checklist progress and unknown fields. Older saves still migrate through all prior versions.
- Read `RESEARCH-v7.md` for sources, uncertainty and build decisions. Run `python3 build/test.py` from this directory for the regression suite. All browser artwork is embedded; no network requests are needed.

**v7 verification:** 111/111 automated checks passed, including both full Warrior plans, all Paladin targets, every-tab/tooltip character isolation across all five selected builds, v6 migration, path/build persistence, search, and zero network requests/console errors. Result: `build/test-results-v7.txt`. Current screenshots use the `screens/v7-` prefix.

## v8 changes (research checked Nov 11, 2026, 6:35 PM PST)
- **Time-limited banner** (Now tab): live countdowns.
  - **Pouch of Violet Dust claim window ends Nov 12, 4:30 PM PST.** This one is marked urgent.
  - The toy stops working in early December.
  - Raids open Dec 9.
  - Expired items move to an "Ended" line. "Hide" is saved in `dismissed` (schema 8), and you can undo it.
- **What's new:** new dated items from Blizzard's Nov 9–11 hotfixes, scoped by character and marked "New since Nov 7".
  - **Paladin:** Judgement is now a ranged attack, plus the Consecration fix, Cooldown Manager fixes and the Unsealed Fury/Windfury change.
  - **Warrior:** Sweeping Strikes keeps its charges, plus the Thunder Clap display fix.
  - **Shared:** dungeon XP +50%, gold from quests level 48+, fewer players in crowded zones, and Riverglades fixes.
- **Gold:** 1-copper minimum auction deposit, 60-minute auction mail, lower vendor prices for BoP crafted armor, Tailoring bag recipe changes, and dated US auction medians from AHledger (community data, Nov 11).
- **Talents Forever re-check:** both exports were regenerated Nov 10 (new hashes in Sources).
  - Paladin data is unchanged.
  - Warrior Gore Drinker now lists Reckless Swings.
  - Build targets and orders are unchanged.
- **Official notes in tooltips:** Judgement, Precision (ranged hit coverage unconfirmed), Consecration, Sweeping Strikes and Gore Drinker.
- **Rankings:** no change. Ret A is still #1 and Prot B #2 for solo play; Arms is still the Warrior default. No respec.
- **v7 corrections:**
  - The toy stays usable until early December; only the claim window ends Nov 12.
  - The Gore Drinker discrepancy is closed.
- See `RESEARCH-v8.md` for sources and the resolved vs unconfirmed list.

## v9 changes (research checked Nov 14, 2026, 9:35 AM PST)
- **Time-limited banner:**
  - **Auction House 1 copper minimum deposit arrives with US maintenance Tue Nov 17.** This is a new "📅 Coming" item; the time isn't announced.
  - **Darkmoon Faire in Elwynn: last full day Sun Nov 15.** This comes from a community calendar.
  - The Pouch of Violet Dust claim is now marked **Expired** (closed Nov 12, 4:30 PM PST). The toy stays usable until early December.
- **What's new** (marked "New since Nov 11"):
  - **Paladin:** Judgement of Command counts as melee again (Nov 13); stun diminishing returns; Talents Forever data check; Talents Forever popularity (most-planned Ret is 12/8/31); mixed Unsealed Wrath reports.
  - **Warrior:** Berserker Rage removes Sap; stun diminishing returns; Windfury/Whirlwind off-hand rule; Talents Forever data check; Arms vs 2H Fury anecdotes.
  - **Shared:** AH changes delayed; Shaman changes live Nov 12; dungeon trivial-XP rule; Blessed Band → Channeler's Ring; Fishing Extravaganza; route fixes; WoW Weekly; Darkmoon Faire.
- **Unread updates:** the Now tab shows how many updates you haven't read, with a **Mark as read** button. Read state is stored in `seenData` (schema 9).
- **Gold:**
  - Hold cheap stacks until the deposit drops.
  - Nov 14 US medians from AHledger for 8 materials.
  - Wool/silk note (inference).
  - Training-refund notice.
- **Tooltips and rotation:** official notes for Judgement, Seal of Command, Precision (inference, labeled), Unsealed Wrath and Berserker Rage. The rotation's Judgement line is corrected.
- **Rankings:** no change. No respec.
- **v8 corrections:**
  - Judgement of Command is melee.
  - The AH deposit and mail changes weren't live.
  - Seal of Command comes at level 20, not 22.
  - The Pouch claim is expired.
- **Save:** schema 9. A v8 save keeps everything; hidden banners are kept; `seenData` starts at 8, so v9 items show as unread.
- **Tests:** 172/172 (`build/test-results-v9.txt`). New checks cover:
  - v8→v9 migration, both by paste and from browser storage
  - the Pouch expired state
  - the AH "coming" banner flipping to live after Nov 18
  - per-character placement of every new fact, plus the leak scan
  - the Judgement of Command correction
  - Mark as read
  Screenshots use the `screens/v9-` prefix.
- See `RESEARCH-v9.md` for sources and the status list.

## v10 changes (stat research Nov 15, 2026, 3:30 PM PST)
- **New tab 8, "Stats & gear".** It has a leveling stat priority for every target build: Ret A and Prot B on the Paladin, and Arms and 2H Fury on the Warrior.
  - Each list is split into level phases, and the phase you're in is highlighted.
  - Your current target build opens first.
  - Every step says why it ranks there and carries an evidence tag: Blizzard, Talents Forever export, guides agree, datamine, guides disagree, inference or unconfirmed.
- **Also on the tab:**
  - The Blizzard stat rules (merged hit and crit, the new dodge/parry stat, less weapon skill on items, Judgement ranged vs Judgement of Command melee, +100% Rage on crits).
  - A stat conversion table, labelled by source.
  - The talents and racials that change stat values (Human racials on the Paladin only, Dwarf racials on the Warrior only).
  - Level-60 guide lists, marked provisional.
  - A "Not confirmed yet" list.
- **Paladin only: leveling weapon path, levels 14–31.**
  - Ironforge Greathammer, Rhahk'Zor's Hammer, Smite's Mighty Hammer, Verigan's Fist, Strike of the Hydra, Guardian's Dualblade, Corpsemaker and Heavehammer.
  - Your level's row is highlighted.
  - A 12-step Verigan's Fist checklist that autosaves (`chars.pal.wq`).
  - A warning built from three player reports of being locked out of the chain after abandoning or deleting steps (Nov 8, 11 and 14).
- **Saves:** schema 10. v9 saves migrate with everything kept; the Paladin gets an empty chain checklist.
- See `RESEARCH-v10.md` for sources.

## v11 changes (Nov 15, 2026, PST)
- **Your Paladin build is Ret A: Ret 2H Benediction 12/8/31** (https://talentsforever.com/paladin/60/050050002-503-05233011201301351-11). It is the default and the target, and it is labelled "your build". Prot Consecration 12/31/8 stays as the alternative.
- **The Deflection 12/8/31 variant is gone** from the build selector, talent orders, the Route/Now talent text (10–14 is now Benediction 5/5, and 34 is Unyielding Faith), stat priorities, news, the log and these docs. The Warrior's own Arms Deflection talent is unrelated and unchanged.
- **Save migration (schema 11):** a save that targeted the variant, or whose talent points followed it, switches to Ret A.
  - If your allocated points exactly match the first N points of the variant's old order, they are replaced by the first N points of Ret A's order (same point count, same level).
  - Any other manual allocation is kept untouched; only the selected target changes.
  - Notes, milestones, quests, the Verigan chain checklist, professions, town list, dismissals, unknown fields and all Warrior data are carried through. A one-time message says what happened.
- **Tests:** 215/215 headless checks pass (198 in v10; the variant-specific ones were rewritten, 17 net new). Results in `build/test-results-v11.txt`.

## v12 changes (research checked Nov 19, 2026, 8:45 AM PST)
- **Level 25 guide on the Paladin page** (Talents tab, top card; pointer on the Now tab from 25 to 29). It shows your 16 Ret A points at 25 and marks whether your tree matches. It also shows what comes next: Two-Handed Weapon Specialization 26–28, Conviction 3/3 at 29, Vengeance from 30.
- **Legacy perks explained and planned (Paladin page only).** Legacy is WoW Forever's account-wide perk system: three trees, 65 challenges at 1 point each, and up to 16 points spent per character at launch. Level 25 on a Paladin is your first point.
  - Recommended order: Well Rested 5 → Talented 5 → Field Guide 3 + Frequent Flier → Thrill of Adventure 2. Each step has a reason, an evidence tag and a source.
  - Interactive planner: enter your account Legacy points, then add or remove perks. It uses the export's point gates and prerequisites. "Load suggested picks" fills the plan.
  - Talented ranks raise the talent budget, so "Follow order" spends level − 9 + Talented points. Removing Talented while those points are spent is blocked, as the game does (player reports, Nov 16 and 18).
- **News Nov 14–19:**
  - The 1 copper auction deposit is live since the Nov 17 reset, per news sites; it isn't in Blizzard's notes yet.
  - Blizzard Nov 16 Fury fixes (Warrior page).
  - Soulforge Armor gets Spell Power, and Blizzard says Paladin tanks should favor Spell Power. The Prot B stat list is updated.
  - Reagent Economy fix, questing and camping fixes, UBRS difficulty restored, and Legacy reset caveats.
  - Both Talents Forever exports were re-fetched Nov 19 and are byte-identical, so there are no talent changes.
- **Cooking past 150 (Professions tab, both characters):** Expert Cookbook from Shandrina in Ashenvale (1g, Cooking 125, cap 225), Clamlette Surprise for 300, and Goblin Deviled Clams for 136–186. Source: WoW Camp community guide.
- **Leveling food (Stats & gear tab, both characters):** eat Strength food. Well Fed gives +5% kill XP for 15 minutes after 10 seconds of eating. Picks for 25, 35 and 45, plus Stamina food only when you keep dying. Sources: RankedBoost and MaxDPS community guides.
- **Save:** schema 12 adds `legacyPts` (account total) and `chars.<c>.legacy` (per-character perks). Older saves migrate with empty picks and everything else kept.
- **Tests:** see `build/test-results-v12.txt`.

## v13 changes: UI/UX cleanup (Nov 19, 2026, PST)
No game facts changed in this release. It only changes layout, navigation and readability, and every item, source and log row is still in the app.
- **Tabs (5+2):** Home · Build · Leveling · Gear & food · Professions, then News · Library. Keys 1–7. Old tabs map as follows:
  - Now → Home
  - Rotation and Talents → Build
  - Route and Checklists → Leveling
  - Stats & gear → Gear & food
  - Sources → Library
- **Header:** the search box and tabs sit in one slim sticky header (103px on desktop, 87px on mobile; it was 242px on mobile). On phones the tabs stay on one row and scroll sideways, and search opens as a full-width bar.
- **Home:**
  - The top card shows your level, your zone, the next talent point and the next training.
  - Below it are cards for Legacy (Paladin only), your gear goal, food for your level, 3 news items for your character, your next-up list, active deadlines (ended ones are folded) and your notes.
- **News tab:**
  - Filters: All, This character, Shared world.
  - Views: Unread, All, Archive. The Archive holds the 4 superseded or corrected items.
  - Gold and market notes now live only here.
  - Search still finds archived items.
- **Only the current level bracket is open** in the talent order, route, stat phases, weapon path and food table. Search opens any folded bracket that has a match, then folds it again when you clear the search.
- **Build:** the talent tree comes first. The Legacy guide and planner, the rotation and the "why this build" panel follow.
- **Evidence tags** are now coloured dots:
  - Hover a dot to see its label and source.
  - Tap or click it for a popover with the source link.
  - Each tab has one legend at the bottom.
- **Folding sections:** side sections can be folded. The open or closed state is saved per character, and going back to the default clears the saved entry.
- **Library** replaces Sources:
  - Open evidence comes first, with resolved items folded underneath.
  - The fact-check log and the source list are folded and show their counts.
  - The Save and backup card is always open.
- **Readability:** one card style, 16px body text and a lighter muted colour. All visible text on every tab now meets 4.5:1 contrast; v12 had 55 failing style combinations.
- **Search:** results appear as a jump list grouped by tab. Use ↑/↓ and Enter to move through it, and Esc to clear.
- **One home per fact:**
  - Deadlines: Home.
  - Food: Gear & food (Professions links to it).
  - Gold: News.
  - Resolved and open evidence: Library.
  - Racials, downtime and gold tips: Leveling → Solo play.
- **Save:** schema 13 adds `ui.newsFilter`, `ui.newsView` and `chars.<c>.ui.collapsed`, and maps old tab names to the new tabs. Real saves made by the v11 and v12 apps are in `build/fixtures/` and are tested to keep every field.
- **Tests:** see `build/test-results-v13.txt`. Screenshots: `screens/v13-pal-home.png`, `screens/v13-pal-home-mobile.png`, `screens/v13-pal-build.png`, `screens/v13-pal-news.png`.

## v14 changes: third character (Skyborne Druid) and Nov 19–24 news (Nov 24, 2026, PST)
Research notes: `RESEARCH-v14.md` (Nov 19–21) and its Nov 24 addendum. Checked Nov 24, 11:30 AM PST.

**New character: High Order Skyborne Druid ("sky elf")**
- Third chip in the header (orange), key **D**. Everything Druid or Skyborne shows only on the Druid; nothing from the Paladin or Warrior shows there.
- Race: Skyborne, High Order side (Alliance, like your other two). Racials from the Talents Forever export: Walk on Air, Read Leyline, Elemental Insight, Wind Blessed (+2% haste; Blizzard's preview said 1%). Race card on the Leveling tab with sources.
- Build tab: Balance, Feral Combat and Restoration trees with real icons and backgrounds. Two builds with full 10→60 orders, both checked point by point:
  - #1 Feral Cat 9/32/10 (Talents Forever's most-used leveling order, 41%).
  - #2 Balance 36/0/15 (33.8%).
  - Why-this-build panel, rotations by level and form (caster, Bear, Cat; Balance alternative), level 25 guide and Legacy picks for the Druid.
- Leveling: Zephras Isle 1–12, skycutter to Dalaran, portal to Stormwind, then Westfall or Loch Modan, Darkshore, Ashenvale, Wetlands. Class quests: Bear Form (Zephras Isle, 10), Moonglade (12), Cure Poison (14), Aquatic Form (16), Cat Form (20), Sunken Temple (50). Milestones and checklists autosave per character.
- Gear & food: stat priority per build and level band (weapon DPS first for Feral; spell power for Balance; Strength vs Agility marked "guides disagree"), Feral two-hander path and Balance staff path.
- Professions: Skinning + Leatherworking (class), Herbalism + Skinning (gold).

**News Nov 19–24** (marked "New since Nov 19"): Blizzard hotfixes of Nov 19, 20 and 23 by character (Paladin 2H Spec fix, Warrior Mortal Strike fix, Druid Feralheart fix and the Druid fix history since Nov 6, Skyborne fixes), shared items (dungeon cap 5/hour, clam dishes now Stamina food, world buffs, Motes soulbound, Seed Hybridizer), the 1-copper deposit status (community data), podcast summaries, raids still Dec 9.

**App**
- Save schema 14: migration adds an empty Druid and keeps all Paladin and Warrior data. Tested on real v11, v12 and v13 saves (`build/fixtures/save-v13-real.json` was made with the v13 app).
- Druid data lives in `build/data14.py` (run automatically at the end of `data.py`).
- `build/test.py` and `build/leak.py` cover three characters. `build/whitelist14.json` lists the few words allowed on more than one character.
- Note: screenshots from the failed Nov 21 refresh describe features that were never shipped; they were moved to `screens/stale-nov21-routine/`.
- **Tests:** see `build/test-results-v14.txt`.
- **Screenshots:** `screens/v14-dru-home.png`, `screens/v14-dru-home-mobile.png`, `screens/v14-dru-build.png`, `screens/v14-news.png`.

## v15 changes: Balance rework and Nov 24–28 news (Nov 28, 2026, PST)
Research notes: `RESEARCH-v15.md`. Checked Nov 28, 9:30 AM PST.

**Druid**
- **Balance build rebuilt** for Blizzard's Nov 25 rework. #2 Balance is now 38/0/13 (was 36/0/15, which can no longer be taken).
  - Levels 10–53 follow Wowhead's post-rework order (Nov 26), with Moonkin Form at 40.
  - The last 7 points are marked "my choice".
  - Same first 21 points; the level-30 link is unchanged.
  - The Balance rotation and the why-this-build panel are updated.
  - #1 Feral Cat 9/32/10 is unchanged.
- **Talent trees** come from the Nov 27 export: Starlight Wrath, Moon and Stars, Improved Starfire with 2 ranks, Dreamstate (new icon), Eclipse and Moonkin Form text.

**Paladin**
- The charger quest "Judgment and Redemption" (level 60) now notes Journeyman Riding and Lord Grayson Shadowbreaker (Blizzard, Nov 25).
- The Judgement tooltip notes the Nov 25 refresh fix.
- Ret A and Prot B are unchanged.

**News Nov 24–28** (marked "New since Nov 24"), each item scoped to its own character:
- Paladin: Judgement refresh, Exorcism crits, Libram of Law, Oath of Light, Wowhead's 3-stack Unsealed Wrath, Vengeance still open.
- Human: Kirin Tor reputation.
- Warrior: Weaponmaster in Battlegrounds, Sunder Armor dungeon report.
- Dwarf: Wildhammer and Kirin Tor reputation.
- Druid: rework, talent reset, Hurricane and Genesis, Quick and the Dead, Faerie Fire report.
- Shared: dungeon, zone and Legacy fixes, Night Watchman's Torch, layer addons, raids still Dec 9.
- Gold: dated ForeverDB prices (Nov 28, 8:26 AM PST); Alchemy 275 transmute cooldown on the Warrior.
- Superseded v14 items (Nov 21 prices, Nov 13 Druid export) moved to the Archive.

**App**
- Save schema 15. Migration 14→15:
  - Renames the two renamed Balance talents.
  - Clears a Druid plan that has 3+ Improved Starfire or any Moonfury points, as Blizzard did. The old plan is kept as `talentsBeforeNov25`, and a one-time notice is shown.
  - Paladin and Warrior data are untouched.
- Tested on a save made by the real v14 app (`build/fixtures/save-v14-real.json`).
- v15 data lives in `build/data15.py`.
- **Tests:** see `build/test-results-v15.txt` (392/392 passed; leak scan 0 hits).
- **Screenshots:** `screens/v15-pal-home.png`, `screens/v15-pal-news.png`, `screens/v15-war-news.png`, `screens/v15-dru-news.png`, `screens/v15-dru-balance-build.png`, `screens/v15-dru-home-mobile.png`. Earlier screenshots are not in the v15 zip.

## v16 changes: Dec 1 hotfixes, Dec 9 raid time, Dec 3 prices, Add-ons (Dec 3, 2026, PST)
Research notes: `RESEARCH-v16.md`. Checked Dec 3, about 2:45 PM PST. Research was shortened for speed; unchecked items stay unconfirmed.
- **Blizzard Dec 1 hotfixes (shared):** Stamina gives 15 health per point above 20 (was 10); bandages, food and healing potions heal 25% more; drinks give 25% more mana; outdoor enemies do 20% more damage; level 50+ dungeon enemies do 10% more.
- **Druid (Blizzard Dec 1):** Demoralizing Roar taps targets; Feral Charge (Cat) no longer breaks Prowl on failed charges; Plated Armorfish armor no longer multiplied in Bear Form.
- **Raids:** open Wed Dec 9, 3:00 PM PST globally (Blizzard, Dec 3). Weekly reset NA Tuesdays 7:00 AM PST. Onyxia needs the Drakefire Amulet.
- **Pouch of Violet Dust:** still only "early December".
- **Gold:** Dec 3 prices (ForeverDB, US Normal Alliance, 2:04 PM PST) replace the Nov 28 prices (archived).
- **Add-ons:** ForeverAuras section in the Library (general parts shared; aura picks per character).
- Save schema 16. Migration 15→16 changes no fields; v14 and v15 saves load.

## v17 changes: fourth character (Gnome Mage) and Dec 3–4 news (Dec 4, 2026, PST)
- **Gnome Mage** added as the fourth character (switch with **M**). Save schema 17: migration 16→17 (and older) adds the Mage empty; Paladin, Warrior and Druid saves are untouched.
- Mage sections: Home, Build (Arcane/Fire/Frost trees with real icons; Frost 5/0/46 default = my pick until Jordan confirms; Arcane 38/10/3 alternative), Leveling (Gnome race card, route from Coldridge Valley, milestones, class quests), rotation, stats, Mage food card (Spell Power food), professions (Tailoring + Enchanting vs gathering), Legacy picks, ForeverAuras picks (Helios Frost, Vandice).
- News: Blizzard Dec 3 hotfixes (tribute buffs; Paladin Eye for an Eye and Sanctified Judgement), Dec 4 client-file hotfix (raid set bonuses), Mage hotfix history since launch.
- Pouch of Violet Dust banner no longer assumes a Dec 1 cutoff: "ends early December (no exact date from Blizzard)".
- Druid: polearms trainable from level 20 (client weapon table via guides); Cat Strength vs Agility still split.
- Paladin "Precision" official note no longer shows on the Mage's Precision (shared talent name).
- Testing: basic only (smoke.py 45/45 across 4 characters; leak.py 0 hits). Full test.py not run, per Jordan.
- Notes: RESEARCH-v17.md.

## v17.1: formatting fix (Dec 4, 2026, PST)
Jordan: "a lot of the formatting has changed and it looks like trash now. Let's make it visually appealing again and fit the screen."
- **Header / 4-character switcher:** in v17 the fourth character made the header wrap. The title broke onto two lines and the Mage button dropped to a second row, even on wide screens. v17.1 puts it back to v16's single row on desktop (1200px and up). On tablets (641–1199px) it uses a tidy two-row layout. On mobile (640px and below) the four character buttons, level controls and search icon all fit.
- **Mobile sideways scroll:** at 390px, v17's page was 399px wide, so it scrolled sideways on every tab. v17.1 fits within 390px.
- **Build tab, "Leveling order 10→60":** an old CSS rule (`.ordlist div`) also styled the bracket wrappers inside the list. That squeezed every row into a 42px column, so talent names and notes piled up on top of each other ("BenedicBenediction", "Launch- Launch-"). This was already in v16. v17.1 only applies the row grid to the rows themselves, so the list reads in two columns on desktop and one column on mobile.
- No content changed: data.json is identical to v17. The Gnome Mage and all v17 news are kept. Save schema stays 17, and APPV is 17.1.0.
- Checks: smoke.py 45/45; leak.py 0 hits (with whitelist17); new `build/fit.py` checks that the page scrollWidth is no wider than the viewport on every tab and character at 1440, 1280 and 390: 84/84.
- Screenshots (v16 / v17 / v17.1): `screens/v17.1/`.

## v18 changes: Dec 4–5 news (Dec 5, 2026, PST)
Research notes: `RESEARCH-v18.md`. Checked Dec 5, about 9:30 AM PST.
- **Coming Mon Dec 7 (time not announced):** Blizzard's Dec 4 class tuning, second wave. A dated banner shows on the Paladin and on the Druid only.
- **Paladin:** Righteous Fury threat +80%; Seal of Fury, Judgement of Fury and Holy Shield about 18% less damage; Seal of Fury absorb 100%; Improved Righteous Fury 4/8/12%; Holy Shock healing +20%, Oath of Light about +50%. Ret A is unaffected. Prot B gets tankier and kills a little slower. No build change.
- **Warrior:** no Warrior lines in the tuning; Arms and 2H Fury unchanged.
- **Druid:** Natural Reaction, Thick Hide and Lacerate up; Bear threat multipliers down. Cat leveling (Feral Cat A) and Balance B are unaffected. No build change.
- **Mage:** no Mage lines in the tuning. Mobalytics (Dec 4) suggests Arcane first; Frost 5/0/46 stays the default (my pick), and Arcane 38/10/3 is still the alternative.
- **Tooltips:** talent trees use Talents Forever's Dec 4 exports (`build/exports18/`). The tuned talents and spells carry a note that the new value may not be live until Blizzard confirms it.
- **Shared:** Dec 4 hotfixes (Blackmaw Hold Purge; Reginald Windsor Sap-immune in "The Great Masquerade"); client build 1.60.1.71309; Pouch of Violet Dust re-checked (still no end date); raids still Dec 9, 3:00 PM PST.
- **Gold:** Dec 5 prices for each character's path (ForeverDB, US Normal Alliance, lowest listing, read 9:04 AM PST). The Dec 3 price entries are archived.
- Save schema 18. Migration 17→18 changes no fields; v14–v17 saves load with all four characters intact.
- Data for this version is in `build/data18.py` (run automatically at the end of `data.py`).
- Testing: basic only. smoke.py 47/47; leak.py 0 hits across all four characters at levels 1, 25 and 60. Full test.py not run, per Jordan.
- Screenshot: `screens/v18/v18-home.png`.

## v18.1: confirm or drop (Dec 5, 2026, PST)
Jordan: "Either confirm the unconfirmed stuff or drop them please." Research notes and the full confirmed/dropped log: `RESEARCH-v18.1.md`. Checked Dec 5, about 5:00 PM PST.
- Every item is now either confirmed by Blizzard, Talents Forever, ForeverDB or Wowhead Forever (with a source link and date), or removed. The app has no "unconfirmed" or "still open" lists, tags or notes. Library shows only Resolved.
- Added as confirmed: Vengeance tooltip, Cat Form quest (level 20), Cat Form Strength vs Agility, Legacy Reagent Economy after death, layer add-on limits, per-class hit and expertise caps at level 60, Find Minerals, Mage Talents Forever leveling counts, Arcanite transmute materials.
- Level tables: the zone and dungeon cells that were blank are filled from Wowhead's Forever zones list; cells with no confirmed value are blank, not marked.
- Removed: forum, player-report, community and opinion news; Inference and Unconfirmed stat rows; third-party price and guide entries; the exact Pouch of Violet Dust date (the app says "removed in early December").
- Layout and styling are unchanged from v17.1. Save schema stays 18 (no save-shape change). Data: `build/data181.py` reads the frozen `build/data18.json` and writes `build/data.json`; `data.py` runs it last.
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v18.2: post-launch leveling specs (Dec 6, 2026, PST)
Jordan asked for sources newer than Talents Forever’s Nov 5 leveling counts (those stop at launch). Research notes: `RESEARCH-v18.2.md`. Checked Dec 6, about 1:00 PM PST.
- The `/leveling` pages are unchanged: counted Nov 5 from plans made Sep 18–Nov 4, and not recounted. That window is pre-launch.
- The `/builds` pages (plans with 41 or more points) are recounted a few times a day. Figures below were read Dec 6. These are calculator plans, not in-game characters. Paladin, Warrior and Mage windows still include some pre-launch days; the Druid window starts Nov 25 and is fully post-launch.
- **Paladin:** Ret A 12/8/31 stays the default; Prot B stays #2. Talents Forever builds (Dec 6, 37,673 since Oct 30): Protection 42%, Retribution 35%, Holy 23%, but 12/8/31 is still the #1 single build. Mobalytics (Dec 4) and Wowhead (Nov 23) still recommend Ret for solo leveling. Warcraft Logs dungeon split from Nov 28 is shown as endgame context only (Prot 46.9%, Ret 33%, Holy 20.1%).
- **Warrior:** Arms is now marked as the recommended two-hander leveling spec. Current guides (Mobalytics Dec 4, Wowhead Fury Dec 5) treat Fury as dual-wield. Two-handed Fury stays Jordan’s option, labelled as having no current guide support; no respec is forced. Builds (Dec 6, 26,505 since Nov 3): Protection 39%, Fury 38%, Arms 23%.
- **Druid:** Feral Cat 9/32/10 stays the default; Balance 38/0/13 stays the alternative. Builds (Dec 6, 13,183 since Nov 25): Feral 45%, Balance 31%, Restoration 24%. 9/32/10 is the #3 single build; Mobalytics (Dec 4) ends at 9/31/11. The Why panel and the level 20 row explain that until 20 this plan is used in Bear Form (Cat Form is a level 20 quest).
- **Mage:** Frost 5/0/46 stays the default; Arcane 38/10/3 stays the alternative. Builds (Dec 6, 35,344 since Oct 28): Frost 48%, Arcane 28%, Fire 24%, but the #1 single build is Arcane 34/8/9. Mobalytics (Dec 4) suggests starting Arcane early and swapping to Frost later; that option is presented fairly, not as a required change.
- Layout and styling are unchanged from v17.1. Save schema stays 18. Data: `build/data182.py` reads frozen `build/data181.json` and writes `build/data.json`.
- Weekly refresh sources to re-check: Talents Forever `/builds` (and whether any `/leveling` page gets a new count date), Wowhead Forever leveling guides, Mobalytics Forever leveling guides, and new Warcraft Logs / Archon dungeon snapshots (endgame only).
- Testing: basic only (smoke.py, leak.py with whitelist17.json, fit.py).

## v18.3: header and layout alignment polish (Dec 6, 2026, PST)
Layout only; no content, data or save-schema change (schema stays 18).
- Header: the level “+” and number no longer sit under the search box at 1200 px and wider. The level control now has its own slot on the tab row (right side), so nothing overlaps at any width. Narrower widths keep the two-row layout; phones keep the compact row.
- All header controls share one height and one vertical center line; the search magnifier is centered in its box.
- Tab shortcut numbers and the News count badge are centered in their pills with even spacing.
- Section titles that used a different font (Stat priority, Leveling weapon path, News, Evidence snapshot) now match the other card titles.
- Checklist rows: level labels line up with the first line of text.
- Keyboard focus outlines on header buttons, character pills and tabs.

## v19.0 changes
- **Armory profile per character** (Home tab, under the hero card). Each of the four characters keeps its own profile: region (US by default; EU, KR, TW), the in-game name, a "last updated" date, and professions with skill levels.
- **Name or Armory link:** type a name like "Aragon Pugger", or paste an Armory link such as `https://worldofwarcraft.blizzard.com/en-us/forever/us/armory?q=Aragon+Pugger` or a character page link (`…/forever/us/armory/character/aragon-pugger`). The app reads the name and region from the link. Forever names have no realm.
- **Open on Armory ↗** opens the official Armory search in a new tab; **Character page ↗** opens the character page directly. Nothing is fetched from Blizzard; levels and professions are entered by hand.
- **Level:** −/+ buttons, a number box and quick picks (10–60). It is the same level as the slider at the top, so every level change updates the profile's "last updated" date.
- **Professions:** up to six per character, with skill and cap (75/150/225/300). Saved per character only.
- **Save:** schema 19. Schema 18 saves migrate with nothing lost; each character gets an empty US profile. Profiles are in `wowfc.save` and in Export/Import.

## v19.0.1 changes
- **Removed the talent-source notice** on the Build tab (the growing “⚠ Talent text: … Snapshot retrieved … no claim of a live server scrape.” banner), for all four characters.
- Also removed the “Data: talentsforever.com export, <date>” line under the talent trees, and the export generated/retrieved/SHA-256 line from the Library’s Evidence snapshot. The talent data itself is unchanged. Provenance stays in the research notes only.
- The build no longer copies Talents Forever’s `source` text into the app data, so the banner cannot come back. Save schema stays 19.
- **Play order highlight:** stepping through the 10–60 order no longer rebuilds the page on each point (that was the full-screen flash). A glowing ring in the class color slides to the talent just picked, about 180 ms, and the matching row in the leveling order is highlighted. Earlier talents stay lit; later ones stay dim. The ring does not animate if you have “reduce motion” on.
