"""Link-only index of official competition papers.

Only bibliographic metadata and a link to the organiser's archive are stored.
No statement or solution text is copied, because reuse terms have not been
confirmed for these archives (see content/bank/sources.v1.json).
Counts per year are provisional and marked unverified until checked against
each organiser's archive.
"""

def _rec(rid, track, comp, year, rnd, num, level, url, fmt, topics=None, source_id=None, title=None):
    return {
        "id": rid, "track": track, "competition": comp, "level": level,
        "topics": topics or [], "format": fmt, "full_text": False,
        "statement": None, "hints": [], "solution": None, "answer": None, "has_solution": False,
        "title": title or f"{comp} {year} {rnd + ' ' if rnd else ''}{num}".strip(),
        "source": {"type": "official_index", "competition": comp, "year": year, "round": rnd,
                   "problem_number": num, "canonical_url": url, "source_id": source_id or comp.lower()},
        "rights": {"status": "link_only", "license": None, "redistribution_allowed": False,
                   "attribution": f"{comp} organisers", "notes": "Metadata and official link only. Open the organiser's archive for the statement."},
        "review": {"status": "metadata_unverified"},
    }

def imo():
    url = "https://www.imo-official.org/problems.aspx"
    out = []
    for y in range(1959, 2027):
        if y == 1980:
            continue  # no IMO held in 1980
        n = 7 if y in (1960, 1962) else 6
        for p in range(1, n + 1):
            day = "Day 1" if p <= (n + 1) // 2 else "Day 2"
            pos = (p - 1) % 3 if n == 6 else None
            lvl = 5 if pos == 0 else 6
            out.append(_rec(f"OFF-IMO-{y}-P{p}", "mathematics", "IMO", y, day, f"P{p}", lvl, url, "proof"))
    return out

def egmo():
    out = []
    for y in range(2012, 2027):
        for p in range(1, 7):
            lvl = {0: 4, 1: 5, 2: 6}[(p - 1) % 3]
            out.append(_rec(f"OFF-EGMO-{y}-P{p}", "mathematics", "EGMO", y, "Day 1" if p <= 3 else "Day 2", f"P{p}", lvl, "https://www.egmo.org/", "proof"))
    return out

def apmo():
    out = []
    for y in range(1989, 2027):
        for p in range(1, 6):
            lvl = 4 if p == 1 else (5 if p <= 3 else 6)
            out.append(_rec(f"OFF-APMO-{y}-P{p}", "mathematics", "APMO", y, None, f"P{p}", lvl, "https://www.apmo-official.org/", "proof"))
    return out

def putnam():
    out = []
    for y in range(1985, 2026):
        for s in "AB":
            for k in range(1, 7):
                lvl = 5 if k <= 2 else 6
                out.append(_rec(f"OFF-PUTNAM-{y}-{s}{k}", "mathematics", "Putnam", y, f"Session {s}", f"{s}{k}", lvl,
                                "https://kskedlaya.org/putnam-archive/", "proof"))
    return out

def papers():
    """Paper-level records where per-problem titles still need a pass."""
    out = []
    spec = [
        ("IPhO", "physics", "https://www.ipho-new.org/documentations/", ["Theory", "Experiment"], {2020}),
        ("IChO", "chemistry", "https://www.icho.sk/", ["Theoretical", "Practical"], {2020}),
        ("IBO", "biology", "https://www.ibo-info.org/", ["Theory", "Practical"], {2020}),
    ]
    for comp, track, url, rounds, skip in spec:
        for y in range(2000, 2026):
            if y in skip:
                continue
            for r in rounds:
                rid = f"OFF-{comp.upper()}-{y}-{r.upper().replace(' ', '')}"
                rec = _rec(rid, track, comp, y, r, "paper", 6, url, "paper")
                rec["title"] = f"{comp} {y} {r} paper"
                out.append(rec)
    return out

def all_records():
    from official_more import more_records
    from official_world import world_records, science_records
    return imo() + egmo() + apmo() + putnam() + papers() + more_records(_rec) + world_records(_rec) + science_records(_rec)
