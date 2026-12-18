"""IOI Mock 1, Day 1: three original output-only tasks with IOI-style subtasks (see informatics.py)."""
import itertools, random
from bisect import bisect_left
import heapq
from common import save
from informatics import gen, GEN_TEXT, code_block, output, run_programs

R = random.Random(18122026)

def nexts(seed):
    return gen(seed)

# ======================= Task 1 "Common": LCS of two permutations =======================
def fy(g, n):
    p = list(range(1, n + 1))
    for i in range(n, 1, -1):
        j = next(g) % i
        p[i - 1], p[j] = p[j], p[i - 1]
    return p

def perms(n, s, t, a=None, b=None):
    if s == 0: return a, b
    g = gen(s)
    a = list(range(1, n + 1)) if t == 1 else fy(g, n)
    return a, fy(g, n)

def lcs_fast(a, b):
    pos = {v: i for i, v in enumerate(a)}
    tails = []
    for v in b:
        k = pos[v]; i = bisect_left(tails, k)
        if i == len(tails): tails.append(k)
        else: tails[i] = k
    return len(tails)

def lcs_table(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        ai, row, nxt = a[i], dp[i], dp[i + 1]
        for j in range(m - 1, -1, -1):
            row[j] = nxt[j + 1] + 1 if ai == b[j] else max(nxt[j], row[j + 1])
    return dp

def lcs_seq(a, b):
    dp = lcs_table(a, b); i = j = 0; out = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]: out.append(a[i]); i += 1; j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]: i += 1
        else: j += 1
    return out

def t1_test(n, s, t, a=None, b=None, note=None):
    A, B = perms(n, s, t, a, b)
    assert sorted(A) == list(range(1, n + 1)) == sorted(B)
    ans = lcs_fast(A, B)
    if n <= 3000: assert lcs_table(A, B)[0][0] == ans
    if t == 1: assert A == list(range(1, n + 1))
    inp = f"{n} {s} {t}" + (f"\n{' '.join(map(str, A))}\n{' '.join(map(str, B))}" if s == 0 else "")
    return inp, ans, note

SA, SB = [3, 1, 4, 6, 2, 5], [1, 6, 3, 2, 4, 5]
S1seq = lcs_seq(SA, SB); S1ans = lcs_fast(SA, SB); assert len(S1seq) == S1ans
GA, GB = perms(5, 7, 0); G1ans = lcs_fast(GA, GB); G1seq = lcs_seq(GA, GB)
X1 = list(range(1, 11)); R.shuffle(X1); Y1 = list(range(1, 11)); R.shuffle(Y1)
t1_tests = [
    t1_test(10, 0, 0, X1, Y1, "Subtask 1: n ≤ 10, data in full"),
    t1_test(3000, 271828, 0, note="Subtask 2: n ≤ 3000"),
    t1_test(200000, 314159, 1, note="Subtask 3: A is 1, 2, ..., n"),
    t1_test(200000, 1414213, 0, note="Subtask 4: n ≤ 200 000"),
    t1_test(1000000, 1732050, 0, note="Subtask 5: n ≤ 1 000 000"),
]
T1_PY = r'''
import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n, s, t = int(data[0]), int(data[1]), int(data[2])
    if s == 0:
        a = [int(v) for v in data[3:3 + n]]
        b = [int(v) for v in data[3 + n:3 + 2 * n]]
    else:
        x = s
        def shuffled():
            nonlocal x
            p = list(range(1, n + 1))
            for i in range(n, 1, -1):          # Fisher-Yates, exactly as in the statement
                x = x * 48271 % 2147483647
                j = x % i                       # 0-based place of position x mod i + 1
                p[i - 1], p[j] = p[j], p[i - 1]
            return p
        a = list(range(1, n + 1)) if t == 1 else shuffled()
        b = shuffled()
    pos = [0] * (n + 1)
    for i, v in enumerate(a):
        pos[v] = i                              # where each number sits in A
    tails = []                                  # tails[k] = smallest end of an increasing run of length k+1
    for v in b:
        k = pos[v]
        i = bisect_left(tails, k)
        if i == len(tails):
            tails.append(k)
        else:
            tails[i] = k
    print(len(tails))

main()
'''
T1_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

