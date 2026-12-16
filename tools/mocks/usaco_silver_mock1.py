"""USACO Silver Mock 1: three original output-only problems (see informatics.py)."""
import random
from collections import deque
from common import save
from informatics import gen, GEN_TEXT, code_block, output, run_programs

R = random.Random(16122026)

def weights_data(n, s, a=None):
    if s == 0: return a
    g = gen(s)
    return [next(g) % 1000000000 + 1 for _ in range(n)]

# ---------- Problem 1: stretches with a total divisible by K (prefix sums) ----------
def stretch_fast(k, a):
    cnt = [0] * k; cnt[0] = 1; p = tot = 0
    for v in a:
        p = (p + v) % k; tot += cnt[p]; cnt[p] += 1
    return tot

def stretch_brute(k, a):
    pre = [0]
    for v in a: pre.append(pre[-1] + v)
    n = len(a)
    return sum(1 for l in range(n) for r in range(l + 1, n + 1) if (pre[r] - pre[l]) % k == 0)

def stretch_test(n, k, s, a=None, note=None):
    xs = weights_data(n, s, a); assert len(xs) == n and all(1 <= v <= 10 ** 9 for v in xs)
    ans = stretch_fast(k, xs)
    if n <= 3000: assert stretch_brute(k, xs) == ans
    return f"{n} {k} {s}" + ("\n" + " ".join(map(str, xs)) if s == 0 else ""), ans, note

