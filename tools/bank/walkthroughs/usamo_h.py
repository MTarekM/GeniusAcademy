"""USAMO 1999-2002, selected problems: our own restatements and step-by-step solutions (checked against reference solutions)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1999-P4", "Real numbers a_1, ..., a_n (n > 3) have sum at least n and sum of squares at least n^2. Prove the largest is at least 2.",
  "Proof: if all were below 2 the sum of squares would be too small",
  "Write a_i = 2 - b_i with every b_i > 0 and bound the squares.",
  ["Suppose every a_i < 2 and put b_i = 2 - a_i > 0. The sum condition says t = b_1 + ... + b_n <= n.", "The sum of squares is 4n - 4t + (b_1^2 + ... + b_n^2), and since all b_i > 0 and n > 1, the sum of b_i^2 is strictly less than t^2. So it is less than 4n - 4t + t^2.", "4n - 4t + t^2 is a convex function of t, so on 0 < t <= n it stays at most the larger end value, max(4n, n^2) = n^2 (as n >= 4). So the sum of squares is below n^2, a contradiction."],
  "a = (2 - n, 2, 2, ..., 2) gives sum n and sum of squares n^2 exactly, with largest value 2: the bound is sharp.",
  "Forgetting that n > 3 is needed for 4n <= n^2.")

q(A + "2000-P1", "Call f very convex if (f(x) + f(y))/2 >= f((x + y)/2) + |x - y| for all real x, y. Prove no very convex function exists.",
  "Proof: the constant in front of |x - y| can be doubled again and again",
  "Apply the inequality to the quarter points and add.",
  ["Suppose (f(x) + f(y))/2 - f(m) >= c|x - y| for all x, y, where m is the midpoint. Let q_1, q_2 be the quarter points.", "Using the inequality on (x, m), (m, y) and (q_1, q_2) and adding gives f(x) + f(y) >= 2f(m) + 4c|x - y|, i.e. the same inequality with 2c in place of c.", "Starting from c = 1, the gap (f(x) + f(y))/2 - f(m) for fixed x not equal to y is at least 2^k |x - y| for every k, which is impossible for a finite number."],
  "For x = 0, y = 1 the gap would have to exceed 1, 2, 4, 8, ...",
  "Trying a specific function like x^2 and concluding from one example.")

q(A + "2002-P4", "Find all f from the reals to the reals with f(x^2 - y^2) = x f(x) - y f(y) for all x, y.",
  "f(x) = kx for a constant k",
  "Get f(x^2) = x f(x), show f is odd and additive, then use (x + 1)^2.",
  ["x = y gives f(0) = 0; y = 0 gives f(x^2) = x f(x). Replacing x by -x shows -x f(-x) = x f(x), so f is odd.", "Then f(a - b) = f(a) - f(b) for a, b >= 0 (a = x^2, b = y^2), and with oddness f(u + v) = f(u) + f(v) for all reals.", "Expand f((x + 1)^2) = (x + 1)f(x + 1) using additivity: x f(x) + 2f(x) + f(1) = x f(x) + f(x) + x f(1) + f(1), so f(x) = x f(1)."],
  "f(x) = 3x: left side 3x^2 - 3y^2, right side 3x^2 - 3y^2.",
  "Assuming continuity, which the problem does not give and the proof does not need.")
