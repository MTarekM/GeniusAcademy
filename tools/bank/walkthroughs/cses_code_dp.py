"""Python solutions for the CSES dynamic programming twins, each tested against brute force or worked samples on 2026-12-15."""
S = {}
S["1633"] = r'''import sys
MOD = 10**9 + 7
n = int(sys.stdin.readline())
ways = [0] * (n + 1)
ways[0] = 1                      # one way to make 0: throw nothing
for s in range(1, n + 1):
    ways[s] = sum(ways[s - d] for d in range(1, 7) if s - d >= 0) % MOD
print(ways[n])'''
S["1634"] = r'''import sys
n, x = map(int, sys.stdin.readline().split())
coins = list(map(int, sys.stdin.readline().split()))
INF = float("inf")
best = [0] + [INF] * x           # best[s] = fewest coins that make s
for s in range(1, x + 1):
    for c in coins:
        if c <= s and best[s - c] + 1 < best[s]:
            best[s] = best[s - c] + 1
print(best[x] if best[x] < INF else -1)'''
S["1635"] = r'''import sys
MOD = 10**9 + 7
n, x = map(int, sys.stdin.readline().split())
coins = list(map(int, sys.stdin.readline().split()))
ways = [1] + [0] * x             # ordered: the last coin can be any coin
for s in range(1, x + 1):
    ways[s] = sum(ways[s - c] for c in coins if c <= s) % MOD
print(ways[x])'''
S["1636"] = r'''import sys
MOD = 10**9 + 7
n, x = map(int, sys.stdin.readline().split())
coins = list(map(int, sys.stdin.readline().split()))
ways = [1] + [0] * x
for c in coins:                  # coins in the outer loop: each set counted once
    for s in range(c, x + 1):
        ways[s] = (ways[s] + ways[s - c]) % MOD
print(ways[x])'''
S["1637"] = r'''import sys
n = int(sys.stdin.readline())
steps = [0] * (n + 1)
for v in range(1, n + 1):
    steps[v] = 1 + min(steps[v - int(d)] for d in str(v) if d != "0")
print(steps[n])'''
S["1638"] = r'''import sys
MOD = 10**9 + 7
data = sys.stdin.read().split()
n = int(data[0]); grid = data[1:1 + n]
ways = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if grid[i][j] == "*":
            continue             # a trap: no path may enter it
        if i == 0 and j == 0:
            ways[i][j] = 1
        else:
            ways[i][j] = ((ways[i - 1][j] if i else 0) + (ways[i][j - 1] if j else 0)) % MOD
print(ways[n - 1][n - 1])'''
S["1158"] = r'''import sys
data = sys.stdin.buffer.read().split()
n, x = int(data[0]), int(data[1])
price = list(map(int, data[2:2 + n])); pages = list(map(int, data[2 + n:2 + 2 * n]))
best = [0] * (x + 1)             # best[m] = most pages for at most m money
for h, s in zip(price, pages):
    for m in range(x, h - 1, -1):  # go down so each book is used at most once
        if best[m - h] + s > best[m]:
            best[m] = best[m - h] + s
print(best[x])'''
S["1746"] = r'''import sys
MOD = 10**9 + 7
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1]); a = list(map(int, data[2:2 + n]))
cur = [0] * (m + 2)              # cur[v] = ways so far with the last value v
for v in range(1, m + 1):
    cur[v] = 1 if a[0] in (0, v) else 0
for i in range(1, n):
    nxt = [0] * (m + 2)
    for v in range(1, m + 1):
        if a[i] in (0, v):
            nxt[v] = (cur[v - 1] + cur[v] + cur[v + 1]) % MOD
    cur = nxt
print(sum(cur) % MOD)'''
S["2413"] = r'''import sys
MOD = 10**9 + 7
data = sys.stdin.read().split()
t = int(data[0]); qs = list(map(int, data[1:1 + t]))
N = max(qs)
split = [0] * (N + 1); joined = [0] * (N + 1)   # top row: two width-1 pieces / one width-2 piece
split[1] = joined[1] = 1
for h in range(2, N + 1):
    split[h] = (4 * split[h - 1] + joined[h - 1]) % MOD
    joined[h] = (split[h - 1] + 2 * joined[h - 1]) % MOD
print("\n".join(str((split[h] + joined[h]) % MOD) for h in qs))'''
S["1639"] = r'''import sys
a = sys.stdin.readline().strip(); b = sys.stdin.readline().strip()
prev = list(range(len(b) + 1))   # distance from "" to each prefix of b
for i in range(1, len(a) + 1):
    cur = [i] + [0] * len(b)
    for j in range(1, len(b) + 1):
        cur[j] = min(prev[j] + 1,                    # delete a[i-1]
                     cur[j - 1] + 1,                 # insert b[j-1]
                     prev[j - 1] + (a[i - 1] != b[j - 1]))  # keep or replace
    prev = cur
print(prev[len(b)])'''
S["1744"] = r'''import sys
a, b = map(int, sys.stdin.readline().split())
INF = 10**9
cuts = [[INF] * (b + 1) for _ in range(a + 1)]
for w in range(1, a + 1):
    for h in range(1, b + 1):
        if w == h:
            cuts[w][h] = 0       # already a square
            continue
        best = INF
        for k in range(1, w):    # vertical cut
            best = min(best, cuts[k][h] + cuts[w - k][h] + 1)
        for k in range(1, h):    # horizontal cut
            best = min(best, cuts[w][k] + cuts[w][h - k] + 1)
        cuts[w][h] = best
print(cuts[a][b])'''
S["1745"] = r'''import sys
data = sys.stdin.read().split()
n = int(data[0]); coins = list(map(int, data[1:1 + n]))
reach = 1                        # bit s is on when sum s can be made
for c in coins:
    reach |= reach << c
sums = [s for s in range(1, sum(coins) + 1) if reach >> s & 1]
print(len(sums)); print(*sums)'''
S["1097"] = r'''import sys
data = sys.stdin.read().split()
n = int(data[0]); x = list(map(int, data[1:1 + n]))
# diff[i][j] = (mover's total) - (other's total) on x[i..j] with best play
diff = [[0] * n for _ in range(n)]
for i in range(n - 1, -1, -1):
    diff[i][i] = x[i]
    for j in range(i + 1, n):
        diff[i][j] = max(x[i] - diff[i + 1][j], x[j] - diff[i][j - 1])
print((sum(x) + diff[0][n - 1]) // 2)'''
S["1093"] = r'''import sys
MOD = 10**9 + 7
n = int(sys.stdin.readline())
total = n * (n + 1) // 2
if total % 2:
    print(0)
else:
    half = total // 2
    ways = [1] + [0] * half      # subsets of 1..n with each sum
    for k in range(1, n + 1):
        for s in range(half, k - 1, -1):
            ways[s] = (ways[s] + ways[s - k]) % MOD
    print(ways[half] * pow(2, MOD - 2, MOD) % MOD)   # each split counted twice'''
