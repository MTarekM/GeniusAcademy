"""More link-only indexes of official past papers.

Each record stores metadata and a link only (see official_index.py). Problem
counts per year follow the usual format of each contest and are provisional:
every record is marked metadata_unverified until checked against the source.
IOI task names and CSES titles were read from the organisers' own pages on
14 Dec 2026 (tools/bank/data/).
"""
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
AOPS_WIKI = "https://artofproblemsolving.com/wiki/index.php/"
AOPS_COLLECTIONS = "https://artofproblemsolving.com/community/c13_contest_collections"


def _lines(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f if l.strip() and not l.startswith("# ")]


def _aops(year, contest, n):
    return f"{AOPS_WIKI}{year}_{contest}_Problems/Problem_{n}"


def mo_series(_rec, comp, sid, years, n, url, levels, track="mathematics", skip=(), topics=None, prefix=None):
    out = []
    for y in years:
        if y in skip:
            continue
        for p in range(1, n + 1):
            lvl = levels(p) if callable(levels) else levels
            tp = topics(p) if callable(topics) else (topics or [])
            u = url(y, p) if callable(url) else url
            out.append(_rec(f"OFF-{prefix or sid.upper()}-{y}-P{p}", track, comp, y, None, f"P{p}", lvl, u,
                            "proof", tp, source_id=sid))
    return out


