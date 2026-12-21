# 2026-12-21 · Look like the game's hero splash

- **Baseline:** lab `main` after syncing with deadlock `main` (ac714e9) and the hero tags data from deadlock PR 147 (branch `data/hero-tags`). Sync commit 5fa154e.
- **Asked by:** James (2026-12-20/21): make the site feel more like the in-game "Introducing <hero>" splash (role tags such as Morbid / Area Denial / Necromancer, the ability icon row) as an influence, not a redo. Try it on the lab first so the main site keeps working.
- **Hypothesis:** the game's own role words and colours make each hero recognisable at a glance, without adding reading.
- **Non-goals:** no stats or win rates from other sites; no game font (the existing free/system condensed stack is used); no new network calls.

## What changed

- `src/data/hero-tags.json` (official tags + `colors.style` accent per hero) is attached at build time as `gameTags` and `accent` (`tests/game_data.py`). The app's own `tags` (used by filters) are unchanged.
- New `src/features/hero-splash.js`: shared sticker builder and accent painter, used by both places below.
- **Hero page banner (every tab):** the brass "Control ◆ Gunplay" line is replaced by the three official role tags as stickers in the hero's accent colour (dark or cream ink picked by contrast). Under them, the four abilities as round cream discs with the official icons. A disc opens the Abilities tab at that ability's card. The banner frame takes a tint of the accent. Heroes without game tags keep the old brass line.
- **Hero introduction:** the same stickers slap in under the name logo just after it wipes in, and leave with it.
- Overview's ability quick reference keeps its controls; the banner keeps a copy of the disc row so it looks the same on every tab.

## Evidence

Before/after pairs (desktop 1440×900, phone 390×844): `/mnt/project-files/game-splash-look/`.
Checks: `tests/check.py`, `tests/browser_check.py` (updated: four banner discs, stickers match `currentHero.gameTags`, accent set), `tests/hero_intro_check.py`, `tests/ui_consistency_check.py`, `tests/offline_art_check.py` all pass.

## Decision

Waiting on James (retain / revise / reject). Not promoted to deadlock `main`.
