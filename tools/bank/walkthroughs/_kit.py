"""Helper for writing walkthroughs in the student-friendly layout.

Each entry has: our own restatement, the five choices (multiple choice only),
the key idea in plain words, steps that each say what we do and why,
a quick check of the answer, and the trap students most often fall into.
"""


def kit(W, P):
    def q(rid, problem, answer, idea, steps, check, trap, choices=None):
        P[rid] = problem
        W[rid] = {"answer": answer, "idea": idea, "steps": list(steps), "check": check, "trap": trap}
        if choices:
            W[rid]["choices"] = list(choices)
    return q