long long x;
int n;

vector<int> shuffled() {
    vector<int> p(n);
    iota(p.begin(), p.end(), 1);
    for (int i = n; i >= 2; i--) {              // Fisher-Yates, exactly as in the statement
        x = x * 48271 % 2147483647;
        int j = x % i;
        swap(p[i - 1], p[j]);
    }
    return p;
}

int main() {
    long long s; int t;
    scanf("%d %lld %d", &n, &s, &t);
    vector<int> a(n), b(n);
    if (s == 0) {
        for (auto &v : a) scanf("%d", &v);
        for (auto &v : b) scanf("%d", &v);
    } else {
        x = s;
        if (t == 1) iota(a.begin(), a.end(), 1); else a = shuffled();
        b = shuffled();
    }
    vector<int> pos(n + 1);
    for (int i = 0; i < n; i++) pos[a[i]] = i;
    vector<int> tails;
    for (int v : b) {
        int k = pos[v];
        auto it = lower_bound(tails.begin(), tails.end(), k);
        if (it == tails.end()) tails.push_back(k); else *it = k;
    }
    printf("%d\n", (int)tails.size());
}
'''
def seqtxt(s): return ", ".join(map(str, s))
t1 = output(1, "Common", "LCS of permutations via LIS",
    "Two scouts each list the same $n$ landmarks, numbered $1$ to $n$, in the order they visited them. Scout A's list is $A_1, \\ldots, A_n$ and scout B's is $B_1, \\ldots, B_n$; each list holds every number from $1$ to $n$ exactly once. "
    "A route is **common** if its landmarks appear in this order in both lists (not necessarily next to each other). How many landmarks are on the longest common route?\n\n"
    "**Input.** The first line holds $n$, $S$ and $T$. If $S = 0$, the second line holds $A$ and the third line holds $B$. "
    "If $S > 0$, the lists are generated. A shuffle of length $n$ starts from the list $1, 2, \\ldots, n$; then for $i = n, n-1, \\ldots, 2$ it sets $j = \\text{next()} \\bmod i + 1$ and swaps positions $i$ and $j$. "
    "If $T = 0$, first $A$ is one shuffle and then $B$ is a second shuffle, using the same generator. If $T = 1$, $A$ is simply $1, 2, \\ldots, n$ and $B$ is one shuffle.\n\n"
    "**Output.** One number: the length of the longest common route.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $T \\in \\{0, 1\\}$.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (10 points): $n \\le 10$, data in full. 2 (15 points): $n \\le 3000$. 3 (20 points): $T = 1$, $n \\le 2 \\times 10^5$. 4 (25 points): $n \\le 2 \\times 10^5$. 5 (30 points): $n \\le 10^6$.\n\n"
    "**Sample 1.** Input:\n\n" + code_block(f"6 0 0\n{' '.join(map(str, SA))}\n{' '.join(map(str, SB))}") + "\n\n"
    f"Output: {S1ans}. One longest common route is {seqtxt(S1seq)}.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("5 7 0") + "\n\n"
    f"The generated lists are A = {seqtxt(GA)} and B = {seqtxt(GB)}. Output: {G1ans} (for example {seqtxt(G1seq)}).",
    t1_tests, 100,
    "Rename each landmark by its place in A. Then A becomes $0, 1, \\ldots, n-1$, and a common route is just a part of B whose new names go up. So the answer is the longest increasing subsequence of B after renaming, which takes $O(n \\log n)$.",
    ["The usual table for the longest common subsequence takes $n^2$ steps: fine for subtask 2, far too slow for $n = 10^6$. We need to use the fact that both lists are permutations.",
     "Let $\\text{pos}[v]$ be the place of landmark $v$ in A. A sequence of landmarks is in the right order in A exactly when their $\\text{pos}$ values increase.",
     "Walk through B and write down $\\text{pos}[B_1], \\text{pos}[B_2], \\ldots$. A common route is now a subsequence of this new list whose values increase, so we want its longest increasing subsequence.",
     "For the longest increasing subsequence keep tails[k], the smallest last value of an increasing subsequence of length $k + 1$ seen so far. The tails list is always increasing. For each new value find, by binary search, the first tail that is at least as large, and replace it; if there is none, add the value to the end. The answer is the length of the list.",
     "Subtask 3 is the same idea with nothing to rename: when A is $1, \\ldots, n$, the answer is the longest increasing subsequence of B itself."],
    f"Sample 1 check: the places in A are pos[3] = 0, pos[1] = 1, pos[4] = 2, pos[6] = 3, pos[2] = 4, pos[5] = 5, so B becomes {seqtxt([SA.index(v) for v in SB])}. "
    f"Its longest increasing subsequence has length {S1ans}, matching the route {seqtxt(S1seq)}. For random lists the answer is close to $2\\sqrt{{n}}$, so expect a few thousand for test 5, not hundreds of thousands.",
    "Use a binary search for the first tail that is at least the new value (bisect_left, lower_bound). Using the first tail that is greater would allow equal values, which cannot happen here but is the classic bug in other versions of this problem. "
    "Also check the shuffle: the loop runs from $i = n$ down to $2$, and $j$ is next() mod $i$ plus one, so $j$ can equal $i$ (a swap with itself).",
    [("Python", T1_PY), ("C++", T1_CPP)], points=[10, 15, 20, 25, 30])

# ======================= Task 2 "Roads": sum of tree distances =======================
def tree(n, q, s, d, edges=None, queries=None):
    if s == 0: return edges, queries
    g = gen(s); par = [0, 0]; w = [0, 0]
    for i in range(2, n + 1):
        par.append(i - 1 - next(g) % min(d, i - 1)); w.append(next(g) % 1000000 + 1)
    qs = []
    for _ in range(q):
        u = next(g) % n + 1; v = next(g) % n + 1; qs.append((u, v))
    return [(par[i], w[i]) for i in range(2, n + 1)], qs

def dist_fast(n, edges, qs):
    par = [0, 1] + [p for p, _ in edges]; dep = [0] * (n + 1); dd = [0] * (n + 1)
    for i in range(2, n + 1):
        p, w = edges[i - 2]; dep[i] = dep[p] + 1; dd[i] = dd[p] + w
    up = [par]
    for _ in range(n.bit_length()):
        pr = up[-1]; up.append([pr[pr[i]] for i in range(n + 1)])
    tot = 0
    for u, v in qs:
        a, b = (u, v) if dep[u] >= dep[v] else (v, u)
        diff, k = dep[a] - dep[b], 0
        while diff:
            if diff & 1: a = up[k][a]
            diff >>= 1; k += 1
        if a != b:
            for k in range(len(up) - 1, -1, -1):
                if up[k][a] != up[k][b]: a, b = up[k][a], up[k][b]
            a = up[0][a]
        tot += dd[u] + dd[v] - 2 * dd[a]
    return tot

def dist_brute(n, edges, qs):
    par = [0, 0] + [p for p, _ in edges]; w = [0, 0] + [x for _, x in edges]
    out = []
    for u, v in qs:
        anc = {}; x, c = u, 0
        while x: anc[x] = c; c += w[x]; x = par[x]
        y, c = v, 0
        while y not in anc: c += w[y]; y = par[y]
        out.append(c + anc[y])
    return out

def t2_test(n, q, s, d, edges=None, queries=None, note=None):
    E, Q = tree(n, q, s, d, edges, queries)
    assert len(E) == n - 1 and len(Q) == q and all(1 <= p < i for i, (p, _) in enumerate(E, 2))
    ans = dist_fast(n, E, Q)
    if n <= 2000: assert sum(dist_brute(n, E, Q)) == ans
    if d == 1:   # a path: distance is a difference of prefix sums
        pre = [0, 0]
        for _, w in E: pre.append(pre[-1] + w)
        assert ans == sum(abs(pre[u] - pre[v]) for u, v in Q)
    inp = f"{n} {q} {s} {d}" + ("\n" + "\n".join(f"{p} {w}" for p, w in E) + "\n" + "\n".join(f"{u} {v}" for u, v in Q) if s == 0 else "")
    return inp, ans, note

SE = [(1, 4), (1, 2), (2, 3), (2, 1), (3, 5)]; SQ = [(4, 5), (4, 6), (6, 6)]
S2each = dist_brute(6, SE, SQ); S2ans = sum(S2each); assert S2each == [4, 14, 0]
GE, GQ = tree(6, 2, 99, 6); G2each = dist_brute(6, GE, GQ); G2ans = sum(G2each)
E1 = [(R.randint(1, i - 1), R.randint(1, 20)) for i in range(2, 9)]
Q1 = [(R.randint(1, 8), R.randint(1, 8)) for _ in range(5)]
t2_tests = [
    t2_test(8, 5, 0, 0, E1, Q1, "Subtask 1: n ≤ 10, data in full"),
    t2_test(2000, 2000, 161803, 2000, note="Subtask 2: n, Q ≤ 2000"),
    t2_test(200000, 200000, 577215, 1, note="Subtask 3: D = 1 (the roads form a line)"),
    t2_test(200000, 200000, 693147, 3, note="Subtask 4: D ≤ 3"),
    t2_test(200000, 200000, 1202056, 200000, note="Subtask 5: no extra limits"),
]
T2_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q, s, d = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    par, w, qs = [0] * (n + 1), [0] * (n + 1), []
    if s == 0:
        k = 4
        for i in range(2, n + 1):
            par[i], w[i] = int(data[k]), int(data[k + 1]); k += 2
        for _ in range(q):
            qs.append((int(data[k]), int(data[k + 1]))); k += 2
    else:
        x = s
        for i in range(2, n + 1):
            x = x * 48271 % 2147483647
            par[i] = i - 1 - x % min(d, i - 1)
            x = x * 48271 % 2147483647
            w[i] = x % 1000000 + 1
        for _ in range(q):
            x = x * 48271 % 2147483647; u = x % n + 1
            x = x * 48271 % 2147483647; v = x % n + 1
            qs.append((u, v))
    depth, dist = [0] * (n + 1), [0] * (n + 1)
    for i in range(2, n + 1):                 # a parent always has a smaller number
        depth[i] = depth[par[i]] + 1
        dist[i] = dist[par[i]] + w[i]
    par[1] = 1                                # the root is its own parent
    up = [par]                                # up[k][v] = the ancestor 2^k steps above v
    for _ in range(n.bit_length()):
        prev = up[-1]
        up.append([prev[prev[v]] for v in range(n + 1)])
    total = 0
    for u, v in qs:
        a, b = (u, v) if depth[u] >= depth[v] else (v, u)
        diff, k = depth[a] - depth[b], 0
        while diff:                           # lift a to the depth of b
            if diff & 1:
                a = up[k][a]
            diff >>= 1; k += 1
        if a != b:                            # lift both while they stay different
            for k in range(len(up) - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a, b = up[k][a], up[k][b]
            a = up[0][a]
        total += dist[u] + dist[v] - 2 * dist[a]
    print(total)

main()
'''
T2_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, q; long long s; int d;
    scanf("%d %d %lld %d", &n, &q, &s, &d);
    const int LOG = 20;
    vector<array<int, LOG>> up(n + 1);
    vector<int> par(n + 1, 0), depth(n + 1, 0);
    vector<long long> w(n + 1, 0), dist(n + 1, 0);
    vector<pair<int, int>> qs(q);
    long long x = s;
    auto next = [&]() { x = x * 48271 % 2147483647; return x; };
    for (int i = 2; i <= n; i++) {
        if (s == 0) scanf("%d %lld", &par[i], &w[i]);
        else { par[i] = i - 1 - (int)(next() % min(d, i - 1)); w[i] = next() % 1000000 + 1; }
    }
    for (auto &[u, v] : qs) {
        if (s == 0) scanf("%d %d", &u, &v);
        else { u = next() % n + 1; v = next() % n + 1; }
    }
    par[1] = 1;
    for (int i = 1; i <= n; i++) {            // parents have smaller numbers, so they are ready
        if (i > 1) { depth[i] = depth[par[i]] + 1; dist[i] = dist[par[i]] + w[i]; }
        up[i][0] = par[i];
        for (int k = 1; k < LOG; k++) up[i][k] = up[up[i][k - 1]][k - 1];
    }
    long long total = 0;
    for (auto [u, v] : qs) {
        int a = u, b = v;
        if (depth[a] < depth[b]) swap(a, b);
        int diff = depth[a] - depth[b];
        for (int k = 0; diff; k++, diff >>= 1) if (diff & 1) a = up[a][k];
        if (a != b) {
            for (int k = LOG - 1; k >= 0; k--)
                if (up[a][k] != up[b][k]) { a = up[a][k]; b = up[b][k]; }
            a = up[a][0];
        }
        total += dist[u] + dist[v] - 2 * dist[a];
    }
    printf("%lld\n", total);
}
'''
t2 = output(2, "Roads", "Lowest common ancestor",
    "A country has $n$ towns, numbered $1$ to $n$, joined by $n - 1$ roads so that every town can reach every other in exactly one way. Town $1$ is the capital. "
    "For each town $i \\ge 2$ we know $p_i < i$, the next town on the way to the capital, and $w_i$, the length of the road between $i$ and $p_i$. "
    "There are $Q$ trips; trip $j$ goes from town $u_j$ to town $v_j$ along the unique route. What is the total length of all trips together?\n\n"
    "**Input.** The first line holds $n$, $Q$, $S$ and $D$. If $S = 0$, the next $n - 1$ lines hold $p_i$ and $w_i$ for $i = 2, \\ldots, n$, and the next $Q$ lines hold $u_j$ and $v_j$ ($D$ is then 0 and unused). "
    "If $S > 0$, everything is generated. For $i = 2, \\ldots, n$ in order: $p_i = i - 1 - (\\text{next()} \\bmod \\min(D, i - 1))$, then $w_i = \\text{next()} \\bmod 10^6 + 1$. "
    "After that, for each trip in order: $u_j = \\text{next()} \\bmod n + 1$, then $v_j = \\text{next()} \\bmod n + 1$.\n\n"
    "**Output.** One number: the sum of the lengths of all $Q$ trips. A trip with $u_j = v_j$ has length 0.\n\n"
    "**Limits.** $2 \\le n \\le 2 \\times 10^5$, $1 \\le Q \\le 2 \\times 10^5$, $1 \\le w_i \\le 10^6$. The answer can exceed $2^{31}$ but fits in 64 bits.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (9 points): $n \\le 10$, data in full. 2 (14 points): $n, Q \\le 2000$. 3 (21 points): $D = 1$, so the towns form a line. 4 (26 points): $D \\le 3$. 5 (30 points): no extra limits.\n\n"
    "**Sample 1.** Input:\n\n" + code_block("6 3 0 0\n" + "\n".join(f"{p} {w}" for p, w in SE) + "\n" + "\n".join(f"{u} {v}" for u, v in SQ)) + "\n\n"
    f"Output: {S2ans}. Trip 4 → 5 goes 4, 2, 5 with length 3 + 1 = 4. Trip 4 → 6 goes 4, 2, 1, 3, 6 with length 3 + 4 + 2 + 5 = 14. Trip 6 → 6 has length 0.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("6 2 99 6") + "\n\n"
    "The generated roads (p, w) for towns 2 to 6 are " + "; ".join(f"({p}, {w})" for p, w in GE) + ", and the trips are " + "; ".join(f"{u} → {v}" for u, v in GQ) +
    f". Their lengths are {' and '.join(map(str, G2each))}, so the output is {G2ans}.",
    t2_tests, 100,
    "Let $\\text{dist}[v]$ be the distance from the capital to $v$. A trip from $u$ to $v$ climbs to their lowest common ancestor $c$ (the first town both routes to the capital share) and comes down, so its length is $\\text{dist}[u] + \\text{dist}[v] - 2\\,\\text{dist}[c]$. Find each $c$ in $O(\\log n)$ with binary lifting.",
    ["Because $p_i < i$, we can fill depth and dist in the order $2, 3, \\ldots, n$: each town's parent is already done. No recursion is needed, which matters when the tree is a line $2 \\times 10^5$ towns deep.",
     "Subtask 2 allows walking up one step at a time: mark every ancestor of $u$, then climb from $v$ until a marked town appears. That is $O(n)$ per trip, too slow when both $n$ and $Q$ are $2 \\times 10^5$ and the tree is deep.",
     "Subtask 3 (a line) is easier still: the towns are in order, so the trip length is the difference of two prefix sums.",
     "Binary lifting: store $\\text{up}[k][v]$, the ancestor $2^k$ steps above $v$, with $\\text{up}[k][v] = \\text{up}[k-1][\\text{up}[k-1][v]]$ and the root pointing to itself.",
     "To find the common ancestor, first lift the deeper town by exactly the depth difference, using the binary digits of that difference. If the two towns are now equal, that is the answer. Otherwise go through $k$ from large to small and jump both towns whenever their $2^k$-th ancestors differ; at the end the answer is the parent of either.",
     "Each trip costs about $2 \\log_2 n \\approx 36$ jumps, and the table needs $18 n$ numbers, so the whole task runs in well under a second in C++."],
    f"Sample 1 check: dist is 0, 4, 2, 7, 5, 7 for towns 1 to 6. Trip 4 → 5 meets at town 2: 7 + 5 − 2·4 = 4. Trip 4 → 6 meets at the capital: 7 + 7 − 0 = 14. "
    f"Total {S2ans}. In subtask 3 the lifting answer agrees with the prefix-sum formula, which is a good test of your code.",
    "Forgetting the root: if $\\text{up}[0][1]$ is 0 or garbage, jumps past the capital go wrong. Make the capital its own parent. "
    "The total can reach $2 \\times 10^5 \\times 2 \\times 10^5 \\times 10^6 = 4 \\times 10^{16}$, so use 64-bit integers for dist and the total. "
    "A recursive depth-first search on a line of $2 \\times 10^5$ towns overflows the stack in many languages; the numbering $p_i < i$ lets you avoid recursion entirely.",
    [("Python", T2_PY), ("C++", T2_CPP)], points=[9, 14, 21, 26, 30])

# ======================= Task 3 "Ramp": cheapest non-decreasing sequence =======================
def ramp_data(n, s, v, a=None):
    if s == 0: return a
    g = gen(s); return [next(g) % v + 1 for _ in range(n)]

def ramp_fast(a):
    h, cost = [], 0
    for t in a:
        heapq.heappush(h, -t)
        if -h[0] > t:
            cost += -h[0] - t; heapq.heapreplace(h, -t)
    return cost

def ramp_dp(a, back=False):
    vals = sorted(set(a)); m = len(vals); INF = float("inf")
    dp = [abs(a[0] - x) for x in vals]; choice = []
    for t in a[1:]:
        best, bi, nd, arg = INF, -1, [], []
        for j in range(m):
            if dp[j] < best: best, bi = dp[j], j
            nd.append(best + abs(t - vals[j])); arg.append(bi)
        choice.append(arg); dp = nd
    j = min(range(m), key=lambda k: dp[k]); res = dp[j]
    if not back: return res
    b = [vals[j]]
    for arg in reversed(choice):
        j = arg[j]; b.append(vals[j])
    return res, b[::-1]

def ramp_brute(a):
    lo, hi = min(a), max(a)
    return min(sum(abs(x - y) for x, y in zip(a, b)) for b in itertools.combinations_with_replacement(range(lo, hi + 1), len(a)))

def t3_test(n, s, v, a=None, note=None):
    A = ramp_data(n, s, v, a); assert len(A) == n
    ans = ramp_fast(A)
    if n <= 2000: assert ramp_dp(A) == ans
    if n <= 8 and max(A) - min(A) <= 12: assert ramp_brute(A) == ans
    if v == 2:   # only 1s and 2s: choose where the 1s end
        ones_after = A.count(1); twos_before = 0; best = ones_after
        for t in A:
            if t == 1: ones_after -= 1
            else: twos_before += 1
            best = min(best, twos_before + ones_after)
        assert best == ans
    inp = f"{n} {s} {v}" + ("\n" + " ".join(map(str, A)) if s == 0 else "")
    return inp, ans, note

S3 = [5, 2, 8, 6, 3, 9]
S3ans, S3b = ramp_dp(S3, True); assert S3ans == ramp_fast(S3) == ramp_brute(S3) == 8
G3 = ramp_data(6, 5, 10); G3ans, G3b = ramp_dp(G3, True); assert G3ans == ramp_fast(G3)
A3 = [R.randint(1, 12) for _ in range(8)]
t3_tests = [
    t3_test(8, 0, 0, A3, "Subtask 1: n ≤ 10, data in full"),
    t3_test(2000, 141421, 100, note="Subtask 2: n ≤ 2000, V ≤ 100"),
    t3_test(2000, 223606, 10 ** 9, note="Subtask 3: n ≤ 2000"),
    t3_test(200000, 244948, 2, note="Subtask 4: V = 2"),
    t3_test(200000, 264575, 10 ** 9, note="Subtask 5: no extra limits"),
]
T3_PY = r'''
import sys, heapq