S1 = [4, 1, 3, 2, 5, 1]
assert stretch_fast(5, S1) == stretch_brute(5, S1)
S1ans = stretch_fast(5, S1)
G1 = weights_data(5, 23); G1ans = stretch_fast(4, G1)
p1_tests = [
    stretch_test(6, 5, 0, S1, "sample 1"),
    stretch_test(10, 3, 0, [R.randint(1, 30) for _ in range(10)]),
    stretch_test(8, 7, 0, [7 * R.randint(1, 20) for _ in range(8)], "all multiples of K"),
    stretch_test(5, 4, 23, note="sample 2"),
    stretch_test(2000, 7, 1001),
    stretch_test(3000, 2, 65537),
    stretch_test(100000, 97, 8675309),
    stretch_test(1000000, 1, 42, note="K = 1"),
    stretch_test(1000000, 1000000, 600613),
    stretch_test(1000000, 999983, 1618033),
]
S1_STRETCHES = [(l + 1, r) for l in range(6) for r in range(l + 1, 7) if sum(S1[l:r]) % 5 == 0]
P1_PY = r'''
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
    cnt = [0] * k
    cnt[0] = 1                 # the empty prefix: P_0 = 0
    p = total = 0
    for v in a:
        p = (p + v) % k        # P_r mod k, kept small so it never overflows
        total += cnt[p]        # every earlier prefix with the same remainder
        cnt[p] += 1
    print(total)

main()
'''
P1_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, s;
    scanf("%lld %lld %lld", &n, &k, &s);
    vector<long long> cnt(k, 0);
    cnt[0] = 1;                       // the empty prefix
    long long x = s, p = 0, total = 0;
    for (long long i = 0; i < n; i++) {
        long long v;
        if (s == 0) {
            scanf("%lld", &v);
        } else {
            x = x * 48271 % 2147483647;
            v = x % 1000000000 + 1;
        }
        p = (p + v) % k;
        total += cnt[p];
        cnt[p]++;
    }
    printf("%lld\n", total);
}
'''
p1 = output(1, None, "Prefix sums",
    "A weather station logs the rainfall on $n$ days in a row: $a_1, a_2, \\ldots, a_n$ millimetres. "
    "A *stretch* is a run of consecutive days $l, l+1, \\ldots, r$ with $1 \\le l \\le r \\le n$. "
    "How many stretches have a total rainfall that is a multiple of $K$?\n\n"
    "**Input.** The first line holds $n$, $K$ and $S$. If $S = 0$, the second line holds $a_1, \\ldots, a_n$. "
    "If $S > 0$, the values are generated in order: $a_i = \\text{next()} \\bmod 10^9 + 1$.\n\n"
    "**Output.** One number: the number of stretches whose total is divisible by $K$.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $1 \\le K \\le 10^6$, $1 \\le a_i \\le 10^9$, $0 \\le S < 2147483647$. The answer can be larger than $2^{31}$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("6 5 0\n" + " ".join(map(str, S1))) + "\n\n"
    f"Output: {S1ans}. The stretches are days " + ", ".join(f"{l} to {r}" if l != r else f"day {l} alone" for l, r in S1_STRETCHES) + ".\n\n"
    "**Sample 2.** Input:\n\n" + code_block("5 4 23") + "\n\n"
    "The rainfall values are " + ", ".join(map(str, G1)) + f". Output: {G1ans}.",
    p1_tests, 333,
    "Let $P_0 = 0$ and $P_r = a_1 + \\cdots + a_r$. The stretch from $l$ to $r$ has total $P_r - P_{l-1}$, which is a multiple of $K$ exactly when $P_r$ and $P_{l-1}$ leave the same remainder mod $K$. So count pairs of equal remainders among $P_0, P_1, \\ldots, P_n$.",
    ["Every stretch is the difference of two prefix sums: days $l$ to $r$ total $P_r - P_{l-1}$, with $0 \\le l - 1 < r \\le n$.",
     "$K$ divides $P_r - P_{l-1}$ exactly when $P_r \\bmod K = P_{l-1} \\bmod K$. So the answer is the number of pairs $i < j$ in $0..n$ with equal remainders of $P_i$ and $P_j$.",
     "Scan the days once, keeping the current remainder $p = P_r \\bmod K$ and a count of how many earlier prefixes had each remainder. Add that count for $p$ to the answer, then increase it. Start with the count for remainder 0 at 1, for $P_0$.",
     "This is $O(n + K)$. Only remainders are stored, so nothing overflows; the answer itself can reach about $5 \\times 10^{11}$ and needs 64 bits."],
    f"Sample 1: the prefix remainders mod 5 are " + ", ".join(str(sum(S1[:r]) % 5) for r in range(7)) + f". Equal pairs among them give {S1ans}, matching the list of stretches. "
    "Test 8 has $K = 1$, so every stretch counts: $\\frac{n(n+1)}{2} = 500000500000$.",
    "Forgetting $P_0$ misses every stretch that starts on day 1. Adding up each stretch separately is $O(n^2)$ or worse. "
    "Raw prefix sums reach $10^{15}$, which overflows 32-bit integers; keeping only the remainder avoids that. And the count of stretches itself needs 64 bits.",
    [("Python", P1_PY), ("C++", P1_CPP)])

# ---------- Problem 2: pairs inside connected components (union-find) ----------
def edges_data(n, m, s, edges=None):
    if s == 0: return edges
    g, out = gen(s), []
    for _ in range(m):
        u = next(g) % n + 1; v = next(g) % n + 1; out.append((u, v))
    return out

def comp_sizes_bfs(n, edges):
    adj = [[] for _ in range(n + 1)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    seen = [False] * (n + 1); sizes = []
    for st in range(1, n + 1):
        if seen[st]: continue
        seen[st] = True; q = deque([st]); c = 0
        while q:
            x = q.popleft(); c += 1
            for y in adj[x]:
                if not seen[y]: seen[y] = True; q.append(y)
        sizes.append(c)
    return sizes

def groups_fast(n, edges):
    parent = list(range(n + 1)); size = [1] * (n + 1)
    def find(v):
        root = v
        while parent[root] != root: root = parent[root]
        while parent[v] != root: parent[v], v = root, parent[v]
        return root
    for u, v in edges:
        a, b = find(u), find(v)
        if a != b:
            if size[a] < size[b]: a, b = b, a
            parent[b] = a; size[a] += size[b]
    return sum(size[r] * (size[r] - 1) // 2 for r in range(1, n + 1) if parent[r] == r)

def groups_brute(n, edges):
    # independent check: reachability by repeated relaxation of component labels
    lab = list(range(n + 1)); changed = True
    while changed:
        changed = False
        for u, v in edges:
            m = min(lab[u], lab[v])
            if lab[u] != m or lab[v] != m: lab[u] = lab[v] = m; changed = True
    from collections import Counter
    return sum(c * (c - 1) // 2 for c in Counter(lab[1:]).values())

def groups_test(n, m, s, edges=None, note=None):
    es = edges_data(n, m, s, edges); assert len(es) == m and all(1 <= u <= n and 1 <= v <= n for u, v in es)
    ans = groups_fast(n, es)
    assert sum(c * (c - 1) // 2 for c in comp_sizes_bfs(n, es)) == ans if n <= 200000 else True
    if n <= 3000: assert groups_brute(n, es) == ans
    return f"{n} {m} {s}" + ("".join(f"\n{u} {v}" for u, v in es) if s == 0 else ""), ans, note

SG = [(1, 2), (2, 3), (4, 5), (6, 6), (5, 4)]
assert groups_fast(7, SG) == 4
G2 = edges_data(8, 5, 99); G2ans = groups_fast(8, G2); G2sizes = sorted(comp_sizes_bfs(8, G2), reverse=True)
p2_tests = [
    groups_test(7, 5, 0, SG, "sample 1"),
    groups_test(10, 8, 0, [(R.randint(1, 10), R.randint(1, 10)) for _ in range(8)]),
    groups_test(12, 11, 0, [(i, i + 1) for i in range(1, 12)], "one long chain"),
    groups_test(8, 5, 99, note="sample 2"),
    groups_test(2000, 1000, 2718),
    groups_test(3000, 3000, 1414),
    groups_test(100000, 50000, 1729),
    groups_test(1000000, 1000000, 6174),
    groups_test(1000000, 400000, 8128128),
    groups_test(1000000, 500000, 196),
]
P2_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m, s = int(data[0]), int(data[1]), int(data[2])
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(v):                       # loop, not recursion: chains can be very long
        root = v
        while parent[root] != root:
            root = parent[root]
        while parent[v] != root:       # path compression
            parent[v], v = root, parent[v]
        return root

    x = s
    for i in range(m):
        if s == 0:
            u, v = int(data[3 + 2 * i]), int(data[4 + 2 * i])
        else:
            x = x * 48271 % 2147483647
            u = x % n + 1
            x = x * 48271 % 2147483647
            v = x % n + 1
        a, b = find(u), find(v)
        if a != b:                     # union by size
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
    print(sum(size[r] * (size[r] - 1) // 2 for r in range(1, n + 1) if parent[r] == r))

main()
'''
P2_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

