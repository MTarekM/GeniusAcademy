"""IOI Mock 1, Day 2: three original output-only tasks with IOI-style subtasks (see informatics.py)."""
import heapq, random
from collections import deque
from common import save
from informatics import gen, GEN_TEXT, code_block, output, run_programs

R = random.Random(19122026)
def seqtxt(s): return ", ".join(map(str, s))

# ======================= Task 1 "Walls": 0-1 BFS on a grid =======================
def grid(r, c, s, p, rows=None):
    if s == 0: return rows
    g = gen(s)
    rows = ["".join("#" if next(g) % 100 < p else "." for _ in range(c)) for _ in range(r)]
    rows[0] = "." + rows[0][1:]
    rows[-1] = rows[-1][:-1] + "."
    return rows

def walls_fast(rows):
    r, c = len(rows), len(rows[0]); INF = 1 << 30
    cost = [1 if ch == "#" else 0 for row in rows for ch in row]
    dist = [INF] * (r * c); dist[0] = 0; dq = deque([0])
    while dq:
        v = dq.popleft(); dv = dist[v]; i, j = divmod(v, c)
        for u in ((v - c) if i else -1, (v + c) if i + 1 < r else -1, (v - 1) if j else -1, (v + 1) if j + 1 < c else -1):
            if u >= 0 and dv + cost[u] < dist[u]:
                dist[u] = dv + cost[u]
                (dq.appendleft if cost[u] == 0 else dq.append)(u)
    return dist[-1]

def walls_dijkstra(rows):
    r, c = len(rows), len(rows[0]); dist = {(0, 0): 0}; h = [(0, 0, 0)]
    while h:
        d, i, j = heapq.heappop(h)
        if d > dist[(i, j)]: continue
        for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= a < r and 0 <= b < c:
                nd = d + (rows[a][b] == "#")
                if nd < dist.get((a, b), 1 << 30): dist[(a, b)] = nd; heapq.heappush(h, (nd, a, b))
    return dist[(r - 1, c - 1)]

def t4_test(r, c, s, p, rows=None, note=None):
    G = grid(r, c, s, p, rows)
    assert len(G) == r and all(len(x) == c for x in G) and G[0][0] == "." and G[-1][-1] == "."
    ans = walls_fast(G)
    if r * c <= 40000: assert walls_dijkstra(G) == ans
    if r == 1: assert ans == G[0].count("#")
    inp = f"{r} {c} {s} {p}" + ("\n" + "\n".join(G) if s == 0 else "")
    return inp, ans, note

