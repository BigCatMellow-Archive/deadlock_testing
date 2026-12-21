# Item synergy on the Build and Abilities tabs (2026-12-21)

James asked to use the item pairing research (docs/item-ability-combos) on the site.

## What changed
- **Build tab, "Pairs with your build"**: under Your build, the 3 shop items that work best with what the build holds after upgrades (sum of item-chain scores). Same cards and + button as Suggested items (shared `suggestionCard`); a small line names the item it pairs with. Items already bought, their components and their upgrades are skipped.
- **Build tab, clash warning**: one line when two items in the build work against each other (today only Fury Trance with Refresher, Echo Shard, Shadow Weave, Radiant Regeneration, Surge of Power, Quicksilver Reload, Mercurial Magnum).
- **Abilities tab, "Scales with"**: under T1-T3, the 3 shop items each ability gets most from, with one word for the gain (Bigger, Longer, More often, Stronger, Gun buff, Triggers). Tap opens item Details, whose "With <hero>" section always lists that ability.
- No separate chains page.

## Data
- `tests/build_item_combos.py` adds `links` (item pairs with score) and `abilities` (hero → ability → items) to `src/data/item-combos.json`. Items that top most abilities (Ballistic Enchantment, Superior Duration...) are discounted (COMMON_PENALTY) so rows differ per ability. Street Brawl (tier 5) items are left out.
- New `src/features/item-synergy.js` (data only, `window.CompanionSynergy`). The hosted build still loads the data from `item-combos.js` and now fires `companion-combos` when it arrives.
- Web index.html 1,995 KB (cap 2 MB): little room left.

## Limits (from the research)
Scores rank, they are not DPS. Text-based triggers (e.g. Healing Tempo on heals) are marked Needs test in the research.

Evidence: /mnt/project-files/item-synergy/ (before/after). `python tests/check.py`: 0 failures.