def main():
    data = sys.stdin.buffer.read().split()
    n, s, v = int(data[0]), int(data[1]), int(data[2])
    if s == 0:
        a = [int(t) for t in data[3:3 + n]]
    else:
        a, x = [], s
        for _ in range(n):
            x = x * 48271 % 2147483647
            a.append(x % v + 1)
    heap, cost = [], 0            # a max-heap, stored as negated values
    for t in a:
        heapq.heappush(heap, -t)
        top = -heap[0]
        if top > t:               # some earlier height is above t: pay to meet in the middle
            cost += top - t
            heapq.heapreplace(heap, -t)
    print(cost)

main()
'''
T3_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n; long long s, v;
    scanf("%d %lld %lld", &n, &s, &v);
    vector<long long> a(n);
    long long x = s;
    for (auto &t : a) {
        if (s == 0) scanf("%lld", &t);
        else { x = x * 48271 % 2147483647; t = x % v + 1; }
    }
    priority_queue<long long> heap;
    long long cost = 0;
    for (long long t : a) {
        heap.push(t);
        if (heap.top() > t) {      // some earlier height is above t: pay to meet in the middle
            cost += heap.top() - t;
            heap.pop();
            heap.push(t);
        }
    }
    printf("%lld\n", cost);
}
'''
t3 = output(3, "Ramp", "DP and slope trick",
    "A garden path has $n$ stepping stones in a row with heights $a_1, \\ldots, a_n$. To make a ramp, the heights must never go down from left to right. "
    "You may raise or lower any stone to any whole-number height, and moving a stone by one unit costs 1. What is the smallest total cost to make the path a ramp? "
    "In other words, find whole numbers $b_1 \\le b_2 \\le \\cdots \\le b_n$ with the smallest possible $\\sum |a_i - b_i|$.\n\n"
    "**Input.** The first line holds $n$, $S$ and $V$. If $S = 0$, the second line holds $a_1, \\ldots, a_n$ ($V$ is then 0 and unused). "
    "If $S > 0$, the heights are generated in order: $a_i = \\text{next()} \\bmod V + 1$.\n\n"
    "**Output.** One number: the smallest total cost.\n\n"
    "**Limits.** $1 \\le n \\le 2 \\times 10^5$, $1 \\le a_i \\le 10^9$. The answer can exceed $2^{31}$.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (8 points): $n \\le 10$, data in full. 2 (12 points): $n \\le 2000$ and $V \\le 100$. 3 (20 points): $n \\le 2000$. 4 (25 points): $V = 2$, so every height is 1 or 2. 5 (35 points): no extra limits.\n\n"
    "**Sample 1.** Input:\n\n" + code_block("6 0 0\n" + " ".join(map(str, S3))) + "\n\n"
    f"Output: {S3ans}. One cheapest ramp is {seqtxt(S3b)}, costing " + " + ".join(str(abs(x - y)) for x, y in zip(S3, S3b)) + f" = {S3ans}.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("6 5 10") + "\n\n"
    f"The heights are {seqtxt(G3)}. Output: {G3ans}, for example with the ramp {seqtxt(G3b)}.",
    t3_tests, 100,
    "There is always a best ramp that uses only heights already in the list, which gives an $O(n^2)$ dynamic program. For the full task, keep the turning points of the cost function in a max-heap: each new stone costs the gap to the largest earlier turning point when that point is above it, and the whole thing runs in $O(n \\log n)$.",
    ["Subtask 4 (heights 1 and 2): every ramp is some 1s followed by some 2s. Try every split point and count the stones that must move; prefix counts make this $O(n)$.",
     "A best ramp only needs heights from the list. Moving a block of equal $b$ values up or down changes the cost linearly until it hits one of the $a_i$, so some optimal ramp lands on those values.",
     "Dynamic program: sort the distinct heights $h_1 < \\cdots < h_m$. Let $f_i(j)$ be the cheapest cost for the first $i$ stones with $b_i = h_j$. Then $f_i(j) = |a_i - h_j| + \\min_{k \\le j} f_{i-1}(k)$, and a running minimum makes each row $O(m)$. This is $O(nm)$: subtasks 2 and 3.",
     "Slope trick: each $f_i$, after the running minimum, is a convex function of the height made of straight pieces. We only need to remember where its slope changes (the turning points) and the current minimum cost.",
     "Adding stone $a$: put $a$ into a max-heap of turning points. If the largest turning point $p$ is above $a$, the best ramp so far ends too high: pay $p - a$, remove $p$, and put $a$ in once more. Otherwise nothing is paid.",
     "Why it works: in plain words, if an earlier stone wants to be at $p$ and this one at $a < p$, they must meet somewhere between, which costs $p - a$ wherever they meet. The heap keeps the earlier stones' wishes, and the largest one is the one that clashes first."],
    f"Sample 1 check: the dynamic program and an exhaustive search over all ramps both give {S3ans}. The heap trace for 5, 2, 8, 6, 3, 9: "
    "5 (pay 0); 2 below 5 (pay 3, heap 2, 2); 8 (pay 0); 6 below 8 (pay 2); 3 below 6 (pay 3); 9 (pay 0). "
    f"Total 3 + 2 + 3 = {S3ans}. In subtask 4 the heap answer agrees with the split-point count.",
    "Pushing $a$ only once when you pay: the stone has to enter the heap twice in that case (once as itself and once to replace $p$), otherwise later costs come out too small. "
    "Another trap is to think a best ramp needs a height between stones, such as an average; whole numbers from the list are always enough. Costs reach about $2 \\times 10^{14}$, so use 64-bit integers.",
    [("Python", T3_PY), ("C++", T3_CPP)], points=[8, 12, 20, 25, 35])