def amc(_rec):
    out = []

    def add(comp, contest_slug, y, n, lvl, fmt="short_answer", label=None):
        for q in range(1, n + 1):
            rid = f"OFF-{comp.replace(' ', '').replace('/', '')}-{y}-Q{q}".upper()
            r = _rec(rid, "mathematics", label or comp, y, comp, f"Q{q}", lvl(q), _aops(y, contest_slug, q),
                     fmt, source_id="amc")
            r["title"] = f"{comp.replace(' Fall ', '')} {y}{' (Fall)' if 'Fall' in comp else ''} Q{q}"
            out.append(r)
    a8 = lambda q: 1 if q <= 12 else (2 if q <= 22 else 3)
    a10 = lambda q: 2 if q <= 10 else (3 if q <= 20 else 4)
    a12 = lambda q: 3 if q <= 10 else (4 if q <= 20 else 5)
    aime = lambda q: 4 if q <= 5 else 5
    for y in range(1999, 2027):
        if y != 2021:  # no AMC 8 was held under the 2021 name
            add("AMC 8", "AMC_8", y, 25, a8)
    for y in range(1985, 1999):  # AMC 8's predecessor
        add("AJHSME", "AJHSME", y, 25, a8, label="AMC 8")
    for y in range(1950, 2000):  # AMC 12's predecessor
        n = 50 if y <= 1959 else 40 if y <= 1967 else 35 if y <= 1973 else 30
        add("AHSME", "AHSME", y, n, lambda q, n=n: 2 if q <= n // 3 else (3 if q <= 2 * n // 3 else 4), label="AHSME")
    for y in range(2000, 2027):
        if y <= 2001:
            add("AMC 10", "AMC_10", y, 25, a10)
            add("AMC 12", "AMC_12", y, 25, a12)
        else:
            for v in "AB":
                add(f"AMC 10{v}", f"AMC_10{v}", y, 25, a10, label="AMC 10")
                add(f"AMC 12{v}", f"AMC_12{v}", y, 25, a12, label="AMC 12")
        if y == 2021:
            for v in "AB":
                add(f"AMC 10 Fall {v}", f"Fall_AMC_10{v}", y, 25, a10, label="AMC 10")
                add(f"AMC 12 Fall {v}", f"Fall_AMC_12{v}", y, 25, a12, label="AMC 12")
    for y in range(1983, 2000):  # one AIME paper a year before 2000
        add("AIME", "AIME", y, 15, aime, label="AIME")
    for y in range(2000, 2027):
        for v in ("I", "II"):
            add(f"AIME {v}", f"AIME_{v}", y, 15, aime, label="AIME")
    return out


def us_olympiads(_rec):
    out = []
    out += mo_series(_rec, "USAMO", "usamo", range(1972, 2027), 6, lambda y, p: _aops(y, "USAMO", p),
                     lambda p: 5 if p in (1, 4) else 6)
    out = [r for r in out if not (r["source"]["year"] <= 1995 and r["source"]["problem_number"] == "P6")]
    out += mo_series(_rec, "USAJMO", "usamo", range(2010, 2027), 6, lambda y, p: _aops(y, "USAJMO", p),
                     lambda p: {1: 4, 4: 4, 2: 5, 5: 5}.get(p, 6), prefix="USAJMO")
    return out


def regional(_rec):
    out = []
    out += mo_series(_rec, "Balkan MO", "balkan-mo", range(1984, 2027), 4, AOPS_COLLECTIONS,
                     lambda p: {1: 4, 2: 5}.get(p, 6), prefix="BMO-BALKAN")
    out += mo_series(_rec, "JBMO", "jbmo", range(1997, 2027), 4, AOPS_COLLECTIONS,
                     lambda p: 4 if p < 4 else 5)
    out += mo_series(_rec, "Iberoamerican MO", "ibero", range(1985, 2026), 6, AOPS_COLLECTIONS,
                     lambda p: {1: 4, 4: 4, 2: 5, 5: 5}.get(p, 6), prefix="IBERO")
    bw_topic = lambda p: [["algebra"], ["combinatorics"], ["geometry"], ["number theory"]][min((p - 1) // 5, 3)]
    out += mo_series(_rec, "Baltic Way", "baltic-way", range(1990, 2026), 20, AOPS_COLLECTIONS,
                     lambda p: 4 if (p - 1) % 5 < 3 else 5, topics=bw_topic, prefix="BALTICWAY")
    out += mo_series(_rec, "Canadian MO", "cmo", range(1969, 2027), 5, "https://cms.math.ca/Competitions/CMO/",
                     lambda p: 4 if p <= 2 else 5, prefix="CMO")
    out += mo_series(_rec, "RMM", "rmm", range(2012, 2027), 6, "https://bmos.ukmt.org.uk/home/rmm.shtml",
                     lambda p: 5 if p in (1, 4) else 6)
    out += mo_series(_rec, "BMO1 (UK)", "ukmt-bmo", range(2006, 2026), 6, "https://bmos.ukmt.org.uk/home/bmo.shtml",
                     lambda p: 3 if p <= 2 else 4, prefix="UK-BMO1")
    out += mo_series(_rec, "BMO2 (UK)", "ukmt-bmo", range(2006, 2027), 4, "https://bmos.ukmt.org.uk/home/bmo.shtml",
                     lambda p: 5, prefix="UK-BMO2")
    return out


def shortlist(_rec):
    out = []
    counts = {"A": 6, "C": 7, "G": 7, "N": 7}  # conservative: most years have at least these
    names = {"A": "algebra", "C": "combinatorics", "G": "geometry", "N": "number theory"}
    for y in range(2006, 2026):
        for c, n in counts.items():
            for k in range(1, n + 1):
                out.append(_rec(f"OFF-ISL-{y}-{c}{k}", "mathematics", "IMO Shortlist", y, names[c], f"{c}{k}",
                                5 if k <= 2 else 6, "https://www.imo-official.org/problems.aspx", "proof",
                                [names[c]], source_id="imo"))
    return out


def physics(_rec):
    out = []
    ipho_skip = {1973, 1978, 1980, 2020}
    for y in range(1967, 2026):
        if y in ipho_skip:
            continue
        for t in (1, 2, 3):
            out.append(_rec(f"OFF-IPHO-{y}-T{t}", "physics", "IPhO", y, "Theory", f"T{t}", 6,
                            "https://www.ipho-new.org/documentations/", "long_form", source_id="ipho"))
    for y in range(2000, 2026):
        if y == 2020:
            continue
        for t in (1, 2, 3):
            out.append(_rec(f"OFF-APHO-{y}-T{t}", "physics", "APhO", y, "Theory", f"T{t}", 6,
                            "https://physics.bgu.ac.il/~katsye/links2ipho/", "long_form", source_id="apho"))
    for y in range(2017, 2027):
        for t in (1, 2, 3):
            out.append(_rec(f"OFF-EUPHO-{y}-T{t}", "physics", "EuPhO", y, "Theory", f"T{t}", 6,
                            "https://eupho.ut.ee/", "long_form", source_id="eupho"))
        out.append(_rec(f"OFF-EUPHO-{y}-EXP", "physics", "EuPhO", y, "Experiment", "paper", 6,
                        "https://eupho.ut.ee/", "paper", source_id="eupho", title=f"EuPhO {y} Experiment paper"))
    aapt = "https://aapt.org/physicsteam/PT-exams.cfm"
    for y in range(2007, 2027):
        for q in range(1, 26):
            out.append(_rec(f"OFF-FMA-{y}-Q{q}", "physics", "F=ma", y, None, f"Q{q}", 3 if q <= 15 else 4, aapt,
                            "short_answer", ["mechanics"], source_id="aapt"))
        for p in ("A1", "A2", "A3", "A4", "B1", "B2"):
            out.append(_rec(f"OFF-USAPHO-{y}-{p}", "physics", "USAPhO", y, "Part " + p[0], p, 5, aapt, "long_form",
                            source_id="aapt"))
    return out


def chemistry(_rec):
    out = []
    for y in range(2000, 2026):
        for k in range(1, 26):
            out.append(_rec(f"OFF-ICHOPREP-{y}-P{k}", "chemistry", "IChO preparatory problems", y, "Theoretical",
                            f"P{k}", 5, "https://www.icho.sk/", "long_form", source_id="icho"))
    acs = "https://www.acs.org/education/olympiad/prepare-for-exams.html"
    for y in range(2000, 2027):
        out.append(_rec(f"OFF-USNCO-{y}-LOCAL", "chemistry", "USNCO", y, "Local exam", "paper", 3, acs, "paper",
                        source_id="usnco", title=f"USNCO {y} Local exam"))
        if y == 2020:
            continue  # national exam not held in 2020
        out.append(_rec(f"OFF-USNCO-{y}-NAT1", "chemistry", "USNCO", y, "National Part I", "paper", 4, acs, "paper",
                        source_id="usnco", title=f"USNCO {y} National exam Part I"))
        for k in range(1, 9):
            out.append(_rec(f"OFF-USNCO-{y}-NAT2-P{k}", "chemistry", "USNCO", y, "National Part II", f"P{k}", 5, acs,
                            "long_form", source_id="usnco"))
        out.append(_rec(f"OFF-USNCO-{y}-NAT3", "chemistry", "USNCO", y, "National Part III (lab)", "paper", 5, acs,
                        "paper", source_id="usnco", title=f"USNCO {y} National exam Part III"))
    return out


def biology(_rec):
    out = []
    for y in range(2004, 2027):
        for rnd, lvl in (("Open exam", 4), ("Semifinal exam", 5)):
            out.append(_rec(f"OFF-USABO-{y}-{rnd.split()[0].upper()}", "biology", "USABO", y, rnd, "paper", lvl,
                            "https://www.usabo-trc.org/", "paper", source_id="usabo", title=f"USABO {y} {rnd}"))
    return out


def informatics(_rec):
    out = []
    years = {int(y): (host, url) for y, host, url in (l.split("|") for l in _lines("ioi_years.txt"))}
    seen = {}
    for line in _lines("ioi_tasks.txt"):
        y, day, name = line.split("|")
        y = int(y)
        seen[(y, day)] = seen.get((y, day), 0) + 1
        k = seen[(y, day)]
        host, url = years[y]
        rec = _rec(f"OFF-IOI-{y}-D{day}-{k}", "informatics", "IOI", y, f"Day {day}", name, 6, url, "programming",
                   source_id="ioi", title=f"IOI {y} ({host}) Day {day}: {name}")
        rec["review"]["status"] = "metadata_verified"
        out.append(rec)
    mon = [("dec", -1), ("jan", 0), ("feb", 0), ("open", 0)]
    divs = [("Bronze", 2), ("Silver", 3), ("Gold", 4), ("Platinum", 5)]
    for season_end in range(2016, 2027):
        for m, off in mon:
            y = season_end + off
            key = f"{m}{y % 100:02d}"
            url = f"https://usaco.org/index.php?page={key}results"
            for div, lvl in divs:
                for p in (1, 2, 3):
                    out.append(_rec(f"OFF-USACO-{key.upper()}-{div.upper()}-P{p}", "informatics", "USACO", y,
                                    f"{m.capitalize()} {div}", f"P{p}", lvl, url, "programming", source_id="usaco",
                                    title=f"USACO {m.capitalize()} {y} {div} P{p}"))
    section = None
    cses_lvl = {"Introductory Problems": 1, "Sorting and Searching": 2, "Dynamic Programming": 3,
                "Graph Algorithms": 3, "Range Queries": 4, "Tree Algorithms": 4, "Mathematics": 4,
                "String Algorithms": 4, "Geometry": 4, "Sliding Window Problems": 3, "Interactive Problems": 4,
                "Bitwise Operations": 4, "Construction Problems": 4}
    for line in _lines("cses.txt"):
        if line.startswith("## "):
            section = line[3:]
            continue
        tid, name = line.split(" ", 1)
        rec = _rec(f"OFF-CSES-{tid}", "informatics", "CSES Problem Set", None, section, tid, cses_lvl.get(section, 5),
                   f"https://cses.fi/problemset/task/{tid}", "programming", [section.lower()], source_id="cses",
                   title=f"CSES {name}")
        rec["review"]["status"] = "metadata_verified"
        out.append(rec)
    return out


def more_records(_rec):
    return (amc(_rec) + us_olympiads(_rec) + regional(_rec) + shortlist(_rec) + physics(_rec) + chemistry(_rec)
            + biology(_rec) + informatics(_rec))
