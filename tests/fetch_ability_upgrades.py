"""Refresh src/data/ability-upgrades.json: what each hero ability's T1/T2/T3 upgrade does.

Source: the game's own ability data (the in-game ability tooltip), read through
api.deadlock-api.com/v1/assets/heroes and /v1/assets/items (credited in Settings > Sources).
For each of a hero's four abilities this records the three upgrade lines as the game words
them: the tier's own tooltip text when the game has one, otherwise the changed numbers
("-20s Cooldown"). The app reads the snapshot offline; nothing is fetched at run time.

Usage (needs network access to api.deadlock-api.com):
    python tests/fetch_ability_upgrades.py
    python tests/fetch_ability_upgrades.py --from-dir saved/   # reuse saved heroes.json + items.json
Then run python tests/build.py and python tests/check.py (see docs/update-game-data.md).
"""

import argparse
import html
import json
import re
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "data"
OUT = DATA / "ability-upgrades.json"
API = "https://api.deadlock-api.com/v1/assets/{}?language=english"
SCALES = {"ETechPower": "Spirit", "EWeaponPower": "Weapon", "EBaseWeaponDamageIncrease": "Weapon"}


def fetch(kind):
    request = urllib.request.Request(API.format(kind), headers={"User-Agent": "deadlock-companion-fan-app/1.0"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return json.load(response)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def norm(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def plain(text):
    """Tooltip markup to plain text: drop inline icons, keep the words."""
    text = re.sub(r"<svg.*?</svg>", "", text or "", flags=re.S)
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\{[^}]*\}", "", text)
    text = re.sub(r"\s+", " ", html.unescape(text)).strip()
    return re.sub(r"\s+([.,])", r"\1", text)


def words(key):
    """CamelCase property name as words, for the few the game leaves unlabeled."""
    key = re.sub(r"^Ability", "", key)
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", key).strip()


def change(prop_name, upgrade, props):
    """One property upgrade as a short line, e.g. "-20s Cooldown"."""
    prop = props.get(prop_name) or {}
    raw = str(upgrade.get("bonus", "")).strip()
    try:
        value = float(re.sub(r"[^0-9.+-]", "", raw))
    except ValueError:
        return None
    if value == 0:
        return None
    label = (prop.get("label") or prop.get("postvalue_label") or words(prop_name)).strip()
    kind = upgrade.get("upgrade_type")
    if kind in ("EAddToScale", "EMultiplyScale"):
        who = SCALES.get(upgrade.get("scale_stat_filter") or (prop.get("scale_function") or {}).get("specific_stat_scale_type"))
        if not who:
            return None
        return ("+%g" % value if kind == "EAddToScale" else "×%g" % value) + " " + who + " scaling (" + label + ")"
    if kind == "EMultiplyBase":
        return "×%g %s" % (value, label)
    unit = (prop.get("postfix") or "").strip()
    if not unit and re.search(r"m$", raw):
        unit = "m"
    if unit == "m" and prop.get("css_class") == "move_speed":
        unit = "m/s"
    return ("+" if value > 0 else "") + ("%g" % value) + unit + " " + label


def tiers(record):
    desc = record.get("description") or {}
    props = record.get("properties") or {}
    out = []
    for n, tier in enumerate((record.get("upgrades") or [])[:3], 1):
        text = plain(desc.get("t%d_desc" % n))
        if not text:
            lines = [change(u.get("name"), u, props) for u in tier.get("property_upgrades") or []]
            text = ", ".join(l for l in lines if l)
        out.append(text)
    return out if len(out) == 3 and all(out) else None


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--from-dir", help="read saved heroes.json and items.json instead of fetching")
    args = parser.parse_args()
    if args.from_dir:
        load = lambda k: json.loads((Path(args.from_dir) / (k + ".json")).read_text(encoding="utf-8"))
    else:
        load = fetch
    api_heroes, api_items = load("heroes"), load("items")
    by_class = {r.get("class_name"): r for r in api_items if r.get("type") == "ability"}
    by_hero = {norm(h["name"]): h for h in api_heroes}
    ours = json.loads((DATA / "heroes.json").read_text(encoding="utf-8"))
    out, missing = {}, []
    for hero in ours:
        record = by_hero.get(norm(hero["name"]))
        if not record:
            missing.append(hero["name"])
            continue
        slots = [by_class.get(record["items"].get("signature%d" % i)) for i in range(1, 5)]
        slots = [s for s in slots if s]
        found = {}
        for i, ability in enumerate(hero["abilities"]):
            match = next((s for s in slots if norm(s["name"]) == norm(ability["name"])), None)
            if match is None and len(slots) == 4:
                match = slots[i]  # same slot; our name differs from the game's
            lines = tiers(match) if match else None
            if lines:
                found[ability["id"]] = lines
            else:
                missing.append(hero["name"] + " / " + ability["name"])
        if found:
            out[hero["id"]] = found
    OUT.write_text(json.dumps({
        "source": "Deadlock in-game ability data via api.deadlock-api.com",
        "fetchedOn": date.today().isoformat(),
        "heroes": out,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {sum(len(v) for v in out.values())} abilities for {len(out)} heroes to {OUT.relative_to(ROOT)}")
    if missing:
        print("No game record for: " + ", ".join(missing), file=sys.stderr)


if __name__ == "__main__":
    main()