problems = [t1, t2, t3]
for q in problems: run_programs(f"IOI Day 1 task {q['n']}", q)

save("content/mocks/ioi/ioi-mock-1-day-1.json", {
    "id": "ioi-mock-1-day-1", "competition": "ioi", "title": "IOI Mock 1, Day 1",
    "description": "Three original tasks in the IOI format: longest common route of two permutations, trips on a tree, and the cheapest ramp. 5 hours, 300 points, each task split into five subtasks, every test input on the page.",
    "minutes": 300, "sitting": 1,
    "instructions": [
        "3 tasks, 5 hours, 300 points in all. Each task is worth 100 points, split into 5 subtasks that get harder.",
        "On the real IOI you submit code and a judge runs it on hidden tests for each subtask. Here each subtask shows one test input: run your own program on it and type what it prints. A correct output earns that subtask's points.",
        "Small subtasks give the data in full. Large ones give only a seed, and your program builds the data with the generator in the statement, so a slow program will not finish them. Aim for every test to run in a few seconds.",
        "A partial idea still scores: a slow but correct program earns the small subtasks, just as at the IOI.",
        "Use any programming language and your own editor. Work alone, without AI tools or anyone else's code. After you finish, every task shows its key idea and a full program in Python and in C++.",
    ],
    "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
    "problems": problems})
