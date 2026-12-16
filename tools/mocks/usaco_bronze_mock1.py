"""USACO Bronze Mock 1: three original output-only problems (see informatics.py)."""
import random
from common import save
from informatics import gen, GEN_TEXT, code_block, output, run_programs

R = random.Random(20261216)

# ---------- Problem 1: lamps toggled over ranges (difference array) ----------
def lamps_data(n, m, s, passes=None):
    if s == 0: return passes
    g, out = gen(s), []
    for _ in range(m):
        a = next(g) % n + 1; b = next(g) % n + 1
        out.append((min(a, b), max(a, b)))
    return out

def lamps_fast(n, passes):
    d = [0] * (n + 2)
    for l, r in passes: d[l] += 1; d[r + 1] -= 1
    on = c = 0
    for i in range(1, n + 1): c += d[i]; on += c & 1
    return on

def lamps_brute(n, passes):
    st = [0] * (n + 1)
    for l, r in passes:
        for i in range(l, r + 1): st[i] ^= 1
    return sum(st)

def lamps_test(n, m, s, passes=None, note=None):
    ps = lamps_data(n, m, s, passes)
    assert len(ps) == m and all(1 <= l <= r <= n for l, r in ps)
    ans = lamps_fast(n, ps)
    if n * m <= 5 * 10 ** 6: assert lamps_brute(n, ps) == ans
    text = f"{n} {m} {s}" + ("".join(f"\n{l} {r}" for l, r in ps) if s == 0 else "")
    return text, ans, note

S1 = [(1, 3), (2, 5), (3, 3)]
assert lamps_fast(5, S1) == 4
G1 = lamps_data(6, 4, 7)
G1ans = lamps_fast(6, G1)
p1_tests = [
    lamps_test(5, 3, 0, S1, "sample 1"),
    lamps_test(8, 6, 0, [tuple(sorted((R.randint(1, 8), R.randint(1, 8)))) for _ in range(6)]),
    lamps_test(10, 7, 0, [(1, 10), (1, 10), (4, 4), (10, 10), (1, 1), (2, 9), (5, 6)]),
    lamps_test(6, 4, 7, note="sample 2"),
    lamps_test(1000, 1000, 424242),
    lamps_test(5000, 4000, 98765),
    lamps_test(100000, 100000, 31337),
    lamps_test(1000000, 1000000, 2026),
    lamps_test(1, 999999, 5551212, note="one lamp"),
    lamps_test(1000000, 999983, 1234567),
]
P1_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m, s = int(data[0]), int(data[1]), int(data[2])
    d = [0] * (n + 2)          # difference array: d[l] += 1, d[r + 1] -= 1
    x = s
    for i in range(m):
        if s == 0:
            l, r = int(data[3 + 2 * i]), int(data[4 + 2 * i])
        else:
            x = x * 48271 % 2147483647
            a = x % n + 1
            x = x * 48271 % 2147483647
            b = x % n + 1
            l, r = min(a, b), max(a, b)
        d[l] += 1
        d[r + 1] -= 1
    on = presses = 0
    for i in range(1, n + 1):
        presses += d[i]        # how many passes cover lamp i
        on += presses & 1      # odd number of presses: the lamp is on
    print(on)

