"""Python solutions for the CSES sorting and searching twins, tested against brute force on 2026-12-16."""
S = {}
S["1621"] = r'''import sys
data = sys.stdin.read().split()
print(len(set(data[1:])))'''
S["1084"] = r'''import sys
data = sys.stdin.read().split()
n, m, k = int(data[0]), int(data[1]), int(data[2])
a = sorted(map(int, data[3:3 + n])); b = sorted(map(int, data[3 + n:3 + n + m]))
i = j = matched = 0
while i < n and j < m:
    if b[j] < a[i] - k: j += 1          # flat too small for anyone left
    elif b[j] > a[i] + k: i += 1        # nobody left fits this applicant
    else: matched += 1; i += 1; j += 1
print(matched)'''
S["1090"] = r'''import sys
data = sys.stdin.read().split()
n, x = int(data[0]), int(data[1])
p = sorted(map(int, data[2:2 + n]))
i, j, gondolas = 0, n - 1, 0
while i <= j:
    if i < j and p[i] + p[j] <= x:
        i += 1                         # lightest rides with the heaviest
    j -= 1; gondolas += 1
print(gondolas)'''
S["1091"] = r'''import sys
from bisect import bisect_right
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
h = sorted(map(int, data[2:2 + n]))
t = list(map(int, data[2 + n:2 + n + m]))
parent = list(range(n + 1))          # parent[i+1] leads to the nearest unsold ticket at or left of i
def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]; i = parent[i]
    return i
out = []
for c in t:
    i = find(bisect_right(h, c))       # slot 0 means "nothing left"
    if i == 0: out.append(-1)
    else:
        out.append(h[i - 1]); parent[i] = i - 1   # sell it: point past it
print("\n".join(map(str, out)))'''
S["1619"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]; events = []
for i in range(n):
    events.append((data[1 + 2 * i], 1)); events.append((data[2 + 2 * i], -1))
events.sort()
now = best = 0
for _, d in events:
    now += d; best = max(best, now)