vector<int> parent_, sz;

int find_root(int v) {                // iterative, with path compression
    int root = v;
    while (parent_[root] != root) root = parent_[root];
    while (parent_[v] != root) {
        int next_v = parent_[v];
        parent_[v] = root;
        v = next_v;
    }
    return root;
}

int main() {
    long long n, m, s;
    scanf("%lld %lld %lld", &n, &m, &s);
    parent_.resize(n + 1);
    sz.assign(n + 1, 1);
    for (int i = 0; i <= n; i++) parent_[i] = i;
    long long x = s;
    for (long long i = 0; i < m; i++) {
        long long u, v;
        if (s == 0) {
            scanf("%lld %lld", &u, &v);
        } else {
            x = x * 48271 % 2147483647;
            u = x % n + 1;
            x = x * 48271 % 2147483647;
            v = x % n + 1;
        }
        int a = find_root(u), b = find_root(v);
        if (a != b) {
            if (sz[a] < sz[b]) swap(a, b);
            parent_[b] = a;
            sz[a] += sz[b];
        }
    }
    long long pairs = 0;
    for (int r = 1; r <= n; r++)
        if (parent_[r] == r) pairs += (long long)sz[r] * (sz[r] - 1) / 2;
    printf("%lld\n", pairs);
}
'''
p2 = output(2, None, "Connected components",
    "A school has $n$ students, numbered 1 to $n$, and $m$ friendships. A friendship joins two students both ways. "
    "Two students are in the same *study group* if you can get from one to the other through a chain of friendships. "
    "How many unordered pairs of different students are in the same study group?\n\n"
    "**Input.** The first line holds $n$, $m$ and $S$. If $S = 0$, each of the next $m$ lines holds a friendship $u$ $v$. "
    "If $S > 0$, the friendships are generated: for each one in turn, $u = \\text{next()} \\bmod n + 1$, then $v = \\text{next()} \\bmod n + 1$. "
    "A friendship may join a student to themself or repeat an earlier one; that changes nothing.\n\n"
    "**Output.** One number: the number of pairs of students in the same study group.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $1 \\le m \\le 10^6$, $0 \\le S < 2147483647$. The answer can be larger than $2^{31}$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("7 5 0\n" + "\n".join(f"{u} {v}" for u, v in SG)) + "\n\n"
    "Output: 4. The groups are {1, 2, 3}, {4, 5}, {6} and {7}, giving $3 + 1 + 0 + 0 = 4$ pairs.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("8 5 99") + "\n\n"
    "The friendships are " + ", ".join(f"{u}–{v}" for u, v in G2) + ". The group sizes are " + ", ".join(map(str, G2sizes)) + f", so the output is {G2ans}.",
    p2_tests, 333,
    "Find the study groups, which are the connected components of the friendship graph. A group of $c$ students holds $\\binom{c}{2} = \\frac{c(c-1)}{2}$ pairs, so the answer is the sum of $\\frac{c(c-1)}{2}$ over all groups. Union-find (or a breadth-first search) finds the groups in about $O(n + m)$.",
    ["Two students are in the same group exactly when they are in the same connected component of the graph whose edges are the friendships.",
     "Union-find: every student starts as their own group. For each friendship, find the group leaders of $u$ and $v$; if they differ, merge the smaller group into the larger and add up the sizes.",
     "Path compression (pointing every visited student straight at the leader) plus merging by size keeps each operation almost constant time, so $10^6$ friendships take well under a second in C++.",
     "At the end, every leader $r$ has its group size $c$; add $\\frac{c(c-1)}{2}$ for each. The total reaches about $5 \\times 10^{11}$ on the large tests, so use 64 bits."],
    "Test 3 is a chain 1–2–…–12, so everyone is in one group: $\\binom{12}{2} = 66$ pairs. "
    "Tests 7 and 10 have $m = n/2$, right where a random graph starts to form one giant group, so the answer there depends heavily on getting every merge right.",
    "A recursive depth-first search can crash on a long chain of $10^6$ students (Python's recursion limit, or the stack in C++): use a loop or union-find. "
    "Checking every pair of students for a path is $O(n^2)$ searches. Counting ordered pairs doubles the answer, and 32-bit sums overflow.",
    [("Python", P2_PY), ("C++", P2_CPP)])

# ---------- Problem 3: minimise the busiest day (binary search on the answer) ----------
def days_needed(a, limit):
    days, today = 1, 0
    for v in a:
        if today + v > limit: days += 1; today = 0
        today += v
    return days

def plan_fast(k, a):
    lo, hi = max(a), sum(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if days_needed(a, mid) <= k: hi = mid
        else: lo = mid + 1
    return lo

def plan_brute(k, a):
    n, INF = len(a), float("inf")
    pre = [0]
    for v in a: pre.append(pre[-1] + v)
    best = [0] + [INF] * n          # best[i]: smallest busiest day for the first i chapters
    out = best[n]
    for _ in range(k):
        nb = [0] + [INF] * n
        for i in range(1, n + 1):
            nb[i] = min(max(best[j], pre[i] - pre[j]) for j in range(i))
        best = nb
        out = min(out, best[n])
    return out

def plan_test(n, k, s, a=None, note=None):
    xs = weights_data(n, s, a); assert len(xs) == n and 1 <= k <= n
    ans = plan_fast(k, xs)
    assert days_needed(xs, ans) <= k and (ans == max(xs) or days_needed(xs, ans - 1) > k)
    if n <= 120: assert plan_brute(k, xs) == ans
    return f"{n} {k} {s}" + ("\n" + " ".join(map(str, xs)) if s == 0 else ""), ans, note

S3 = [7, 2, 5, 10, 8, 3, 4]
S3ans = plan_fast(3, S3); assert S3ans == plan_brute(3, S3) == 15
G3 = weights_data(6, 314); G3ans = plan_fast(2, G3)
p3_tests = [
    plan_test(7, 3, 0, S3, "sample 1"),
    plan_test(10, 1, 0, [R.randint(1, 100) for _ in range(10)], "one day"),
    plan_test(9, 9, 0, [R.randint(1, 100) for _ in range(9)], "a day per chapter"),
    plan_test(6, 2, 314, note="sample 2"),
    plan_test(120, 7, 2468),
    plan_test(5000, 50, 1357),
    plan_test(50000, 1000, 8642),
    plan_test(200000, 2, 97531),
    plan_test(200000, 200000, 11235),
    plan_test(200000, 777, 3141593),
]
P3_PY = r'''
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

    def days_needed(limit):            # greedy: read as much as possible each day
        days, today = 1, 0
        for v in a:
            if today + v > limit:
                days += 1
                today = 0
            today += v
        return days

    lo, hi = max(a), sum(a)            # the answer is somewhere in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if days_needed(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    print(lo)