main()
'''
P1_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, m, s;
    scanf("%lld %lld %lld", &n, &m, &s);
    vector<int> d(n + 2, 0);          // difference array
    long long x = s;
    for (long long i = 0; i < m; i++) {
        long long l, r;
        if (s == 0) {
            scanf("%lld %lld", &l, &r);
        } else {
            x = x * 48271 % 2147483647;
            long long a = x % n + 1;
            x = x * 48271 % 2147483647;
            long long b = x % n + 1;
            l = min(a, b);
            r = max(a, b);
        }
        d[l]++;
        d[r + 1]--;
    }
    long long on = 0, presses = 0;
    for (long long i = 1; i <= n; i++) {
        presses += d[i];
        on += presses & 1;
    }
    printf("%lld\n", on);
}
'''
p1 = output(1, None, "Difference arrays",
    "A corridor has $n$ lamps, numbered 1 to $n$, and all of them start off. A caretaker walks the corridor $m$ times. "
    "On each walk the switch of every lamp from $l$ to $r$ (inclusive) is pressed once: a lamp that was off turns on, and a lamp that was on turns off. "
    "How many lamps are on after all $m$ walks?\n\n"
    "**Input.** The first line holds $n$, $m$ and $S$. If $S = 0$, each of the next $m$ lines holds one walk, $l$ and $r$, with $1 \\le l \\le r \\le n$. "
    "If $S > 0$, the walks are generated: for each walk in turn, let $a = \\text{next()} \\bmod n + 1$, then $b = \\text{next()} \\bmod n + 1$, and set $l = \\min(a, b)$, $r = \\max(a, b)$.\n\n"
    "**Output.** One number: how many lamps are on at the end.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $1 \\le m \\le 10^6$, $0 \\le S < 2147483647$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("5 3 0\n1 3\n2 5\n3 3") + "\n\n"
    "Output: 4. Lamps 1 to 5 are pressed 1, 2, 3, 1 and 1 times, so lamps 1, 3, 4 and 5 are on.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("6 4 7") + "\n\n"
    f"The four walks are " + ", ".join(f"({l}, {r})" for l, r in G1) + f". Output: {G1ans}.",
    p1_tests, 333,
    "A lamp ends up on exactly when it was pressed an odd number of times. Count the presses on every lamp at once with a difference array: add 1 at $l$ and subtract 1 at $r + 1$ for each walk, then a running total gives each lamp's count. That is $O(n + m)$ work instead of $O(nm)$.",
    ["Pressing a switch twice changes nothing, so only whether a lamp's press count is odd or even matters.",
     "Keep an array $d$ of size $n + 2$, all zero. For a walk from $l$ to $r$, do $d[l] \\mathrel{+}= 1$ and $d[r+1] \\mathrel{-}= 1$.",
     "The running total $c_i = d[1] + d[2] + \\cdots + d[i]$ counts the walks covering lamp $i$: a walk adds 1 to every running total from $l$ on, and the $-1$ at $r + 1$ cancels it after $r$.",
     "Count the lamps with an odd $c_i$. Generating the walks takes $2m$ calls to next(), so the whole program runs in $O(n + m)$: well under a second in C++ for the largest tests."],
    "Sample 2 by hand: the walks press lamps 1 to 6 " + ", ".join(str(sum(l <= i <= r for l, r in G1)) for i in range(1, 7)) + f" times, and {G1ans} of those counts are odd. "
    "Test 9 has a single lamp, so every walk presses it: $999999$ presses is odd, and the answer is 1.",
    "Flipping every lamp of every walk is $O(nm)$, about $10^{12}$ steps on the largest tests, so it never finishes. "
    "Also call next() twice for every walk, $a$ first and then $b$, even when they come out equal; otherwise your walks drift away from ours. "
    "Make the array $n + 2$ long, because $r + 1$ can be $n + 1$.",
    [("Python", P1_PY), ("C++", P1_CPP)])

# ---------- Problem 2: pairs with a sum divisible by K (remainder counting) ----------
def pairs_data(n, s, a=None):
    if s == 0: return a
    g = gen(s)
    return [next(g) % 1000000000 + 1 for _ in range(n)]

def pairs_fast(k, a):
    cnt, tot = [0] * k, 0
    for v in a:
        r = v % k; tot += cnt[(k - r) % k]; cnt[r] += 1
    return tot

def pairs_brute(k, a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if (a[i] + a[j]) % k == 0)

