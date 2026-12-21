"""Write src/data/item-combos.json: the short combo notes shown in item Details.

Source: the item x ability combo research in docs/item-ability-combos/output/combos.json
(re-run that pipeline after a patch, see its README). This keeps only what Details shows:

* chains: other items this one works with (stat boosts, triggers) and the few that clash.
* heroes: for each hero, the abilities this item helps most, one plain line each.

Usage:
    python tests/build_item_combos.py
Then run python tests/build.py and python tests/check.py.
"""

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "item-ability-combos" / "output" / "combos.json"
DATA = ROOT / "src" / "data"
OUT = DATA / "item-combos.json"

CHAINS_PER_ITEM = 4      # best "works with" items, clashes are always kept
ABILITIES_PER_HERO = 2   # best abilities per hero for one item
MIN_PAIR_SCORE = 0.1     # below this the change is too small to mention


def short(text, ability):
    """Drop the ability name the dialog already shows: 'Siphon Life Radius: 10m → 12m' → 'Radius: 10m → 12m'."""
    text = re.sub(r"\s+", " ", text.strip())
    if text.startswith(ability + ":"):
        text = text[len(ability) + 1:].strip()
    elif text.startswith(ability + " ") and not text.startswith(ability + " heals"):
        text = text[len(ability) + 1:]
    text = re.sub(r" \((?:longer|shorter|same)[^)]*\)", "", text)  # tooltips name the thing, no explaining
    text = re.sub(r"^: ", "", text)
    return text[:1].upper() + text[1:]


def chain_text(text, other, own):
    """'Greater Expansion also boosts Heroic Aura's radius: 35m → 45.5m' → 'boosts radius: 35m → 45.5m'.

    The dialog shows the other item's tile beside the line, so its name and this item's name are dropped."""
    for name, its in ((other, own), (own, other)):
        if text.startswith(name + " "):
            text = re.sub(r"^also ", "", text[len(name) + 1:])
            text = text.replace(its + "'s ", "its " if name == own else "")
            break
    text = re.sub(r", so " + re.escape(own) + r" procs more$", ": more procs", text)
    return text[:1].upper() + text[1:]


def main():
    combos = json.loads(SOURCE.read_text(encoding="utf-8"))
    heroes = json.loads((DATA / "heroes.json").read_text(encoding="utf-8"))
    items = json.loads((DATA / "items.json").read_text(encoding="utf-8"))
    hero_id = {h["name"]: h["id"] for h in heroes}
    ability_id = {(h["name"], a["name"]): a["id"] for h in heroes for a in h["abilities"]}
    item_id = {i["name"]: i["id"] for i in items}
    names_by_id = {i["id"]: i["name"] for i in items}
    names = [entry["n"] for entry in combos["items"]]
    abilities = combos["abilities"]

    chains = defaultdict(list)
    for a, b, score, kind, _confidence, text in combos["chains"]:
        for own, other in ((a, b), (b, a)):
            chains[item_id[names[own]]].append((kind == "anti", score, item_id[names[other]], kind, text))

    by_hero = defaultdict(lambda: defaultdict(list))
    for ab, it, score, _imbued, lines in combos["pairs"]:
        if score < MIN_PAIR_SCORE:
            continue
        ability = abilities[ab]
        # One line per pair: a behaviour change first, then the biggest number.
        line = max(lines, key=lambda l: (l[4], l[3]))
        by_hero[item_id[names[it]]][hero_id[ability["h"]]].append(
            (score, ability_id[(ability["h"], ability["n"])], re.sub(r", so .+ procs more$", ": more procs", short(line[2], ability["n"])), line[4]))

    out = {}
    for key in sorted(set(chains) | set(by_hero)):
        record = {}
        ranked = sorted(chains.get(key, []), key=lambda c: (-c[0], -c[1]))
        clashes = [c for c in ranked if c[0]]
        works = [c for c in ranked if not c[0]][:CHAINS_PER_ITEM]
        seen, rows = set(), []
        for _, _, other, kind, text in clashes + works:
            if (other, text) in seen:
                continue
            seen.add((other, text))
            rows.append([other, "clash" if kind == "anti" else "trigger" if kind == "item_trigger" else "boost",
                         chain_text(text, names_by_id[other], names_by_id[key])])
        if rows:
            record["chains"] = rows
        hero_rows = {}
        for hero, entries in sorted(by_hero.get(key, {}).items()):
            entries.sort(key=lambda e: -e[0])
            hero_rows[hero] = [[ability, text, behaviour] for _, ability, text, behaviour in entries[:ABILITIES_PER_HERO]]
        if hero_rows:
            record["heroes"] = hero_rows
        if record:
            out[key] = record

    snapshot = {
        "source": "docs/item-ability-combos (Deadlock game data via api.deadlock-api.com; stacking rules from deadlock.wiki)",
        "generated": combos["meta"].get("generated", ""),
        "items": out,
    }
    OUT.write_text(json.dumps(snapshot, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} items, {OUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
