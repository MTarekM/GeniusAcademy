"""Shared helpers for the mock-olympiad builders.

Each builder defines its problems together with a computation that checks the
stated answer, so a typo in an answer key fails the build instead of reaching
students. Run: python3 tools/mocks/build_all.py
"""
import json, math, os
from fractions import Fraction

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
LET = "ABCDE"

def isprime(n):
    if n < 2: return False
    for p in range(2, int(n ** .5) + 1):
        if n % p == 0: return False
    return True

def close(a, b):
    try: return abs(float(a) - float(b)) < 1e-9
    except TypeError: return a == b

def mc(n, topic, statement, choices, values, truth, idea, steps, answer, check, trap):
    """Multiple-choice problem. `values` are the numeric values of the five choices,
    `truth` is the independently computed answer; exactly one value must equal it."""
    hits = [i for i, v in enumerate(values) if close(v, truth)]
    assert len(choices) in (4, 5) and len(values) == len(choices), n
    assert len(hits) == 1, f"problem {n}: truth {truth} matches choices {hits}"
    return {"n": n, "type": "mc", "topic": topic, "statement": statement, "choices": choices, "answer": LET[hits[0]],
            "solution": {"idea": idea, "steps": steps, "answer": f"({LET[hits[0]]}) {answer}", "check": check, "trap": trap}}

def mct(n, topic, statement, choices, correct, idea, steps, answer, check, trap):
    """Multiple-choice problem whose choices are words, not numbers. `correct` is the
    letter of the right choice; the builder must check it with its own code or table."""
    assert len(choices) in (4, 5) and len(set(choices)) == len(choices), n
    i = LET.index(correct); assert i < len(choices), n
    return {"n": n, "type": "mc", "topic": topic, "statement": statement, "choices": choices, "answer": correct,
            "solution": {"idea": idea, "steps": steps, "answer": f"({correct}) {answer}", "check": check, "trap": trap}}

def integer(n, topic, statement, truth, idea, steps, check, trap, stated=None):
    assert isinstance(truth, int) and 0 <= truth <= 999, (n, truth)
    if stated is not None: assert stated == truth, (n, stated, truth)
    return {"n": n, "type": "integer", "topic": topic, "statement": statement, "answer": truth,
            "solution": {"idea": idea, "steps": steps, "answer": str(truth), "check": check, "trap": trap}}

def proof(n, topic, statement, idea, steps, rubric, check=None, trap=None, note=None, max_points=7):
    assert sum(r[0] for r in rubric) == max_points, (n, sum(r[0] for r in rubric))
    d = {"n": n, "type": "proof", "topic": topic, "statement": statement,
         "solution": {"idea": idea, "steps": steps, "check": check, "trap": trap},
         "rubric": [{"points": p, "criterion": c} for p, c in rubric]}
    if note: d["rubric_note"] = note
    return d

def renumber(problems, start=1):
    out = []
    for i, p in enumerate(problems):
        q = json.loads(json.dumps(p)); q["n"] = start + i; out.append(q)
    return out

def save(rel, data):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("wrote", rel, len(data.get("problems", [])), "problems")