def pairs_test(n, k, s, a=None, note=None):
    xs = pairs_data(n, s, a); assert len(xs) == n and all(1 <= v <= 10 ** 9 for v in xs)
    ans = pairs_fast(k, xs)
    if n <= 3000: assert pairs_brute(k, xs) == ans
    return f"{n} {k} {s}" + ("\n" + " ".join(map(str, xs)) if s == 0 else ""), ans, note

S2 = [1, 3, 2, 6, 4, 5]
assert pairs_fast(4, S2) == 3
G2 = pairs_data(5, 11); G2ans = pairs_fast(3, G2)
p2_tests = [
    pairs_test(6, 4, 0, S2, "sample 1"),
    pairs_test(10, 3, 0, [R.randint(1, 50) for _ in range(10)]),
    pairs_test(8, 5, 0, [5 * R.randint(1, 40) for _ in range(8)]),
    pairs_test(5, 3, 11, note="sample 2"),
    pairs_test(2000, 10, 777),
    pairs_test(3000, 2, 8128),
    pairs_test(100000, 1000, 4096),
    pairs_test(1000000, 1, 1999, note="K = 1"),
    pairs_test(1000000, 999983, 271828),
    pairs_test(1000000, 1000000, 314159),
]
P2_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, k, s = int(data[0]), int(data[1]), int(data[2])
    if s == 0:
        a = [int(v) for v in data[3:3 + n]]
    else:
        a, x = [], s
        for _ in range(n):
            x = x * 48271 % 2147483647
            a.append(x % 1000000000 + 1)
    cnt = [0] * k              # cnt[r] = earlier weights with remainder r
    pairs = 0
    for v in a:
        r = v % k
        pairs += cnt[(k - r) % k]   # earlier weights that complete v to a multiple of k
        cnt[r] += 1
    print(pairs)

main()
'''
P2_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, s;
    scanf("%lld %lld %lld", &n, &k, &s);
    vector<long long> cnt(k, 0);
    long long x = s, pairs = 0;
    for (long long i = 0; i < n; i++) {
        long long v;
        if (s == 0) {
            scanf("%lld", &v);
        } else {
            x = x * 48271 % 2147483647;
            v = x % 1000000000 + 1;
        }
        long long r = v % k;
        pairs += cnt[(k - r) % k];
        cnt[r]++;
    }
    printf("%lld\n", pairs);
}
'''
p2 = output(2, None, "Counting with remainders",
    "A courier has $n$ parcels with weights $a_1, a_2, \\ldots, a_n$, and a crate that is only balanced when it holds a total weight that is a multiple of $K$. "
    "A pair of different parcels $i < j$ is *good* if $a_i + a_j$ is divisible by $K$. How many good pairs are there?\n\n"
    "**Input.** The first line holds $n$, $K$ and $S$. If $S = 0$, the second line holds $a_1, \\ldots, a_n$. "
    "If $S > 0$, the weights are generated in order: $a_i = \\text{next()} \\bmod 10^9 + 1$ for $i = 1, 2, \\ldots, n$.\n\n"
    "**Output.** One number: the number of good pairs.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $1 \\le K \\le 10^6$, $1 \\le a_i \\le 10^9$, $0 \\le S < 2147483647$. The answer can be larger than $2^{31}$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("6 4 0\n1 3 2 6 4 5") + "\n\n"
    "Output: 3. The good pairs have weights 1 + 3, 2 + 6 and 3 + 5.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("5 3 11") + "\n\n"
    "The weights are " + ", ".join(map(str, G2)) + f". Output: {G2ans}.",
    p2_tests, 333,
    "Whether $a_i + a_j$ is a multiple of $K$ depends only on the remainders of $a_i$ and $a_j$ when divided by $K$. Go through the weights once, keeping a count of how many earlier weights have each remainder: a new weight with remainder $r$ makes a good pair with every earlier weight whose remainder is $(K - r) \\bmod K$.",
    ["$a_i + a_j$ is divisible by $K$ exactly when $(a_i \\bmod K) + (a_j \\bmod K)$ is $0$ or $K$.",
     "So a weight with remainder $r$ pairs with remainder $K - r$, except that remainder 0 pairs with remainder 0. Writing the partner as $(K - r) \\bmod K$ covers both cases.",
     "Read the weights in order. For each one, add the count of earlier weights with the partner remainder to the answer, then add this weight to its own count. Each pair $i < j$ is counted exactly once, when $j$ is read.",
     "That is $O(n + K)$ time and $O(K)$ memory. With $n = 10^6$ the answer can reach about $5 \\times 10^{11}$, so it needs a 64-bit integer."],
    "Test 8 has $K = 1$, so every pair is good: the answer is $\\binom{10^6}{2} = 499999500000$. Sample 1 by remainders mod 4: 1, 3, 2, 2, 0, 1. Remainder 1 pairs with 3 (two pairs), and the two 2s pair with each other (one pair), so 3.",
    "Comparing every pair is $O(n^2)$, about $5 \\times 10^{11}$ steps for the large tests. "
    "A 32-bit counter overflows on tests 8 to 10. Indexing the count array with $K - r$ when $r = 0$ reads past its end: use $(K - r) \\bmod K$. "
    "Counting pairs in both orders gives twice the answer.",
    [("Python", P2_PY), ("C++", P2_CPP)])

