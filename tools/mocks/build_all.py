"""Builds every mock paper (each builder checks its own answers) and the mock index.

Run from anywhere: python3 tools/mocks/build_all.py
"""
import json, os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import save, ROOT

for b in ["amc_mock1.py", "aime_mock1.py", "imo_mock1.py", "amc8_mock1.py", "fma_mock1.py", "reasoning_mock1.py", "usnco_mock1.py", "usabo_mock1.py", "chess_mock1.py", "usamo_mock1.py", "putnam_mock1.py", "egmo_mock1.py", "usaco_bronze_mock1.py", "usaco_silver_mock1.py", "ioi_mock1_day1.py", "ioi_mock1_day2.py", "ipho_mock1.py", "icho_mock1.py", "ibo_mock1.py"]:
    runpy.run_path(os.path.join(HERE, b), run_name="__main__")

AMC_SRC = "Cut-offs are from the MAA results of the fall 2021 to 2025 contests, as listed on the AoPS wiki page 'AMC historical results' (read 15 December 2026). They move every year."

def comp(id, name, subject, level, summary, problems, minutes, answer_type, facts, sittings=1, papers=(), benchmarks=(), source=None):
    c = {"id": id, "name": name, "subject": subject, "level": level, "summary": summary,
         "format": {"problems": problems, "minutes": minutes, "sittings": sittings, "answer_type": answer_type, "facts": facts},
         "benchmarks": [dict(min=m, label=l, note=n) for m, l, n in benchmarks], "papers": []}
    if source: c["benchmark_source"] = source
    for pid, title, file in papers:
        c["papers"].append({"id": pid, "title": title, "file": file})
    return c

