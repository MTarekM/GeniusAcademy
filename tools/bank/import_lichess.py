"""Import a stratified sample of the Lichess puzzle database (CC0).

Download lichess_db_puzzle.csv.zst from https://database.lichess.org/#puzzles,
decompress it (zstd -d), then run:
    python3 tools/bank/import_lichess.py lichess_db_puzzle.csv 3000
and rebuild the manifest with python3 tools/bank/build_bank.py.
Writes content/bank/imported/chess-lichess.json. Lichess puzzles start one
move before the puzzle: the first move in Moves is the opponent's, and the
solver plays from the position after it.
"""
import csv
import json
import os
import random
import sys

BANDS = [(0, 800, 1), (800, 1200, 2), (1200, 1600, 3), (1600, 2000, 4), (2000, 2300, 5), (2300, 4000, 6)]


def level(rating):
    for lo, hi, lv in BANDS:
        if lo <= rating < hi:
            return lv
    return 6


def main(path, total):
    per = total // len(BANDS)
    buckets = {lv: [] for _, _, lv in BANDS}
    rng = random.Random(7)
    with open(path, newline="", encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f)):
            if int(row.get("Popularity") or 0) < 80 or int(row.get("NbPlays") or 0) < 500:
                continue
            lv = level(int(row["Rating"]))
            b = buckets[lv]
            if len(b) < per:
                b.append(row)
            else:  # reservoir sampling keeps a uniform sample per band
                j = rng.randint(0, i)
                if j < per:
                    b[j] = row
    out = []
    for lv, rows in buckets.items():
        for row in rows:
            moves = row["Moves"].split()
            out.append({
                "id": f"LICHESS-{row['PuzzleId']}", "track": "chess", "competition": None, "level": lv,
                "level_label": ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"][lv],
                "topics": row["Themes"].split(), "format": "chess_puzzle", "full_text": True,
                "statement": f"Find the best continuation after the opponent's move {moves[0]}. Position before that move (FEN): {row['FEN']}",
                "hints": [], "solution": " ".join(moves[1:]), "answer": moves[1], "has_solution": True, "title": None,
                "chess": {"fen": row["FEN"], "setup_uci": moves[0], "solution_uci": moves[1:], "rating": int(row["Rating"])},
                "source": {"type": "licensed_collection", "competition": None, "year": None, "round": None, "problem_number": None,
                           "canonical_url": f"https://lichess.org/training/{row['PuzzleId']}", "source_id": "lichess-puzzles"},
                "rights": {"status": "licensed", "license": "CC0-1.0", "redistribution_allowed": True,
                           "attribution": "Lichess puzzle database", "notes": "Public domain dedication (CC0)."},
                "review": {"status": "source_verified"},
            })
    dest = os.path.join(os.path.dirname(__file__), "..", "..", "content", "bank", "imported")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "chess-lichess.json"), "w", encoding="utf-8") as f:
        json.dump({"track": "chess", "source_id": "lichess-puzzles", "count": len(out), "records": out}, f, separators=(",", ":"))
    print(len(out), "puzzles written")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3000)
