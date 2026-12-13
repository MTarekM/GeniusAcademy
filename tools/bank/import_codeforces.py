"""Index Codeforces problems by metadata only (name, rating, tags, link).

Statements stay on Codeforces. Run on a machine that can reach codeforces.com:
    python3 tools/bank/import_codeforces.py
then rebuild the manifest with python3 tools/bank/build_bank.py.
Writes content/bank/imported/informatics-codeforces.json.
"""
import json
import os
import urllib.request

BANDS = [(0, 1000, 2), (1000, 1500, 3), (1500, 2000, 4), (2000, 2500, 5), (2500, 9999, 6)]


def main():
    with urllib.request.urlopen("https://codeforces.com/api/problemset.problems", timeout=60) as r:
        data = json.load(r)
    out = []
    for p in data["result"]["problems"]:
        rating = p.get("rating")
        if not rating or "contestId" not in p:
            continue
        lv = next(lv for lo, hi, lv in BANDS if lo <= rating < hi)
        url = f"https://codeforces.com/problemset/problem/{p['contestId']}/{p['index']}"
        out.append({
            "id": f"CF-{p['contestId']}-{p['index']}", "track": "informatics", "competition": "Codeforces", "level": lv,
            "level_label": ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"][lv],
            "topics": p.get("tags", []), "format": "programming", "full_text": False, "statement": None, "hints": [],
            "solution": None, "answer": None, "has_solution": False, "title": p["name"], "codeforces_rating": rating,
            "source": {"type": "official_index", "competition": "Codeforces", "year": None, "round": str(p["contestId"]),
                       "problem_number": p["index"], "canonical_url": url, "source_id": "codeforces"},
            "rights": {"status": "link_only", "license": None, "redistribution_allowed": False,
                       "attribution": "Codeforces and the problem authors", "notes": "Metadata and link only."},
            "review": {"status": "metadata_verified"},
        })
    dest = os.path.join(os.path.dirname(__file__), "..", "..", "content", "bank", "imported")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "informatics-codeforces.json"), "w", encoding="utf-8") as f:
        json.dump({"track": "informatics", "source_id": "codeforces", "count": len(out), "records": out}, f, separators=(",", ":"))
    print(len(out), "problems indexed")


if __name__ == "__main__":
    main()
