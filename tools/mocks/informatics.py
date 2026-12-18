"""Helpers for the output-only informatics mocks (USACO and IOI style).

On the real contests a judge runs your program on hidden tests. Our site is static, so every
test input is printed on the page instead: small tests in full, large tests as a seed for the
generator below, which the student's program expands itself (so a slow program still cannot
finish a large test). The student types each output and earns that test's points.

Each builder computes every answer with its own reference code, checks small tests against a
brute force, and then runs the Python and C++ programs shown in the solution on every test:
a disagreement anywhere fails the build. Set GA_MOCK_FAST=1 to skip running the shown programs.
"""
import os, shutil, subprocess, sys, tempfile, time

MOD, MUL = 2147483647, 48271

def gen(seed):
    """The generator every statement describes: x <- x * 48271 mod 2147483647, return x."""
    assert 0 < seed < MOD
    x = seed
    while True:
        x = x * MUL % MOD
        yield x

GEN_TEXT = ("**Generator.** Large tests give a seed $S > 0$ instead of the data. Start with $x = S$. "
            "Each call to next() sets $x$ to $x \\cdot 48271 \\bmod 2147483647$ and returns the new $x$. "
            "Use 64-bit integers for the product, and call next() exactly in the order the statement says.")

def code_block(text):
    return "```\n" + text.strip("\n") + "\n```"

def weights(total, k):
    base = total // k
    return [base] * (k - 1) + [total - base * (k - 1)]

def output(n, label, topic, statement, tests, total, idea, steps, check, trap, code, points=None):
    """tests: list of (input_text, answer, note). code: list of (lang, src).
    points: optional list of points per test (IOI subtasks); by default the total is split evenly."""
    pts = points or weights(total, len(tests))
    assert len(pts) == len(tests) and sum(pts) == total
    return {"n": n, "label": label, "type": "output", "topic": topic, "statement": statement, "points": total,
            "tests": [{"input": i, "answer": str(a), "points": p, **({"note": note} if note else {})} for (i, a, note), p in zip(tests, pts)],
            "solution": {"idea": idea, "steps": steps, "code": [{"lang": l, "src": s.strip("\n") + "\n"} for l, s in code], "check": check, "trap": trap}}

def run_programs(name, problem):
    """Run the Python and C++ programs shown in the solution on every test; all must print the key."""
    if os.environ.get("GA_MOCK_FAST"):
        return
    tests = problem["tests"]
    d = tempfile.mkdtemp(prefix="ga-mock-")
    try:
        for c in problem["solution"]["code"]:
            lang, src = c["lang"], c["src"]
            if lang == "Python":
                path = os.path.join(d, "sol.py"); open(path, "w").write(src); cmd = [sys.executable, path]
            elif lang == "C++":
                if not shutil.which("g++"):
                    print(f"  {name}: g++ not found, C++ program not checked"); continue
                path = os.path.join(d, "sol.cpp"); open(path, "w").write(src)
                exe = os.path.join(d, "sol"); subprocess.run(["g++", "-O2", "-std=c++17", "-w", "-o", exe, path], check=True)
                cmd = [exe]
            else:
                raise ValueError(lang)
            slow = 0.0
            for k, t in enumerate(tests, 1):
                t0 = time.time()
                r = subprocess.run(cmd, input=t["input"] + "\n", capture_output=True, text=True, timeout=300)
                slow = max(slow, time.time() - t0)
                assert r.returncode == 0, (name, lang, k, r.stderr[-400:])
                assert r.stdout.split() == t["answer"].split(), (name, lang, k, r.stdout[:80], t["answer"])
            print(f"  {name}: {lang} program matches all {len(tests)} tests (slowest {slow:.1f} s)")
    finally:
        shutil.rmtree(d, ignore_errors=True)