print(best)'''
S["1629"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]
movies = sorted(zip(data[2::2], data[1::2]))     # (end, start), earliest end first
free_at = count = 0
for end, start in movies:
    if start >= free_at:
        count += 1; free_at = end
print(count)'''
S["1640"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, x = data[0], data[1]; a = data[2:2 + n]
where = {}
for i, v in enumerate(a):
    if x - v in where:
        print(where[x - v] + 1, i + 1); break
    where[v] = i
else:
    print("IMPOSSIBLE")'''
S["1643"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
a = data[1:]
best = cur = a[0]
for v in a[1:]:
    cur = max(v, cur + v)        # start fresh, or extend the best run ending here
    best = max(best, cur)
print(best)'''
S["1074"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
p = sorted(data[1:])
m = p[len(p) // 2]               # a median minimises total distance
print(sum(abs(v - m) for v in p))'''
S["2183"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
reach = 1                         # every sum below `reach` can be made
for c in sorted(data[1:]):
    if c > reach: break
    reach += c
print(reach)'''
S["2216"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]; pos = [0] * (n + 2)
for i, v in enumerate(data[1:1 + n]): pos[v] = i
rounds = 1 + sum(1 for k in range(1, n) if pos[k + 1] < pos[k])
print(rounds)'''
S["2217"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, m = data[0], data[1]
a = [0] + data[2:2 + n]; pos = [0] * (n + 2)
for i in range(1, n + 1): pos[a[i]] = i
pos[0] = 0; pos[n + 1] = n + 1           # sentinels: never a break
def bad(k): return 1 if 1 <= k < n and pos[k + 1] < pos[k] else 0
rounds = 1 + sum(bad(k) for k in range(1, n))
out = []; idx = 2 + n
for _ in range(m):
    i, j = data[idx], data[idx + 1]; idx += 2
    x, y = a[i], a[j]
    pairs = {x - 1, x, y - 1, y}           # only these neighbour pairs can change
    rounds -= sum(bad(k) for k in pairs)
    a[i], a[j] = y, x; pos[x], pos[y] = j, i
    rounds += sum(bad(k) for k in pairs)
    out.append(rounds)
print("\n".join(map(str, out)))'''
S["1141"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
a = data[1:]
last = {}; left = best = 0
for i, v in enumerate(a):
    if v in last and last[v] >= left:
        left = last[v] + 1            # drop everything up to the earlier copy
    last[v] = i
    best = max(best, i - left + 1)
print(best)'''
S["1073"] = r'''import sys
from bisect import bisect_right
data = list(map(int, sys.stdin.read().split()))
tops = []                             # tower tops, kept in increasing order
for k in data[1:]:
    i = bisect_right(tops, k)         # smallest top strictly bigger than k
    if i == len(tops): tops.append(k)
    else: tops[i] = k
print(len(tops))'''
S["1163"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
x, n = data[0], data[1]; p = data[2:2 + n]
pts = sorted(set(p + [0, x]))
prv = {}; nxt = {}
for a, b in zip(pts, pts[1:]): nxt[a] = b; prv[b] = a
best = max(b - a for a, b in zip(pts, pts[1:]))
ans = [0] * n
for i in range(n - 1, -1, -1):        # remove lights in reverse order
    ans[i] = best
    v = p[i]; a, b = prv[v], nxt[v]
    nxt[a] = b; prv[b] = a
    best = max(best, b - a)
print(*ans)'''
S["2162"] = r'''from collections import deque
n = int(input())
d = deque(range(1, n + 1)); out = []
while d:
    d.rotate(-1)                      # skip one child
    out.append(d.popleft())           # remove the next
print(*out)'''
S["2163"] = r'''import sys
n, k = map(int, sys.stdin.readline().split())
size = 1
while size < n: size *= 2
tree = [0] * (n + 1)                  # Fenwick tree: 1 = still in the circle
for i in range(1, n + 1):
    tree[i] += 1
    j = i + (i & -i)
    if j <= n: tree[j] += tree[i]
def kth(t):                           # position of the t-th child still in
    pos = 0; step = size
    while step:
        if pos + step <= n and tree[pos + step] < t:
            pos += step; t -= tree[pos]
        step //= 2
    return pos + 1
def remove(i):
    while i <= n: tree[i] -= 1; i += i & -i
out = []; left = n; cur = 0             # cur = index (0-based) among those left
for _ in range(n):
    cur = (cur + k) % left
    p = kth(cur + 1); out.append(p); remove(p); left -= 1
print(*out)'''
S["2168"] = r'''import sys
from collections import Counter
data = list(map(int, sys.stdin.read().split()))
n = data[0]; r = [(data[1 + 2 * i], data[2 + 2 * i], i) for i in range(n)]
same = Counter((l, rr) for l, rr, _ in r)
order = sorted(r, key=lambda t: (t[0], -t[1]))
contains = [0] * n; inside = [0] * n
mx = -1
for l, rr, i in order:                  # earlier ones start no later
    if mx >= rr: inside[i] = 1
    mx = max(mx, rr)
mn = float("inf")
for l, rr, i in reversed(order):        # later ones start no earlier
    if mn <= rr: contains[i] = 1
    mn = min(mn, rr)
for l, rr, i in r:
    if same[(l, rr)] > 1: contains[i] = inside[i] = 1
print(*contains); print(*inside)'''
S["2169"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]; r = [(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)]
ys = sorted(set(b for _, b in r)); rank = {v: i + 1 for i, v in enumerate(ys)}; M = len(ys)
def count(order_key, want_small):
    tree = [0] * (M + 1); res = [0] * n
    def add(i, v):
        while i <= M: tree[i] += v; i += i & -i
    def pre(i):
        s = 0
        while i > 0: s += tree[i]; i -= i & -i
        return s
    idx = sorted(range(n), key=order_key); seen = 0; g = 0
    while g < n:                            # handle identical ranges as one group
        h = g
        while h < n and r[idx[h]] == r[idx[g]]: h += 1
        k = rank[r[idx[g]][1]]
        got = pre(k) if want_small else seen - pre(k - 1)
        for t in range(g, h): res[idx[t]] = got + (h - g - 1)
        add(k, h - g); seen += h - g; g = h
    return res
contains = count(lambda i: (-r[i][0], r[i][1]), True)    # later start, earlier end
inside = count(lambda i: (r[i][0], -r[i][1]), False)     # earlier start, later end
print(*contains); print(*inside)'''
S["1164"] = r'''import sys, heapq
data = list(map(int, sys.stdin.read().split()))
n = data[0]
cust = sorted((data[1 + 2 * i], data[2 + 2 * i], i) for i in range(n))
busy = []; free = []; room = [0] * n; rooms = 0
for a, b, i in cust:
    while busy and busy[0][0] < a:          # rooms whose guests left before today
        heapq.heappush(free, heapq.heappop(busy)[1])
    if free: r = heapq.heappop(free)
    else: rooms += 1; r = rooms
    room[i] = r; heapq.heappush(busy, (b, r))
print(rooms); print(*room)'''
S["1620"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, t = data[0], data[1]; k = data[2:2 + n]
lo, hi = 0, min(k) * t                       # hi surely works: fastest machine alone
while lo < hi:
    mid = (lo + hi) // 2
    if sum(mid // v for v in k) >= t: hi = mid
    else: lo = mid + 1
print(lo)'''
S["1630"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]; a = data[1::2][:n]; d = data[2::2][:n]
time = reward = 0
for dur in sorted(a):                        # shortest first
    time += dur; reward -= time
print(reward + sum(d))'''
S["1631"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
t = data[1:]
print(max(sum(t), 2 * max(t)))'''
S["1641"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, x = data[0], data[1]
a = sorted((v, i + 1) for i, v in enumerate(data[2:2 + n]))
def solve():
    for i in range(n):
        lo, hi = i + 1, n - 1; need = x - a[i][0]
        while lo < hi:
            s = a[lo][0] + a[hi][0]
            if s == need: return a[i][1], a[lo][1], a[hi][1]
            if s < need: lo += 1
            else: hi -= 1
    return None
ans = solve()
print(*ans) if ans else print("IMPOSSIBLE")'''
S["1642"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, x = data[0], data[1]; a = data[2:2 + n]
def solve():
    pairs = {}                                # sum -> a pair (i, j) with i < j < current b
    for b in range(n):
        for c in range(b + 1, n):
            need = x - a[b] - a[c]
            if need in pairs:
                i, j = pairs[need]
                return i + 1, j + 1, b + 1, c + 1
        for i in range(b):                     # now pairs ending at b become usable
            pairs.setdefault(a[i] + a[b], (i, b))
    return None
ans = solve()
print(*ans) if ans else print("IMPOSSIBLE")'''
S["1645"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
a = data[1:]; stack = []; out = []
for i, v in enumerate(a):
    while stack and a[stack[-1]] >= v: stack.pop()   # those can never be the answer again
    out.append(stack[-1] + 1 if stack else 0)
    stack.append(i)
print(*out)'''
S["1660"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, x = data[0], data[1]; a = data[2:2 + n]
left = s = count = 0
for right, v in enumerate(a):
    s += v
    while s > x: s -= a[left]; left += 1          # all values positive: shrink from the left
    if s == x: count += 1
print(count)'''
S["1661"] = r'''import sys
from collections import defaultdict
data = list(map(int, sys.stdin.read().split()))
n, x = data[0], data[1]
seen = defaultdict(int); seen[0] = 1; s = count = 0
for v in data[2:2 + n]:
    s += v
    count += seen[s - x]                          # earlier prefix sums that leave exactly x
    seen[s] += 1
print(count)'''
S["1662"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]
seen = [0] * n; seen[0] = 1; s = count = 0
for v in data[1:1 + n]:
    s = (s + v) % n
    count += seen[s]                              # same remainder: the gap is divisible by n
    seen[s] += 1
print(count)'''
S["1085"] = r'''import sys
data = list(map(int, sys.stdin.read().split()))
n, k = data[0], data[1]; a = data[2:2 + n]
def parts(limit):
    cnt, s = 1, 0
    for v in a:
        if s + v > limit: cnt += 1; s = v
        else: s += v
    return cnt
lo, hi = max(a), sum(a)
while lo < hi:
    mid = (lo + hi) // 2
    if parts(mid) <= k: hi = mid
    else: lo = mid + 1
print(lo)'''
S["1632"] = r'''import sys
from bisect import bisect_right, insort
data = list(map(int, sys.stdin.read().split()))
n, k = data[0], data[1]
movies = sorted(zip(data[3::2][:n], data[2::2][:n]))    # (end, start)
free = [0] * k                                       # when each member is free, sorted
count = 0
for end, start in movies:
    i = bisect_right(free, start)                    # members free by `start`
    if i:
        free.pop(i - 1)                              # the one free latest: least waste
        insort(free, end); count += 1
print(count)'''
S["1644"] = r'''import sys
from collections import deque
data = list(map(int, sys.stdin.read().split()))
n, a, b = data[0], data[1], data[2]; x = data[3:3 + n]
pre = [0]
for v in x: pre.append(pre[-1] + v)
best = -float("inf"); window = deque()                # indices of small prefix sums
for r in range(a, n + 1):
    j = r - a                                         # newest allowed left end
    while window and pre[window[-1]] >= pre[j]: window.pop()
    window.append(j)
    if window[0] < r - b: window.popleft()            # too far back
    best = max(best, pre[r] - pre[window[0]])
print(best)'''