main()
'''
P3_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, k, s;
    scanf("%lld %lld %lld", &n, &k, &s);
    vector<long long> a(n);
    long long x = s;
    for (long long i = 0; i < n; i++) {
        if (s == 0) {
            scanf("%lld", &a[i]);
        } else {
            x = x * 48271 % 2147483647;
            a[i] = x % 1000000000 + 1;
        }
    }
    auto days_needed = [&](long long limit) {
        long long days = 1, today = 0;
        for (long long v : a) {
            if (today + v > limit) { days++; today = 0; }
            today += v;
        }
        return days;
    };
    long long lo = *max_element(a.begin(), a.end());
    long long hi = accumulate(a.begin(), a.end(), 0LL);
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (days_needed(mid) <= k) hi = mid;
        else lo = mid + 1;
    }
    printf("%lld\n", lo);
}
'''
p3 = output(3, None, "Binary search on the answer",
    "A book has $n$ chapters, and chapter $i$ has $a_i$ pages. You want to read the whole book, in order, in at most $k$ days. "
    "Each day you read a block of whole consecutive chapters. Plan the days so that the most pages you read on any single day is as small as possible. What is that smallest possible maximum?\n\n"
    "**Input.** The first line holds $n$, $k$ and $S$. If $S = 0$, the second line holds $a_1, \\ldots, a_n$. "
    "If $S > 0$, the page counts are generated in order: $a_i = \\text{next()} \\bmod 10^9 + 1$.\n\n"
    "**Output.** One number: the smallest possible number of pages on the busiest day.\n\n"
    "**Limits.** $1 \\le k \\le n \\le 2 \\times 10^5$, $1 \\le a_i \\le 10^9$, $0 \\le S < 2147483647$. Page totals can exceed $2^{31}$.\n\n" + GEN_TEXT + "\n\n"
    "**Sample 1.** Input:\n\n" + code_block("7 3 0\n" + " ".join(map(str, S3))) + "\n\n"
    "Output: 15. Read 7 + 2 + 5 = 14 pages, then 10, then 8 + 3 + 4 = 15. No plan keeps every day at 14 or fewer.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("6 2 314") + "\n\n"
    "The page counts are " + ", ".join(map(str, G3)) + f". Output: {G3ans}.",
    p3_tests, 334,
    "Turn the question around: for a daily limit $X$, can the book be read in $k$ days? A greedy plan (read as much as fits each day) answers that in $O(n)$, and if $X$ works then every larger limit works too. So binary search for the smallest $X$ that works.",
    ["For a limit $X$, the fewest days you need comes from the greedy plan: keep adding chapters to today until the next one would go over $X$, then start a new day. Starting a day earlier can never save a day later.",
     "A limit below the largest chapter is impossible, and a limit equal to the whole book needs one day. So the answer lies between $\\max a_i$ and $\\sum a_i$.",
     "If $X$ works, so does any $X' > X$ (the same plan still fits). This monotone yes/no lets us binary search: try the middle value, and keep the half where the answer must be.",
     "Each test costs $O(n)$ and the search takes about $\\log_2(2 \\times 10^{14}) \\approx 48$ steps, so the program runs in about $48n$ operations."],
    "Sample 1 check: with a limit of 14 the greedy plan reads 7 + 2 + 5, then 10, then 8 + 3, then 4: four days, too many. With 15 it needs three. "
    f"Sample 2: the greedy plan with {G3ans} fits in two days, and with {G3ans - 1} it does not. Test 2 has one day, so the answer is the whole book; test 9 gives each chapter its own day, so the answer is the longest chapter.",
    "Starting the search at 0 or 1 lets the greedy check pass a limit smaller than one chapter, which no real plan can do: start at $\\max a_i$. "
    "Start a new day only when the next chapter would go *over* the limit; reaching it exactly is allowed. Sums reach $2 \\times 10^{14}$, so use 64-bit integers, "
    "and in C++ compute the middle as lo + (hi − lo) / 2.",
    [("Python", P3_PY), ("C++", P3_CPP)])

problems = [p1, p2, p3]
for q in problems: run_programs(f"USACO Silver #{q['n']}", q)

save("content/mocks/usaco/usaco-silver-mock-1.json", {
    "id": "usaco-silver-mock-1", "competition": "usaco", "title": "USACO Silver Mock 1",
    "description": "Three original Silver-level problems in the USACO format: prefix sums, connected components and binary search on the answer. 4 hours, 1000 points, ten tests per problem, every test input on the page.",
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