# ---------- Problem 3: longest run of ones with at most one fix (sliding window) ----------
def row_data(n, pc, s, row=None):
    if s == 0: return row
    g = gen(s)
    return "".join("1" if next(g) % 100 < pc else "0" for _ in range(n))

def row_fast(row):
    best = left = zeros = 0
    for right, ch in enumerate(row):
        if ch == "0": zeros += 1
        while zeros > 1:
            if row[left] == "0": zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best

def row_brute(row):
    cands = [row] + [row[:i] + "1" + row[i + 1:] for i, ch in enumerate(row) if ch == "0"]
    return max(max(len(x) for x in c.split("0")) for c in cands)

def row_test(n, pc, s, row=None, note=None):
    r = row_data(n, pc, s, row); assert len(r) == n and set(r) <= {"0", "1"}
    ans = row_fast(r)
    if n <= 3000: assert row_brute(r) == ans
    return f"{n} {pc if s else 0} {s}" + (f"\n{r}" if s == 0 else ""), ans, note

assert row_fast("1101110111") == 7
G3 = row_data(20, 70, 5); G3ans = row_fast(G3)
p3_tests = [
    row_test(10, 0, 0, "1101110111", "sample 1"),
    row_test(12, 0, 0, "1" * 12, "nothing broken"),
    row_test(7, 0, 0, "0" * 7, "everything broken"),
    row_test(40, 0, 0, "".join(R.choice("0111") for _ in range(40))),
    row_test(20, 70, 5, note="sample 2"),
    row_test(3000, 80, 60606),
    row_test(100000, 90, 99991),
    row_test(1000000, 95, 4444),
    row_test(1000000, 99, 7777777),
    row_test(1000000, 50, 13),
]
P3_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, p, s = int(data[0]), int(data[1]), int(data[2])
    if s == 0:
        row = data[3].decode()
    else:
        bits, x = [], s
        for _ in range(n):
            x = x * 48271 % 2147483647
            bits.append("1" if x % 100 < p else "0")
        row = "".join(bits)
    best = left = zeros = 0
    for right in range(n):             # window row[left..right] holds at most one 0
        if row[right] == "0":
            zeros += 1
        while zeros > 1:
            if row[left] == "0":
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    print(best)

