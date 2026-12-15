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
import generators2 as g2  # noqa: E402
from handwritten import handwritten  # noqa: E402
from technique_sets import technique_sets  # noqa: E402
from walkthroughs import WALKTHROUGHS, PROBLEMS  # noqa: E402
from official_index import all_records  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "content", "bank")
TRACKS = ["mathematics", "physics", "chemistry", "biology", "informatics", "chess", "reasoning"]
LEVELS = ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"]


def _have_chess():
    try:
        import chess  # noqa: F401
        return True
    except ImportError:
        return False


def _chess_from_shards():
    """Without python-chess, reuse the chess records already built (same seeds give the same puzzles)."""
    out = []
    for name in sorted(os.listdir(OUT)):
        if name.startswith("chess.") and name.endswith(".json"):
            with open(os.path.join(OUT, name), encoding="utf-8") as f:
                out += json.load(f)["records"]
    assert out, "python-chess is missing and there are no chess shards to reuse"
    return out


SHARD_MAX = 2500  # records per shard file, so the browser only loads what a search needs


def build():
    rng = random.Random(20261213)
    records = []
    records += all_records()
    records += handwritten()
    records += g.maths(rng, 150)
    records += g.physics(rng, 120)
    records += g.chemistry(rng, 120)
    records += g.biology(rng, 120)
    records += g.informatics(rng, 120)
    records += g.reasoning(rng, 120)
    chess_ok = _have_chess()
    records += g.chess_puzzles(rng, 600, 150) if chess_ok else _chess_from_shards()
    rng2 = random.Random(20261214)
    records += g2.maths2(rng2, 150)
    records += g2.physics2(rng2, 150)
    records += g2.chemistry2(rng2, 150)
    records += g2.biology2(rng2, 150)
    records += g2.informatics2(rng2, 150)
    records += g2.reasoning2(rng2, 150)
    records += technique_sets(random.Random(20261216), 40)
    if chess_ok:
        records += g2.black_to_move(g.chess_puzzles(random.Random(20261215), 300, 80))
    # attach Genius Academy step-by-step solutions to past problems (statements stay linked)
    by_id = {r["id"]: r for r in records}
    missing = [rid for rid in WALKTHROUGHS if rid not in by_id]
    assert not missing, f"walkthroughs for unknown ids: {missing[:5]}"
    for rid, wt in WALKTHROUGHS.items():
        by_id[rid]["walkthrough"] = {"answer": wt["answer"], "steps": wt["steps"], "author": "Genius Academy",
                                     "check": wt.get("check", "Final answer matches the official answer key; key steps re-checked by code.")}
        for extra in ("idea", "trap", "choices", "code"):
            if wt.get(extra):
                by_id[rid]["walkthrough"][extra] = wt[extra]
        if rid in PROBLEMS:
            by_id[rid]["walkthrough"]["problem"] = PROBLEMS[rid]
    assert set(PROBLEMS) <= set(WALKTHROUGHS), "restated problems need a walkthrough"
    # drop generated items whose statement repeats an earlier one (small templates run out of variety)
    seen, kept = set(), []
    for r in records:
        if r["source"]["type"] == "academy_generated":
            if r["statement"] in seen:
                continue
            seen.add(r["statement"])
        kept.append(r)
    records = kept
    for r in records:
        r["level_label"] = LEVELS[r["level"]]
    ids = Counter(r["id"] for r in records)
    dup = [k for k, v in ids.items() if v > 1]
    if dup:
        raise SystemExit(f"duplicate ids: {dup[:5]}")
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):  # clear shards from earlier builds
        if name.endswith(".json") and name not in ("manifest.v1.json", "sources.v1.json"):
            os.remove(os.path.join(OUT, name))
    shards = []
    for t in TRACKS:
        for kind in ("official", "original"):
            rs = [r for r in records if r["track"] == t and (r["source"]["type"] == "official_index") == (kind == "official")]
            for part in range(0, len(rs), SHARD_MAX):
                chunk = rs[part:part + SHARD_MAX]
                name = f"{t}.{kind}.{part // SHARD_MAX + 1}.json"
                with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
                    json.dump({"track": t, "kind": kind, "count": len(chunk), "records": chunk}, f, ensure_ascii=False, separators=(",", ":"))
                    f.write("\n")
                shards.append({"track": t, "kind": kind, "file": f"content/bank/{name}", "count": len(chunk)})
    imported_dir = os.path.join(OUT, "imported")
    imported = []
    if os.path.isdir(imported_dir):
        for name in sorted(os.listdir(imported_dir)):
            if name.endswith(".json"):
                with open(os.path.join(imported_dir, name), encoding="utf-8") as f:
                    d = json.load(f)
                imported.append({"track": d["track"], "kind": "licensed", "file": f"content/bank/imported/{name}", "count": d["count"],
                                 "source_id": d.get("source_id")})
                records += d["records"]

    def by(key):
        return dict(sorted(Counter(key(r) for r in records).items()))

    manifest = {
        "version": "1.1.0",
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
            "with_walkthrough": sum(1 for r in records if r.get("walkthrough")),
            "on_site": sum(1 for r in records if r.get("full_text") or (r.get("walkthrough") or {}).get("problem")),
            "by_competition_year": {c: {str(y): n for y, n in sorted(Counter(r["source"]["year"] for r in records
                                                                          if r["source"]["competition"] == c and r["source"]["year"]).items())}
                                    for c in sorted({r["source"]["competition"] for r in records if r["source"]["type"] == "official_index"})},
            "by_competition_track": {c: next(r["track"] for r in records if r["source"]["competition"] == c)
                                     for c in sorted({r["source"]["competition"] for r in records if r["source"]["type"] == "official_index"})},
            "by_track_and_kind": {t: dict(sorted(Counter(("official" if r["source"]["type"] == "official_index" else "original")
                                                          for r in records if r["track"] == t).items())) for t in TRACKS},
        },
    }
    with open(os.path.join(OUT, "manifest.v1.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(manifest["counts"], indent=1))


if __name__ == "__main__":
    build()