S4b = ["..#.#", "####.", "...##", "#.#..", "#####"]
S4ans = walls_fast(S4b); assert walls_dijkstra(S4b) == S4ans
G4 = grid(4, 6, 2026, 45); G4ans = walls_fast(G4)
X4 = [".#.#..", "##.###", "#.#.#.", ".###.#", "#..##."]
t4_tests = [
    t4_test(5, 6, 0, 0, X4, "Subtask 1: R, C ≤ 6, map in full"),
    t4_test(1, 1000000, 141421, 40, note="Subtask 2: R = 1 (a single corridor)"),
    t4_test(100, 100, 173205, 45, note="Subtask 3: R × C ≤ 10 000"),
    t4_test(1000, 1000, 223606, 65, note="Subtask 4: R, C ≤ 1000 and P ≥ 60 (mostly walls)"),
    t4_test(800, 1250, 244948, 50, note="Subtask 5: R × C ≤ 1 000 000"),
]
T4_PY = r'''
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    r, c, s, p = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    if s == 0:
        rows = [data[4 + i].decode() for i in range(r)]
        cost = [1 if ch == "#" else 0 for row in rows for ch in row]
    else:
        x, cost = s, []
        for _ in range(r * c):                 # row by row, left to right
            x = x * 48271 % 2147483647
            cost.append(1 if x % 100 < p else 0)
    cost[0] = cost[-1] = 0                     # start and goal are always open
    INF = 1 << 30
    dist = [INF] * (r * c)
    dist[0] = 0
    dq = deque([0])
    while dq:
        v = dq.popleft()
        dv = dist[v]
        i, j = divmod(v, c)
        for u in ((v - c) if i else -1, (v + c) if i + 1 < r else -1,
                  (v - 1) if j else -1, (v + 1) if j + 1 < c else -1):
            if u >= 0 and dv + cost[u] < dist[u]:
                dist[u] = dv + cost[u]
                if cost[u] == 0:
                    dq.appendleft(u)           # free step: same distance, goes to the front
                else:
                    dq.append(u)               # a wall: one more, goes to the back
    print(dist[-1])

main()
'''
T4_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    int r, c; long long s; int p;
    scanf("%d %d %lld %d", &r, &c, &s, &p);
    vector<char> wall(r * c);
    if (s == 0) {
        static char buf[1000005];
        for (int i = 0; i < r; i++) { scanf("%s", buf); for (int j = 0; j < c; j++) wall[i * c + j] = buf[j] == '#'; }
    } else {
        long long x = s;
        for (int v = 0; v < r * c; v++) { x = x * 48271 % 2147483647; wall[v] = x % 100 < p; }
    }
    wall[0] = wall[r * c - 1] = 0;             // start and goal are always open
    vector<int> dist(r * c, INT_MAX);
    deque<int> dq;
    dist[0] = 0; dq.push_back(0);
    while (!dq.empty()) {
        int v = dq.front(); dq.pop_front();
        int i = v / c, j = v % c;
        int nb[4] = {i ? v - c : -1, i + 1 < r ? v + c : -1, j ? v - 1 : -1, j + 1 < c ? v + 1 : -1};
        for (int u : nb) {
            if (u < 0 || dist[v] + wall[u] >= dist[u]) continue;
            dist[u] = dist[v] + wall[u];
            if (wall[u]) dq.push_back(u); else dq.push_front(u);
        }
    }
    printf("%d\n", dist[r * c - 1]);
}
'''
t4 = output(1, "Walls", "0-1 BFS (shortest paths with costs 0 and 1)",
    "A museum floor is a grid of $R$ rows and $C$ columns. Each cell is open (.) or holds a thin wall (#). A robot starts in the top-left cell and must reach the bottom-right cell, moving up, down, left or right. "
    "Stepping into an open cell is free. Stepping into a wall cell means breaking that wall first, which costs 1. Both the start and the goal are open. What is the smallest number of walls the robot must break?\n\n"
    "**Input.** The first line holds $R$, $C$, $S$ and $P$. If $S = 0$, the next $R$ lines give the map ($P$ is then 0 and unused). "
    "If $S > 0$, the map is generated row by row, left to right: a cell is a wall when $\\text{next()} \\bmod 100 < P$. After that, the start and goal cells are made open, whatever the generator gave them.\n\n"
    "**Output.** One number: the smallest number of walls to break.\n\n"
    "**Limits.** $1 \\le R \\times C \\le 10^6$, $0 \\le P \\le 100$.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (10 points): $R, C \\le 6$, map in full. 2 (15 points): $R = 1$. 3 (20 points): $R \\times C \\le 10^4$. 4 (25 points): $R, C \\le 1000$ and $P \\ge 60$. 5 (30 points): no extra limits.\n\n"
    "**Sample 1.** Input:\n\n" + code_block("5 5 0 0\n" + "\n".join(S4b)) + "\n\n"
    f"Output: {S4ans}.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("4 6 2026 45") + "\n\n"
    "The generated map is:\n\n" + code_block("\n".join(G4)) + f"\n\nOutput: {G4ans}.",
    t4_tests, 100,
    "Treat the grid as a graph where entering a cell costs 0 or 1. A shortest path with only these two costs needs no heap: keep a double-ended queue, put a cell reached for free at the front and a cell reached through a wall at the back. Every cell is handled in order of its distance, so the whole grid takes $O(RC)$.",
    ["Subtask 2: with one row there is only one way to go, so the answer is the number of walls in the row.",
     "In general this is a shortest path problem. Each cell is a node, each move is an edge, and an edge costs 1 when it enters a wall and 0 otherwise.",
     "Dijkstra's algorithm with a heap solves it in $O(RC \\log(RC))$. That is fine for subtasks 1 to 3 and may pass the rest in a fast language.",
     "With costs 0 and 1 we can drop the heap. Keep a deque of cells. Take a cell from the front; for each neighbour that gets a smaller distance, put it at the front if the step was free, at the back if it broke a wall.",
     "Why the order stays right: the deque always holds cells with distance $d$ at the front and $d + 1$ behind them. A free step keeps distance $d$ (front), a wall step gives $d + 1$ (back), so cells leave the deque in order of distance, just as in Dijkstra.",
     "A cell can enter the deque more than once if its distance improves later; checking that the new distance is strictly smaller keeps this rare and the program correct."],
    f"Sample 1 check: a heap-based Dijkstra on the same map also gives {S4ans}. In subtask 2 the answer equals the number of # in the row. "
    "A quick sanity bound: the answer is never more than the walls along any one route, for example along the top row and then down the last column.",
    "Using a plain breadth-first search that counts steps: it finds the shortest walk, not the one with fewest walls, and long detours through open cells are often cheaper. "
    "Another trap is forgetting that the start and goal are open even when the generator marks them as walls; the generator is still called for those cells, so skipping the call shifts every later cell.",
    [("Python", T4_PY), ("C++", T4_CPP)], points=[10, 15, 20, 25, 30])

# ======================= Task 2 "Trucks": maximum bottleneck paths =======================
def roads(n, m, q, s, es=None, qs=None):
    if s == 0: return es, qs
    g = gen(s); es = []
    for _ in range(m):
        u = next(g) % n + 1; v = next(g) % n + 1; w = next(g) % 1000000000 + 1; es.append((u, v, w))
    qs = []
    for _ in range(q):
        u = next(g) % n + 1; v = (u + next(g) % (n - 1)) % n + 1; qs.append((u, v))
    return es, qs

def trucks_fast(n, es, qs):
    par = list(range(n + 1)); pend = [[] for _ in range(n + 1)]; ans = [0] * len(qs)
    for k, (u, v) in enumerate(qs): pend[u].append(k); pend[v].append(k)
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v, w in sorted(es, key=lambda e: -e[2]):
        a, b = find(u), find(v)
        if a == b: continue
        if len(pend[a]) > len(pend[b]): a, b = b, a
        par[a] = b
        for k in pend[a]:
            if ans[k]: continue
            x, y = qs[k]
            if find(x) == b and find(y) == b: ans[k] = w
            else: pend[b].append(k)
        pend[a] = []
    return sum(ans), ans

def trucks_brute(n, es, qs):
    out = []
    for u, v in qs:
        best = 0
        for w in sorted({e[2] for e in es}, reverse=True):
            seen = {u}; st = [u]
            while st:
                x = st.pop()
                for a, b, c in es:
                    if c >= w:
                        for p, o in ((a, b), (b, a)):
                            if p == x and o not in seen: seen.add(o); st.append(o)
            if v in seen: best = w; break
        out.append(best)
    return out

def trucks_per_query(n, es, qs):   # O(Q m): add roads heaviest first until u, v meet
    srt = sorted(es, key=lambda e: -e[2]); out = []
    for u, v in qs:
        par = list(range(n + 1))
        def find(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        best = 0
        for a, b, w in srt:
            par[find(a)] = find(b)
            if find(u) == find(v): best = w; break
        out.append(best)
    return out

def t5_test(n, m, q, s, es=None, qs=None, note=None):
    E, Q = roads(n, m, q, s, es, qs)
    assert len(E) == m and len(Q) == q and all(u != v for u, v in Q)
    ans, each = trucks_fast(n, E, Q)
    if n <= 10: assert trucks_brute(n, E, Q) == each
    if m * q <= 4000000: assert trucks_per_query(n, E, Q) == each
    inp = f"{n} {m} {q} {s}" + ("\n" + "\n".join(f"{u} {v} {w}" for u, v, w in E) + "\n" + "\n".join(f"{u} {v}" for u, v in Q) if s == 0 else "")
    return inp, ans, note

SE5 = [(1, 2, 7), (2, 3, 4), (1, 3, 2), (3, 4, 9), (5, 6, 3)]; SQ5 = [(1, 4), (2, 3), (4, 6), (1, 2)]
S5ans, S5each = trucks_fast(6, SE5, SQ5); assert S5each == trucks_brute(6, SE5, SQ5) == [4, 4, 0, 7]
GE5, GQ5 = roads(5, 6, 3, 13, None, None); G5ans, G5each = trucks_fast(5, GE5, GQ5); assert G5each == trucks_brute(5, GE5, GQ5)
E1 = [(R.randint(1, 8), R.randint(1, 8), R.randint(1, 50)) for _ in range(10)]
Q1 = []
while len(Q1) < 6:
    a, b = R.randint(1, 8), R.randint(1, 8)
    if a != b: Q1.append((a, b))
t5_tests = [
    t5_test(8, 10, 6, 0, E1, Q1, "Subtask 1: n ≤ 8, data in full"),
    t5_test(2000, 2000, 2000, 314271, note="Subtask 2: n, m, Q ≤ 2000"),
    t5_test(200000, 300000, 10, 271314, note="Subtask 3: Q ≤ 10"),
    t5_test(50000, 75000, 50000, 161828, note="Subtask 4: n, m, Q ≤ 50 000"),
    t5_test(200000, 300000, 200000, 828161, note="Subtask 5: no extra limits"),
]
T5_PY = r'''
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m, q, s = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    es, qs = [], []
    if s == 0:
        k = 4
        for _ in range(m):
            es.append((int(data[k + 2]), int(data[k]), int(data[k + 1]))); k += 3
        for _ in range(q):
            qs.append((int(data[k]), int(data[k + 1]))); k += 2
    else:
        x = s
        def nxt():
            nonlocal x
            x = x * 48271 % 2147483647
            return x
        for _ in range(m):
            u = nxt() % n + 1; v = nxt() % n + 1; w = nxt() % 1000000000 + 1
            es.append((w, u, v))
        for _ in range(q):
            u = nxt() % n + 1; v = (u + nxt() % (n - 1)) % n + 1
            qs.append((u, v))
    par = list(range(n + 1))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    pend = [[] for _ in range(n + 1)]          # questions still open at each town
    for k, (u, v) in enumerate(qs):
        pend[u].append(k); pend[v].append(k)
    ans = [0] * q
    es.sort(reverse=True)                      # heaviest roads first
    for w, u, v in es:
        a, b = find(u), find(v)
        if a == b:
            continue
        if len(pend[a]) > len(pend[b]):
            a, b = b, a                        # merge the smaller list into the larger
        par[a] = b
        for k in pend[a]:
            if ans[k]:
                continue
            x, y = qs[k]
            if find(x) == b and find(y) == b:
                ans[k] = w                     # u and v just met: this road is the bottleneck
            else:
                pend[b].append(k)
        pend[a] = []
    print(sum(ans))

