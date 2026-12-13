"""Build the Genius Academy competition archive.

Usage: python3 tools/bank/build_bank.py
Writes content/bank/<track>.json shards and content/bank/manifest.v1.json.
The build is seeded, so running it again gives identical files.
Imported shards (for example content/bank/imported/*.json from the Lichess
importer) are listed in the manifest if present but never overwritten here.
"""
import json
import os
import random
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generators as g  # noqa: E402
from handwritten import handwritten  # noqa: E402
from official_index import all_records  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "content", "bank")
TRACKS = ["mathematics", "physics", "chemistry", "biology", "informatics", "chess", "reasoning"]
LEVELS = ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"]


def build():
    rng = random.Random(20261213)
    records = []
    records += all_records()
    records += handwritten()
    records += g.maths(rng, 40)
    records += g.physics(rng, 30)
    records += g.chemistry(rng, 30)
    records += g.biology(rng, 30)
    records += g.informatics(rng, 30)
    records += g.reasoning(rng, 40)
    records += g.chess_puzzles(rng, 150, 50)
    for r in records:
        r["level_label"] = LEVELS[r["level"]]
    ids = Counter(r["id"] for r in records)
    dup = [k for k, v in ids.items() if v > 1]
    if dup:
        raise SystemExit(f"duplicate ids: {dup[:5]}")
    os.makedirs(OUT, exist_ok=True)
    shards = []
    for t in TRACKS:
        rs = [r for r in records if r["track"] == t]
        path = os.path.join(OUT, f"{t}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"track": t, "count": len(rs), "records": rs}, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        shards.append({"track": t, "file": f"content/bank/{t}.json", "count": len(rs)})
    imported_dir = os.path.join(OUT, "imported")
    imported = []
    if os.path.isdir(imported_dir):
        for name in sorted(os.listdir(imported_dir)):
            if name.endswith(".json"):
                with open(os.path.join(imported_dir, name), encoding="utf-8") as f:
                    d = json.load(f)
                imported.append({"track": d["track"], "file": f"content/bank/imported/{name}", "count": d["count"],
                                 "source_id": d.get("source_id")})
                records += d["records"]

    def by(key):
        return dict(sorted(Counter(key(r) for r in records).items()))

    manifest = {
        "version": "1.0.0",
        "record_schema": "schemas/bank-record.v1.schema.json",
        "notice": "Competition archive. Official past papers are indexed by link only unless their source licence allows reuse; academy originals are drafts pending subject review. Counts are records, not verified coverage of every past paper.",
        "total_records": len(records),
        "shards": shards,
        "imported_shards": imported,
        "counts": {
            "by_track": by(lambda r: r["track"]),
            "by_level": by(lambda r: r["level_label"]),
            "by_source_type": by(lambda r: r["source"]["type"]),
            "by_competition": by(lambda r: r["source"]["competition"] or "academy original"),
            "full_text": sum(1 for r in records if r["full_text"]),
            "link_only": sum(1 for r in records if not r["full_text"]),
            "with_solution": sum(1 for r in records if r["has_solution"]),
        },
    }
    with open(os.path.join(OUT, "manifest.v1.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(manifest["counts"], indent=1))


if __name__ == "__main__":
    build()
