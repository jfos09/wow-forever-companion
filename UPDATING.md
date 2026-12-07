# How to update this app

Future updates follow this path. Never merge a pull request without Jordan’s go-ahead.

## Branch and rebuild

1. Start from the latest `main`.
2. Create a branch named `update/<version>` (for example `update/v18.3`).
3. Add or edit the data layer (`build/data*.py`), `build/app.html`, and research notes as needed. Keep race- and class-specific info on its own character. Only include facts confirmed by Blizzard, Talents Forever, ForeverDB, or Wowhead Forever; otherwise drop them. Do not change the layout or styling unless the change is about that. Never add provenance/disclaimer banners to the app.
4. Rebuild:
   ```bash
   python3 build/data.py
   python3 build/make.py
   ```
5. Run the basic tests only (no `test.py`, no screenshots):
   ```bash
   python3 build/smoke.py
   python3 build/leak.py build/whitelist17.json
   python3 build/fit.py
   ```
   Expected: smoke 67/67 (or the current count), leak 0 hits across all four characters, fit 84/84 (or the current count).
6. Bump the schema and add a migration only if the save shape changes. Schema 19 is current.

## Open a pull request — do not merge yet

```bash
git add -A
git commit -m "v<version>: short summary"
git push -u origin update/<version>
gh pr create --base main --head update/<version> --title "v<version>: short summary" --body "..."
```

The PR body should include:

- A per-character summary (Paladin, Warrior, Druid, Mage) of what changed and what stayed the default.
- Source links and dates for any new numbers.
- Test results (smoke, leak, fit).
- Whether the save schema changed.
- A reminder that Pages will update the live site about a minute after merge.

## Merge

Wait for Jordan to say yes, then merge. Do not merge on a standing assumption. After merge, GitHub Pages publishes the new `index.html` from `main`. Confirm the live link still loads.

## Weekly refresh sources

On the Saturday refresh, re-check (and add only confirmed items):

- Talents Forever `/builds` pages and `/popular`, and whether any `/leveling` page has a new count date (the Nov 5 counts are pre-launch and frozen until then).
- Wowhead Forever leveling guides.
- Mobalytics Forever leveling guides.
- Icy Veins only when its changelog moves those pages.
- New Warcraft Logs or Archon dungeon snapshots, labeled as endgame/dungeon usage, not a leveling rank.
- Blizzard notes and hotfixes.

Keep the Arms / two-handed Fury note: Arms is the recommended two-hander leveling spec; current guides treat Fury as dual-wield; two-handed Fury stays Jordan’s option with no current guide support; never force a respec.