main()
'''
T5_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

vector<int> par;
int find(int x) { while (par[x] != x) x = par[x] = par[par[x]]; return x; }

int main() {
    int n, m, q; long long s;
    scanf("%d %d %d %lld", &n, &m, &q, &s);
    long long x = s;
    auto nxt = [&]() { x = x * 48271 % 2147483647; return x; };
    vector<array<long long, 3>> es(m);          // (w, u, v)
    vector<pair<int, int>> qs(q);
    for (auto &e : es) {
        if (s == 0) scanf("%lld %lld %lld", &e[1], &e[2], &e[0]);
        else { e[1] = nxt() % n + 1; e[2] = nxt() % n + 1; e[0] = nxt() % 1000000000 + 1; }
    }
    for (auto &[u, v] : qs) {
        if (s == 0) scanf("%d %d", &u, &v);
        else { u = nxt() % n + 1; v = (u + nxt() % (n - 1)) % n + 1; }
    }
    par.resize(n + 1); iota(par.begin(), par.end(), 0);
    vector<vector<int>> pend(n + 1);
    for (int k = 0; k < q; k++) { pend[qs[k].first].push_back(k); pend[qs[k].second].push_back(k); }
    vector<long long> ans(q, 0);
    sort(es.rbegin(), es.rend());               // heaviest roads first
    for (auto [w, u, v] : es) {
        int a = find(u), b = find(v);
        if (a == b) continue;
        if (pend[a].size() > pend[b].size()) swap(a, b);
        par[a] = b;
        for (int k : pend[a]) {
            if (ans[k]) continue;
            if (find(qs[k].first) == b && find(qs[k].second) == b) ans[k] = w;
            else pend[b].push_back(k);
        }
        vector<int>().swap(pend[a]);
    }
    printf("%lld\n", accumulate(ans.begin(), ans.end(), 0LL));
}
'''
t5 = output(2, "Trucks", "Kruskal order, DSU, small-to-large merging",
    "A country has $n$ towns and $m$ two-way roads. Road $i$ joins towns $u_i$ and $v_i$ and has a weight limit $w_i$: a truck heavier than $w_i$ may not use it. "
    "You are asked $Q$ questions. Each gives two different towns $u$ and $v$: what is the heaviest truck that can drive from $u$ to $v$? That is the largest $W$ such that some route from $u$ to $v$ uses only roads with limit at least $W$. "
    "If no route exists at all, the answer to that question is 0. Print the sum of all $Q$ answers.\n\n"
    "**Input.** The first line holds $n$, $m$, $Q$ and $S$. If $S = 0$, the next $m$ lines hold $u_i\\ v_i\\ w_i$ and the next $Q$ lines hold a question $u\\ v$. "
    "If $S > 0$, the roads are generated first, each as $u = \\text{next()} \\bmod n + 1$, then $v = \\text{next()} \\bmod n + 1$, then $w = \\text{next()} \\bmod 10^9 + 1$ (a road may join a town to itself; it never helps). "
    "Then each question is generated as $u = \\text{next()} \\bmod n + 1$ and $v = (u + \\text{next()} \\bmod (n - 1)) \\bmod n + 1$, which is never equal to $u$.\n\n"
    "**Output.** One number: the sum of the answers.\n\n"
    "**Limits.** $2 \\le n \\le 2 \\times 10^5$, $1 \\le m \\le 3 \\times 10^5$, $1 \\le Q \\le 2 \\times 10^5$, $1 \\le w_i \\le 10^9$.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (8 points): $n \\le 8$, data in full. 2 (12 points): $n, m, Q \\le 2000$. 3 (20 points): $Q \\le 10$. 4 (25 points): $n, m, Q \\le 5 \\times 10^4$. 5 (35 points): no extra limits.\n\n"
    "**Sample 1.** Input:\n\n" + code_block("6 5 4 0\n" + "\n".join(f"{u} {v} {w}" for u, v, w in SE5) + "\n" + "\n".join(f"{u} {v}" for u, v in SQ5)) + "\n\n"
    f"Output: {S5ans}. The answers are {seqtxt(S5each)}: from 1 to 4 the best route is 1, 2, 3, 4 with limits 7, 4, 9, so 4; towns 4 and 6 are not connected, so 0.\n\n"
    "**Sample 2.** Input:\n\n" + code_block("5 6 3 13") + "\n\n"
    "The generated roads are " + "; ".join(f"{u}–{v} ({w})" for u, v, w in GE5) + ", and the questions are " + "; ".join(f"{u} to {v}" for u, v in GQ5) + f". The answers are {seqtxt(G5each)}, so the output is {G5ans}.",
    t5_tests, 100,
    "Add the roads from heaviest to lightest, as in Kruskal's algorithm, joining towns with a union-find structure. The answer to a question is the limit of the road at the moment its two towns first land in the same group. To spot that moment for every question at once, keep each group's open questions in a list and always merge the shorter list into the longer one.",
    ["Subtask 2: for one question, add roads heaviest first and stop when $u$ and $v$ join. That is $O(m)$ per question, $O(Qm)$ in all, which is fine for 2000 by 2000 and also for subtask 3.",
     "Why this is right: when $u$ and $v$ first join after adding all roads with limit at least $W$, every route using only those roads works for a truck of weight $W$. Before that moment no route exists with a larger limit, so $W$ is the best.",
     "To answer all questions in one pass, store each question at both of its towns. Each union-find group keeps the list of questions with at least one town inside it.",
     "When two groups merge through a road of limit $w$, walk through the questions of the smaller list. A question whose two towns are now in the merged group is answered with $w$; the others move to the larger list.",
     "Small-to-large: a question moves only when its list is the smaller one, so the list holding it at least doubles each time. A question moves at most $\\log_2 Q$ times, giving about $O((m + Q) \\log n)$ in all, plus the sort.",
     "Another full solution: build the maximum spanning tree and answer each question with the smallest edge on its tree path, using binary lifting as in Day 1's Roads."],
    f"Sample 1 check: an exhaustive search that tries every limit and runs a search over the roads gives the same answers {seqtxt(S5each)}. "
    "The answers to the large tests were checked against the one-question-at-a-time method on the smaller tests. A road that joins a town to itself never changes a group, so it is simply skipped.",
    "Answering a question the first time one of its towns joins any group, instead of when both towns are in the same group. "
    "Another is printing the answers one by one; the task asks only for their sum, which reaches about $2 \\times 10^{14}$, so use 64-bit integers. Remember that a question with no route adds 0.",
    [("Python", T5_PY), ("C++", T5_CPP)], points=[8, 12, 20, 25, 35])

