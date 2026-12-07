# WoW Forever Leveling Companion

A local companion for leveling four characters in [World of Warcraft: Forever](https://worldofwarcraft.blizzard.com/en-us/forever): a Human Paladin, a Dwarf Warrior, a Skyborne Druid, and a Gnome Mage.

Current version: **v19.0.1**. Save schema 19.

## Open the latest version

After GitHub Pages is on, the app lives at a fixed link (see the Pages settings on this repo, or the latest successful “Deploy to GitHub Pages” run). Bookmark that link. It updates about a minute after a change is merged to `main`. You do not need to download a zip.

Live app: https://jfos09.github.io/wow-forever-companion/. This repo is public, and so is the site: anyone with the link can open the app. Your saves stay in your own browser.

## Move your saves

The app autosaves in your browser under the key `wowfc.save`. A new web link is a different origin, so it starts with no saves. To move them:

1. In your current copy (the downloaded file), open the **Library** tab (shortcut `7`).
2. Scroll to **Save and backup**.
3. Click **⬇ Export save (.json)**. Your browser downloads a file named like `wowforever-save-2026-12-06.json`.
4. Open the Pages link.
5. Go to **Library** → **Save and backup**, then click **⬆ Import from file** and choose that JSON file.

You can also paste the file’s text into the box and click **Load pasted save**. Press `E` anywhere to export. Schema 18 and older saves migrate automatically. Export includes each character’s Armory profile.

## Armory profiles

On the Home tab, each character has an Armory profile: type the character’s name (or paste an Armory link), pick the region, and use **Open on Armory ↗** to view it on Blizzard’s site. Level and professions are entered by hand and stay with that character only.

## Updates

Future updates come as pull requests. See [UPDATING.md](UPDATING.md). A change is merged only after you say yes. Version history and research notes are in [README-CHANGELOG.md](README-CHANGELOG.md), `RESEARCH-v18.2.md`, and earlier research files.

## Build locally

```bash
python3 build/data.py    # rebuilds build/data.json from the data*.py layers
python3 build/make.py    # writes index.html
python3 build/smoke.py
python3 build/leak.py build/whitelist17.json
python3 build/fit.py
```

Or set `WF_ROOT` to this directory if you run the tests from elsewhere.