C = [
 comp("amc8", "AMC 8", "mathematics", "Middle school", "The first MAA contest: quick problems on arithmetic, counting, geometry and logic for students in grade 8 and below.",
      25, 40, "multiple choice", ["25 multiple-choice questions with five choices each.", "40 minutes.", "1 point per correct answer, no penalty for wrong answers (maximum 25).", "No calculator."],
      papers=[("amc8-mock-1", "AMC 8 Mock 1", "content/mocks/amc/amc8-mock-1.json")],
      benchmarks=[(11, "Around the average", "The average AMC 8 score was between 9.7 and 11.8 from 2022 to 2025."),
                  (19, "Honor Roll level (top 5%)", "The Honor Roll cut-off was between 17 and 19 from 2022 to 2025."),
                  (23, "Distinguished Honor Roll level (top 1%)", "The Distinguished Honor Roll cut-off was between 21 and 23 from 2022 to 2025.")],
      source="Cut-offs are from the MAA results of the 2022 to 2025 AMC 8, as listed on the AoPS wiki page 'AMC historical results' (read 16 December 2026). They move every year."),
 comp("amc10", "AMC 10", "mathematics", "Grade 10 and below", "The MAA contest that opens the road to the AIME and USAJMO: algebra, geometry, counting, probability and number theory without trigonometry or calculus.",
      25, 75, "multiple choice", ["25 multiple-choice questions with five choices each.", "75 minutes.", "6 points for a correct answer, 1.5 for a blank, 0 for a wrong answer (maximum 150).", "No calculator."],
      papers=[("amc10-mock-1", "AMC 10 Mock 1", "content/mocks/amc/amc10-mock-1.json")],
      benchmarks=[(93, "Near the AIME cut-off", "The AMC 10 score needed for the AIME was between 93 and 105 in the fall contests of 2021 to 2025."),
                  (105, "AIME qualifying level", "At or above every AMC 10 AIME cut-off from 2021 to 2025."),
                  (120, "Top 1% range", "The Distinguished Honor Roll (top 1%) cut-off was between 114 and 138 in those years."),
                  (138.5, "Above every recent top-1% cut-off", "Higher than the AMC 10 Distinguished Honor Roll cut-off of every fall contest from 2021 to 2025.")],
      source=AMC_SRC),
 comp("amc12", "AMC 12", "mathematics", "Grade 12 and below", "The senior MAA contest, leading to the AIME and USAMO. Adds trigonometry, logarithms, complex numbers and harder problems.",
      25, 75, "multiple choice", ["25 multiple-choice questions with five choices each.", "75 minutes.", "6 points for a correct answer, 1.5 for a blank, 0 for a wrong answer (maximum 150).", "No calculator."],
      papers=[("amc12-mock-1", "AMC 12 Mock 1", "content/mocks/amc/amc12-mock-1.json")],
      benchmarks=[(76.5, "Near the AIME cut-off", "The AMC 12 score needed for the AIME was between 76.5 and 100.5 in the fall contests of 2021 to 2025."),
                  (100.5, "AIME qualifying level", "At or above every AMC 12 AIME cut-off from 2021 to 2025."),
                  (126, "Top 1% range", "The Distinguished Honor Roll (top 1%) cut-off was between 126 and 150 in those years.")],
      source=AMC_SRC),
 comp("aime", "AIME", "mathematics", "Invitational", "The American Invitational Mathematics Examination, for top AMC scorers: 15 harder problems with whole-number answers.",
      15, 180, "integer 0 to 999", ["15 problems, each with a whole-number answer from 000 to 999.", "3 hours.", "1 point per correct answer, no penalty (maximum 15).", "No calculator.",
                                   "USAMO and USAJMO places use an index: AMC score + 10 × AIME score."],
      papers=[("aime-mock-1", "AIME Mock 1", "content/mocks/amc/aime-mock-1.json")],
      benchmarks=[(4, "Around the typical AIME score", "The median AIME score was between 4 and 6 in every contest from 2019 to 2025."),
                  (7, "Above the typical AIME score", "Higher than every AIME median from 2019 to 2025."),
                  (10, "USAMO and USAJMO range", "With a strong AMC score, an AIME score near 10 often reaches the olympiad index (AMC score + 10 × AIME); recent index cut-offs ran from about 180 to 250.")],
      source="AIME medians and index cut-offs from the AoPS wiki page 'AMC historical results' (read 15 December 2026)."),
 comp("usamo", "USAMO and USAJMO", "mathematics", "National olympiad", "The USA's national olympiads: six proof problems over two days, the final step before the IMO team selection.",
      6, 270, "full proofs", ["6 proof problems over two days, 3 per day.", "4 hours 30 minutes each day.", "Each problem is marked out of 7 (maximum 42)."], sittings=2,
      papers=[("usamo-mock-1", "USAMO Mock 1", "content/mocks/usamo/usamo-mock-1.json")]),
 comp("imo", "IMO", "mathematics", "International olympiad", "The International Mathematical Olympiad: six problems in algebra, combinatorics, geometry and number theory, each needing a full written proof.",
      6, 270, "full proofs", ["6 proof problems over two consecutive days, 3 per day.", "4 hours 30 minutes each day.", "Each problem is marked out of 7 (maximum 42).",
                              "Medals go to about half of the contestants, in the ratio gold : silver : bronze of roughly 1 : 2 : 3."],
      sittings=2, papers=[("imo-mock-1", "IMO Mock 1", "content/mocks/imo/imo-mock-1.json")],
      benchmarks=[(16, "Bronze medal range", "IMO bronze cut-offs were 16 to 19 points in 2023 to 2025."),
                  (22, "Silver medal range", "IMO silver cut-offs were 22 to 28 points in 2023 to 2025."),
                  (29, "Gold medal range", "IMO gold cut-offs were 29 to 35 points in 2023 to 2025.")],
      source="Medal cut-offs: IMO 2025 gold 35, silver 28, bronze 19; IMO 2024 29, 22, 16; IMO 2023 32, 25, 18 (official IMO results). Self-marked mocks are only a rough guide."),
 comp("egmo", "EGMO", "mathematics", "International olympiad", "The European Girls' Mathematical Olympiad, in the IMO format.",
      6, 270, "full proofs", ["6 proof problems over two days, 3 per day.", "4 hours 30 minutes each day.", "Each problem is marked out of 7 (maximum 42)."], sittings=2,
      papers=[("egmo-mock-1", "EGMO Mock 1", "content/mocks/egmo/egmo-mock-1.json")]),
 comp("putnam", "Putnam", "mathematics", "University", "The William Lowell Putnam Competition for undergraduates in the USA and Canada.",
      12, 180, "full proofs", ["12 problems in two sessions (A and B) of 6 problems.", "3 hours per session.", "Each problem is marked out of 10 (maximum 120)."], sittings=2,
      papers=[("putnam-mock-1", "Putnam Mock 1", "content/mocks/putnam/putnam-mock-1.json")]),
 comp("fma", "F=ma", "physics", "National first round", "The first round of the US Physics Team selection: mechanics only.",
      25, 75, "multiple choice", ["25 multiple-choice mechanics questions with five choices each.", "75 minutes.", "1 point per correct answer (maximum 25).", "The top scorers are invited to the USAPhO."],
      papers=[("fma-mock-1", "F=ma Mock 1", "content/mocks/physics/fma-mock-1.json")],
      benchmarks=[(7, "Around the median", "The median F=ma score was 7 in both 2024 and 2025."),
                  (14, "Near the USAPhO cut-off", "The score needed for a USAPhO invitation was 14 in 2024 and 15 in 2025."),
                  (15, "Above the recent USAPhO cut-offs", "At or above the 2024 and 2025 USAPhO cut-offs.")],
      source="From the AAPT's published F=ma results for 2024 and 2025 (read 16 December 2026). Cut-offs move every year."),
 comp("ipho", "IPhO", "physics", "International olympiad", "The International Physics Olympiad: long theory problems and a separate experimental exam.",
      3, 300, "worked solutions", ["Theory: 3 long problems in 5 hours, 30 points.", "Experiment: a separate 5-hour practical exam, 20 points."], sittings=2,
      papers=[("ipho-mock-1-theory", "IPhO Mock 1, Theory", "content/mocks/ipho/ipho-mock-1-theory.json")]),
 comp("usnco", "USNCO Local", "chemistry", "National first round", "The first round of the US National Chemistry Olympiad.",
      60, 110, "multiple choice", ["60 multiple-choice questions with four choices each (A to D).", "110 minutes.", "1 point per correct answer, no penalty for a wrong one (maximum 60).",
                                   "A non-programmable calculator is allowed; a periodic table and constants are provided."],
      papers=[("usnco-mock-1", "USNCO Local Mock 1", "content/mocks/chemistry/usnco-mock-1.json")]),
 comp("icho", "IChO", "chemistry", "International olympiad", "The International Chemistry Olympiad: a theory exam and a practical exam.",
      None, 300, "worked solutions", ["Theory: several multi-part problems in 5 hours.", "Practical: a separate 5-hour laboratory exam."], sittings=2,
      papers=[("icho-mock-1-theory", "IChO Mock 1, Theory", "content/mocks/icho/icho-mock-1-theory.json")]),
 comp("usabo", "USABO Open", "biology", "National first round", "The open round of the USA Biology Olympiad.",
      50, 50, "multiple choice", ["Multiple choice, one answer per question; recent Open Exams have had about 50 questions.", "50 minutes, online, proctored at a school or approved centre.", "No penalty for guessing.",
                                  "The top 10% (US citizens and permanent residents) go on to the Semifinal Exam."],
      papers=[("usabo-mock-1", "USABO Open Mock 1", "content/mocks/biology/usabo-mock-1.json")]),
 comp("ibo", "IBO", "biology", "International olympiad", "The International Biology Olympiad: theory papers and practical tasks.",
      None, 360, "mixed", ["Theory exams with many short items, mostly true/false and data questions.", "Practical exams in separate sessions."], sittings=2,
      papers=[("ibo-mock-1-theory", "IBO Mock 1, Theory A", "content/mocks/ibo/ibo-mock-1-theory.json")]),
 comp("usaco", "USACO", "informatics", "Online contest", "The USA Computing Olympiad: programming problems marked by hidden tests, in Bronze, Silver, Gold and Platinum divisions.",
      3, 240, "programs", ["3 programming problems.", "4 hours (in a window chosen by the student).", "Each problem is worth about 333 points (maximum 1000), from hidden test cases."],
      papers=[("usaco-bronze-mock-1", "USACO Bronze Mock 1", "content/mocks/usaco/usaco-bronze-mock-1.json"),
              ("usaco-silver-mock-1", "USACO Silver Mock 1", "content/mocks/usaco/usaco-silver-mock-1.json")]),
 comp("ioi", "IOI", "informatics", "International olympiad", "The International Olympiad in Informatics: algorithmic tasks with partial-score subtasks.",
      6, 300, "programs", ["3 tasks per day over two days.", "5 hours each day.", "Each task is worth 100 points, split into subtasks (maximum 600)."], sittings=2,
      papers=[("ioi-mock-1-day-1", "IOI Mock 1, Day 1", "content/mocks/ioi/ioi-mock-1-day-1.json"), ("ioi-mock-1-day-2", "IOI Mock 1, Day 2", "content/mocks/ioi/ioi-mock-1-day-2.json")]),
 comp("chess-tactics", "Genius Academy Tactics Olympiad", "chess", "Academy format", "Our own timed chess exam: positions to solve, from mate-in-one to deep combinations.",
      20, 60, "first move", ["20 positions, easiest first: 7 mates in one, 9 mates in two, 4 mates in three.", "60 minutes.", "You enter White's first move. 1 point for a mate in one, 2 for a mate in two, 3 for a mate in three (maximum 37)."],
      papers=[("chess-tactics-mock-1", "Tactics Olympiad Mock 1", "content/mocks/chess/chess-tactics-mock-1.json")]),
 comp("reasoning", "Genius Academy Reasoning Olympiad", "reasoning", "Academy format", "Our own timed puzzle exam: patterns, sequences, spatial and logic puzzles.",
      30, 45, "multiple choice", ["30 puzzles, easiest first.", "45 minutes.", "1 point per correct answer."],
      papers=[("reasoning-mock-1", "Reasoning Olympiad Mock 1", "content/mocks/reasoning/reasoning-mock-1.json")]),
]

index = {"version": 1, "updated": "2026-12-16",
         "notice": "Every mock problem and solution is written by Genius Academy. Formats and cut-offs describe the real competitions; no official paper is copied.",
         "competitions": C}
save("content/mocks/index.v1.json", index)