# ======================= Task 3 "Shelves": windows with max - min <= K =======================
def heights(n, s, v, a=None):
    if s == 0: return a
    g = gen(s); return [next(g) % v + 1 for _ in range(n)]

def shelves_fast(a, k):
    mx, mn = deque(), deque(); lo = 0; tot = 0
    for i, x in enumerate(a):
        while mx and a[mx[-1]] <= x: mx.pop()
        mx.append(i)
        while mn and a[mn[-1]] >= x: mn.pop()
        mn.append(i)
        while a[mx[0]] - a[mn[0]] > k:
            lo += 1
            if mx[0] < lo: mx.popleft()
            if mn[0] < lo: mn.popleft()
        tot += i - lo + 1
    return tot

def shelves_brute(a, k):
    tot = 0
    for l in range(len(a)):
        hi = lo = a[l]
        for r in range(l, len(a)):
            hi = max(hi, a[r]); lo = min(lo, a[r])
            if hi - lo <= k: tot += 1
    return tot

def t6_test(n, k, s, v, a=None, note=None):
    A = heights(n, s, v, a); assert len(A) == n
    ans = shelves_fast(A, k)
    if n <= 3000: assert shelves_brute(A, k) == ans
    if k == 0:
        runs, prev, ln = 0, None, 0
        for x in A:
            ln = ln + 1 if x == prev else 1; prev = x; runs += ln
        assert runs == ans
    inp = f"{n} {k} {s} {v}" + ("\n" + " ".join(map(str, A)) if s == 0 else "")
    return inp, ans, note