S["1145"] = r'''import sys
from bisect import bisect_left
data = sys.stdin.read().split()
n = int(data[0])
tails = []                       # tails[k] = smallest end of an increasing run of length k+1
for v in map(int, data[1:1 + n]):
    k = bisect_left(tails, v)
    if k == len(tails):
        tails.append(v)
    else:
        tails[k] = v
print(len(tails))'''
S["1140"] = r'''import sys
from bisect import bisect_left
data = sys.stdin.buffer.read().split()
n = int(data[0])
jobs = sorted((int(data[2 + 3 * i]), int(data[1 + 3 * i]), int(data[3 + 3 * i])) for i in range(n))  # (end, start, reward)
ends = [e for e, _, _ in jobs]
best = [0] * (n + 1)             # best[i] = most money using the first i jobs by end day
for i, (e, s, p) in enumerate(jobs):
    k = bisect_left(ends, s)     # jobs that end before day s
    best[i + 1] = max(best[i], best[k] + p)
print(best[n])'''
S["1653"] = r'''import sys
data = sys.stdin.read().split()
n, x = int(data[0]), int(data[1]); w = list(map(int, data[2:2 + n]))
# for each set of people: (fewest rides, smallest load of the last ride)
best = [(n + 1, 0)] * (1 << n)
best[0] = (1, 0)
for mask in range(1 << n):
    rides, load = best[mask]
    for i in range(n):
        if mask >> i & 1:
            continue
        nxt = mask | 1 << i
        cand = (rides, load + w[i]) if load + w[i] <= x else (rides + 1, w[i])
        if cand < best[nxt]:
            best[nxt] = cand
print(best[(1 << n) - 1][0])'''
S["2181"] = r'''import sys
MOD = 10**9 + 7
n, m = map(int, sys.stdin.readline().split())
# go column by column; a mask says which cells of the column are already filled
# by horizontal tiles sticking in from the left
def fill(row, cur, nxt, out, ways):
    if row == n:
        out[nxt] = (out.get(nxt, 0) + ways) % MOD
        return
    if cur >> row & 1:
        fill(row + 1, cur, nxt, out, ways)
        return
    fill(row + 1, cur, nxt | 1 << row, out, ways)          # horizontal tile into next column
    if row + 1 < n and not cur >> (row + 1) & 1:
        fill(row + 2, cur, nxt, out, ways)                  # vertical tile
dp = {0: 1}
for _ in range(m):
    out = {}
    for mask, ways in dp.items():
        fill(0, mask, 0, out, ways)
    dp = out
print(dp.get(0, 0))'''
S["2220"] = r'''import sys
from functools import lru_cache
def count(limit):
    # numbers from 0 to limit with no two equal adjacent digits
    if limit < 0:
        return 0
    s = str(limit)
    @lru_cache(None)
    def go(pos, prev, tight, started):
        if pos == len(s):
            return 1
        top = int(s[pos]) if tight else 9
        total = 0
        for d in range(top + 1):
            if started and d == prev:
                continue
            now = started or d != 0
            total += go(pos + 1, d if now else -1, tight and d == top, now)
        return total
    return go(0, -1, True, False)
a, b = map(int, sys.stdin.readline().split())
print(count(b) - count(a - 1))'''
S["1748"] = r'''import sys
MOD = 10**9 + 7
data = sys.stdin.buffer.read().split()
n = int(data[0]); x = list(map(int, data[1:1 + n]))
rank = {v: i + 1 for i, v in enumerate(sorted(set(x)))}
tree = [0] * (len(rank) + 1)     # Fenwick tree over values
def add(i, v):
    while i < len(tree):
        tree[i] = (tree[i] + v) % MOD; i += i & -i
def prefix(i):
    s = 0
    while i > 0:
        s += tree[i]; i -= i & -i
    return s % MOD
total = 0
for v in x:
    r = rank[v]
    ending_here = (1 + prefix(r - 1)) % MOD   # start here, or extend a smaller value
    add(r, ending_here)
    total = (total + ending_here) % MOD
print(total)'''