main()
'''
P3_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, p, s;
    scanf("%lld %lld %lld", &n, &p, &s);
    string row;
    if (s == 0) {
        static char buf[1000005];
        scanf("%s", buf);
        row = buf;
    } else {
        row.resize(n);
        long long x = s;
        for (long long i = 0; i < n; i++) {
            x = x * 48271 % 2147483647;
            row[i] = (x % 100 < p) ? '1' : '0';
        }
    }
    long long best = 0, left = 0, zeros = 0;
    for (long long right = 0; right < n; right++) {
        if (row[right] == '0') zeros++;
        while (zeros > 1) {
            if (row[left] == '0') zeros--;
            left++;
        }
        best = max(best, right - left + 1);
    }
    printf("%lld\n", best);
}
'''
p3 = output(3, None, "Sliding window",
    "A shelf has $n$ reading lamps in a row. Each lamp works (written 1) or is broken (written 0). "
    "You may replace at most one broken lamp with a working one. What is the longest block of consecutive working lamps you can end up with?\n\n"
    "**Input.** The first line holds $n$, $P$ and $S$. If $S = 0$, then $P = 0$ and the second line is a string of $n$ characters, each 0 or 1. "
    "If $S > 0$, the lamps are generated in order: lamp $i$ works when $\\text{next()} \\bmod 100 < P$, and is broken otherwise.\n\n"
    "**Output.** One number: the longest block of working lamps after at most one replacement.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $1 \\le P \\le 99$ when $S > 0$, $0 \\le S < 2147483647$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("10 0 0\n1101110111") + "\n\n"
    "Output: 7. Replacing the broken lamp at position 7 gives 1101111111, with seven working lamps in a row.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("20 70 5") + "\n\n"
    f"The lamps are {G3}. Output: {G3ans}.",
    p3_tests, 334,
    "After the replacement, the best block is a stretch of the original row that contains at most one broken lamp. So the answer is the longest window with at most one 0, which a sliding window finds in one pass.",
    ["Any block of working lamps in the final row was, in the original row, a stretch with at most one 0 (the one we replaced). Conversely, any stretch with at most one 0 becomes all working after replacing that 0.",
     "So find the longest stretch with at most one 0. Move a right end along the row and keep the left end as far left as allowed.",
     "When the window gets a second 0, move the left end past the first 0 in the window. Each end moves only forward, so the whole scan is $O(n)$.",
     "Record the window length after each step; the largest one is the answer."],
    f"Sample 2: in {G3} the longest stretch with at most one 0 has length {G3ans}. "
    "Test 2 has no broken lamp, so the answer is $n = 12$ (no replacement is needed). Test 3 has only broken lamps, so the answer is 1.",
    "Trying every broken lamp and rescanning the row is $O(n^2)$, far too slow when $n = 10^6$. "
    "Do not answer $n + 1$ when nothing is broken: you may make no replacement, but you cannot add a lamp. "
    "In the generated tests a lamp works when the remainder is *less than* $P$, not at most $P$.",
    [("Python", P3_PY), ("C++", P3_CPP)])

problems = [p1, p2, p3]
for q in problems: run_programs(f"USACO Bronze #{q['n']}", q)

save("content/mocks/usaco/usaco-bronze-mock-1.json", {
    "id": "usaco-bronze-mock-1", "competition": "usaco", "title": "USACO Bronze Mock 1",
    "description": "Three original Bronze-level problems in the USACO format: 4 hours, 1000 points, ten tests per problem. Every test input is on the page, so you run your own program and type its output.",
    "minutes": 240,
    "instructions": [
        "3 problems, 4 hours, 1000 points in all (333 or 334 per problem, about 33 per test).",
        "On the real contest you submit code and a hidden judge runs it. Here each problem shows its 10 test inputs: run your own program on each one and type what it prints. Each correct output earns that test's points.",
        "Small tests give the data in full. Large tests give only a seed, and your program builds the data with the generator in the statement, so a slow program will not finish them. Aim for every test to run in a few seconds.",
        "Use any programming language and your own editor. Work alone, without AI tools or anyone else's code.",
        "After you finish, every problem shows its key idea and a full program in Python and in C++.",
    ],
    "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
    "problems": problems})