S6, S6k = [4, 6, 5, 9, 8, 8], 2
S6ans = shelves_fast(S6, S6k); assert shelves_brute(S6, S6k) == S6ans
G6 = heights(8, 31, 10); G6ans = shelves_fast(G6, 3); assert shelves_brute(G6, 3) == G6ans
X6 = [R.randint(1, 9) for _ in range(10)]
t6_tests = [
    t6_test(10, 3, 0, 0, X6, "Subtask 1: n ≤ 10, data in full"),
    t6_test(3000, 25000000, 112358, 100000000, note="Subtask 2: n ≤ 3000"),
    t6_test(1000000, 0, 132134, 3, note="Subtask 3: K = 0"),
    t6_test(200000, 900, 213455, 1000, note="Subtask 4: n ≤ 200 000"),
    t6_test(1000000, 990000000, 345589, 1000000000, note="Subtask 5: n ≤ 1 000 000"),
]
T6_PY = r'''
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, k, s, v = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    if s == 0:
        a = [int(t) for t in data[4:4 + n]]
    else:
        x, a = s, []
        for _ in range(n):
            x = x * 48271 % 2147483647
            a.append(x % v + 1)
    mx, mn = deque(), deque()        # positions; heights fall along mx and rise along mn
    lo, total = 0, 0
    for i, h in enumerate(a):
        while mx and a[mx[-1]] <= h:
            mx.pop()
        mx.append(i)
        while mn and a[mn[-1]] >= h:
            mn.pop()
        mn.append(i)
        while a[mx[0]] - a[mn[0]] > k:   # window too uneven: move its left end
            lo += 1
            if mx[0] < lo:
                mx.popleft()
            if mn[0] < lo:
                mn.popleft()
        total += i - lo + 1              # every window ending at i that starts at lo or later
    print(total)

main()
'''
T6_CPP = r'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n; long long k, s, v;
    scanf("%d %lld %lld %lld", &n, &k, &s, &v);
    vector<long long> a(n);
    long long x = s;
    for (auto &h : a) {
        if (s == 0) scanf("%lld", &h);
        else { x = x * 48271 % 2147483647; h = x % v + 1; }
    }
    deque<int> mx, mn;               // positions; heights fall along mx and rise along mn
    int lo = 0; long long total = 0;
    for (int i = 0; i < n; i++) {
        while (!mx.empty() && a[mx.back()] <= a[i]) mx.pop_back();
        mx.push_back(i);
        while (!mn.empty() && a[mn.back()] >= a[i]) mn.pop_back();
        mn.push_back(i);
        while (a[mx.front()] - a[mn.front()] > k) {
            lo++;
            if (mx.front() < lo) mx.pop_front();
            if (mn.front() < lo) mn.pop_front();
        }
        total += i - lo + 1;
    }
    printf("%lld\n", total);
}
'''
S6win = [(l, r) for l in range(len(S6)) for r in range(l, len(S6)) if max(S6[l:r + 1]) - min(S6[l:r + 1]) <= S6k]
t6 = output(3, "Shelves", "Two pointers with monotonic deques",
    "A library has $n$ shelves in a row with heights $a_1, \\ldots, a_n$. A display uses a block of shelves next to each other, from shelf $l$ to shelf $r$ ($l \\le r$). "
    "A block looks tidy when its tallest and shortest shelves differ by at most $K$. How many tidy blocks are there?\n\n"
    "**Input.** The first line holds $n$, $K$, $S$ and $V$. If $S = 0$, the second line holds $a_1, \\ldots, a_n$ ($V$ is then 0 and unused). "
    "If $S > 0$, the heights are generated in order: $a_i = \\text{next()} \\bmod V + 1$.\n\n"
    "**Output.** One number: the count of tidy blocks.\n\n"
    "**Limits.** $1 \\le n \\le 10^6$, $0 \\le K \\le 10^9$, $1 \\le a_i \\le 10^9$. The answer can be about $5 \\times 10^{11}$.\n\n" + GEN_TEXT + "\n\n"
    "**Subtasks.** 1 (10 points): $n \\le 10$, data in full. 2 (15 points): $n \\le 3000$. 3 (20 points): $K = 0$. 4 (25 points): $n \\le 2 \\times 10^5$. 5 (30 points): $n \\le 10^6$.\n\n"
    "**Sample 1.** Input:\n\n" + code_block(f"6 {S6k} 0 0\n" + " ".join(map(str, S6))) + "\n\n"
    f"Output: {S6ans}. The six single shelves are tidy, and so are " + ", ".join(f"{l + 1}–{r + 1}" for l, r in S6win if r > l) + ".\n\n"
    "**Sample 2.** Input:\n\n" + code_block("8 3 31 10") + "\n\n"
    f"The heights are {seqtxt(G6)}. Output: {G6ans}.",
    t6_tests, 100,
    "If a block is tidy, every smaller block inside it is tidy too. So for each right end $r$ the tidy blocks are exactly those starting at some $l \\ge \\text{lo}(r)$, and $\\text{lo}(r)$ never moves left as $r$ grows. Move two pointers and keep the window's maximum and minimum in two monotonic deques, for $O(n)$ in all.",
    ["Subtask 2: fix the left end, extend the right end one shelf at a time and keep a running maximum and minimum. Count while the gap is at most $K$. This is $O(n^2)$.",
     "Subtask 3 ($K = 0$): a tidy block is a run of equal heights. A run of length $L$ ends a new tidy block at each of its $L$ shelves in turn, so add the current run length at every shelf.",
     "Full task: for each right end $r$ let $\\text{lo}$ be the smallest left end that makes the block tidy. Then the blocks ending at $r$ number $r - \\text{lo} + 1$. When $r$ moves right, a block can only get less tidy, so lo only moves right.",
     "To check the gap quickly, keep a deque of positions whose heights go down (front is the window's tallest shelf) and another whose heights go up (front is the shortest). A new shelf removes from the back every position it beats, since that position can never be the tallest (or shortest) again.",
     "While the front heights differ by more than $K$, move lo right and drop deque fronts that fall out of the window. Each position enters and leaves each deque once, so all of this is $O(n)$."],
    f"Sample 1 check: listing every block by hand gives {S6ans}, and so does the $O(n^2)$ method. In subtask 3 the deque answer was checked against the run-length count. "
    "A size check: there are $n(n+1)/2$ blocks in total, so the answer can never be larger than that.",
    "Counting with a 32-bit integer: test 5 has an answer far above $2^{31}$. "
    "Another trap is moving lo past a position but forgetting to remove it from the front of a deque, which leaves a shelf outside the window deciding the gap.",
    [("Python", T6_PY), ("C++", T6_CPP)], points=[10, 15, 20, 25, 30])

problems = [t4, t5, t6]
for q in problems: run_programs(f"IOI Day 2 task {q['n']}", q)

save("content/mocks/ioi/ioi-mock-1-day-2.json", {
    "id": "ioi-mock-1-day-2", "competition": "ioi", "title": "IOI Mock 1, Day 2",
    "description": "Three original tasks in the IOI format: fewest walls to break in a grid, the heaviest truck between two towns, and counting tidy blocks of shelves. 5 hours, 300 points, each task split into five subtasks, every test input on the page.",
    "minutes": 300, "sitting": 2,
    "instructions": [
        "3 tasks, 5 hours, 300 points in all. Each task is worth 100 points, split into 5 subtasks that get harder.",
        "On the real IOI you submit code and a judge runs it on hidden tests for each subtask. Here each subtask shows one test input: run your own program on it and type what it prints. A correct output earns that subtask's points.",
        "Small subtasks give the data in full. Large ones give only a seed, and your program builds the data with the generator in the statement, so a slow program will not finish them. Aim for every test to run in a few seconds.",
        "A partial idea still scores: a slow but correct program earns the small subtasks, just as at the IOI.",
        "Use any programming language and your own editor. Work alone, without AI tools or anyone else's code. After you finish, every task shows its key idea and a full program in Python and in C++.",
    ],
    "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
    "problems": problems})
