"""Link-only index of national and regional olympiads from around the world.

National olympiads have problem counts that change from year to year, so they
are indexed one record per year (the whole paper) rather than per problem.
Years are the editions we are confident were held; every record is marked
metadata_unverified until checked against the source. PAMO years were read
from its Wikipedia edition table on 14 Dec 2026 (1996 cancelled).
"""
AOPS_COLLECTIONS = "https://artofproblemsolving.com/community/c13_contest_collections"
PAMO_URL = "https://artofproblemsolving.com/wiki/index.php/Pan_African_MO_Problems_and_Solutions"

# (competition, short id, country or region, first year, last year, level)
NATIONALS = [
    ("China MO", "CHN-MO", "China", 1986, 2025, 6),
    ("China TST", "CHN-TST", "China", 2002, 2025, 6),
    ("China Girls MO", "CGMO", "China", 2002, 2025, 5),
    ("All-Russian MO", "RUS-MO", "Russia", 1993, 2025, 5),
    ("Iran MO (3rd round)", "IRN-MO3", "Iran", 1996, 2025, 5),
    ("Iran TST", "IRN-TST", "Iran", 2004, 2025, 6),
    ("Vietnam MO", "VMO", "Vietnam", 1990, 2025, 5),
    ("Romania NMO", "ROU-NMO", "Romania", 2000, 2025, 5),
    ("Romania TST", "ROU-TST", "Romania", 2000, 2025, 6),
    ("Bulgaria NMO", "BGR-NMO", "Bulgaria", 1990, 2025, 5),
    ("India INMO", "INMO", "India", 1989, 2025, 4),
    ("Japan MO Finals", "JPN-MO", "Japan", 1991, 2025, 5),
    ("Korea MO (final round)", "KOR-MO", "South Korea", 1988, 2025, 5),
    ("Brazil MO (OBM)", "BRA-OBM", "Brazil", 1998, 2025, 5),
    ("Poland MO", "POL-MO", "Poland", 1990, 2025, 5),
    ("Turkey MO", "TUR-MO", "Turkey", 1996, 2025, 5),
    ("Serbia MO", "SRB-MO", "Serbia", 2007, 2025, 5),
]
PAMO_YEARS = [1987, 1989, 1991, 1993, 1994, 1995, 1997, 1998, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007,
              2008, 2009, 2010, 2012, 2013, 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025]


def world_records(_rec):
    out = []
    for comp, short, country, y0, y1, lvl in NATIONALS:
        for y in range(y0, y1 + 1):
            r = _rec(f"OFF-{short}-{y}-PAPER", "mathematics", comp, y, None, "paper", lvl, AOPS_COLLECTIONS, "paper",
                     ["national olympiad", country.lower()], source_id="national-olympiads", title=f"{comp} {y} paper")
            out.append(r)
    for y in PAMO_YEARS:
        for p in range(1, 7):
            out.append(_rec(f"OFF-PAMO-{y}-P{p}", "mathematics", "Pan-African MO", y, None, f"P{p}",
                            4 if p in (1, 4) else 5, PAMO_URL, "proof", ["regional olympiad", "africa"], source_id="pamo"))
    return out


# Earlier editions of the international science olympiads (2000 onward are in official_index.papers).
EARLY_PAPERS = [
    ("IPhO", "physics", "https://www.ipho-new.org/documentations/", ["Experiment"], 1967, {1973, 1978, 1980}),
    ("IChO", "chemistry", "https://www.icho.sk/", ["Theoretical", "Practical"], 1968, {1971}),
    ("IBO", "biology", "https://www.ibo-info.org/", ["Theory", "Practical"], 1990, set()),
]

# Science and informatics olympiads, one record per yearly paper.
# (competition, short id, track, country or region, first, last, level, link, skipped years)
SCIENCE_NATIONALS = [
    ("APhO experiment", "APHO-EXP", "physics", "Asia-Pacific", 2000, 2025, 6,
     "https://physics.bgu.ac.il/~katsye/links2ipho/", {2020}),
    ("Chinese Physics Olympiad (CPhO)", "CPHO", "physics", "China", 1984, 2025, 6,
     "https://en.wikipedia.org/wiki/Chinese_Physics_Olympiad", set()),
    ("All-Russian Physics Olympiad", "RUS-PHO", "physics", "Russia", 1995, 2025, 5, "https://olimpiada.ru/", set()),
    ("Indian National Physics Olympiad (INPhO)", "INPHO", "physics", "India", 2000, 2025, 5,
     "https://olympiads.hbcse.tifr.res.in/", set()),
    ("British Physics Olympiad (BPhO)", "BPHO", "physics", "United Kingdom", 2010, 2025, 4,
     "https://www.bpho.org.uk/", set()),
    ("Online Physics Olympiad (OPhO)", "OPHO", "physics", "International (online)", 2020, 2025, 5,
     "https://opho.physicsbowl.org/", set()),
    ("Chinese Chemistry Olympiad (CChO)", "CCHO", "chemistry", "China", 1987, 2025, 6,
     "https://en.wikipedia.org/wiki/Chinese_Chemistry_Olympiad", set()),
    ("All-Russian Chemistry Olympiad", "RUS-CHO", "chemistry", "Russia", 1995, 2025, 5, "https://olimpiada.ru/", set()),
    ("Indian National Chemistry Olympiad (INChO)", "INCHO", "chemistry", "India", 2000, 2025, 5,
     "https://olympiads.hbcse.tifr.res.in/", set()),
    ("UK Chemistry Olympiad (Round 1)", "UKCHO", "chemistry", "United Kingdom", 2000, 2025, 4,
     "https://edu.rsc.org/", set()),
    ("All-Russian Biology Olympiad", "RUS-BIO", "biology", "Russia", 2000, 2025, 5, "https://olimpiada.ru/", set()),
    ("Indian National Biology Olympiad (INBO)", "INBO", "biology", "India", 2005, 2025, 5,
     "https://olympiads.hbcse.tifr.res.in/", set()),
    ("China NOI", "NOI", "informatics", "China", 1984, 2025, 6, "https://www.noi.cn/", set()),
    ("All-Russian Olympiad in Informatics (ROI)", "ROI", "informatics", "Russia", 2000, 2025, 5,
     "https://olimpiada.ru/", set()),
    ("Indian National Olympiad in Informatics (INOI)", "INOI", "informatics", "India", 2010, 2025, 4,
     "https://www.iarcs.org.in/", set()),
    ("Japan Olympiad in Informatics (JOI Spring Camp)", "JOISC", "informatics", "Japan", 2007, 2025, 6,
     "https://www.ioi-jp.org/", set()),
    ("Canadian Computing Competition (CCC)", "CCC", "informatics", "Canada", 1996, 2026, 3,
     "https://cemc.uwaterloo.ca/", set()),
    ("British Informatics Olympiad (BIO)", "BIO", "informatics", "United Kingdom", 1995, 2026, 4,
     "https://www.olympiad.org.uk/", set()),
    ("CEOI", "CEOI", "informatics", "Central Europe", 1994, 2025, 6,
     "https://en.wikipedia.org/wiki/Central_European_Olympiad_in_Informatics", set()),
    ("Baltic OI (BOI)", "BOI", "informatics", "Baltic region", 1995, 2025, 6,
     "https://en.wikipedia.org/wiki/Baltic_Olympiad_in_Informatics", set()),
    ("APIO", "APIO", "informatics", "Asia-Pacific", 2007, 2025, 6,
     "https://en.wikipedia.org/wiki/Asia-Pacific_Informatics_Olympiad", set()),
    ("EGOI", "EGOI", "informatics", "Europe (girls)", 2021, 2025, 5,
     "https://en.wikipedia.org/wiki/European_Girls%27_Olympiad_in_Informatics", set()),
]


def science_records(_rec):
    out = []
    for comp, track, url, rounds, y0, skip in EARLY_PAPERS:
        for y in range(y0, 2000):
            if y in skip:
                continue
            for r in rounds:
                out.append(_rec(f"OFF-{comp.upper()}-{y}-{r.upper()}", track, comp, y, r, "paper", 6, url, "paper",
                                source_id=comp.lower(), title=f"{comp} {y} {r} paper"))
    for comp, short, track, region, y0, y1, lvl, url, skip in SCIENCE_NATIONALS:
        for y in range(y0, y1 + 1):
            if y in skip:
                continue
            out.append(_rec(f"OFF-{short}-{y}-PAPER", track, comp, y, None, "paper", lvl, url, "paper",
                            ["olympiad", region.lower()], source_id="science-olympiads", title=f"{comp} {y} paper"))
    return out
