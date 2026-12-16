"""Python solutions for the CSES introductory twins, tested against brute force on 2026-12-16."""
S = {}
S["1068"] = r'''n = int(input())
out = [n]
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1   # the two rules
    out.append(n)
print(*out)'''
S["1083"] = r'''import sys
data = sys.stdin.read().split()
n = int(data[0])
seen = sum(map(int, data[1:]))
print(n * (n + 1) // 2 - seen)   # full total minus what we saw'''
S["1069"] = r'''s = input().strip()
best = run = 1
for i in range(1, len(s)):
    run = run + 1 if s[i] == s[i - 1] else 1   # extend or restart the run
    best = max(best, run)
print(best)'''
S["1094"] = r'''import sys
data = sys.stdin.read().split()
a = list(map(int, data[1:]))
moves = 0
top = a[0]                      # the value the array has reached so far
for v in a[1:]:
    if v < top:
        moves += top - v        # raise v up to top
    else:
        top = v
print(moves)'''
S["1070"] = r'''n = int(input())
if n == 1:
    print(1)
elif n <= 3:
    print("NO SOLUTION")
else:
    evens = list(range(2, n + 1, 2))
    odds = list(range(1, n + 1, 2))
    print(*(evens + odds))      # inside each half neighbours differ by 2'''
S["1071"] = r'''import sys
data = sys.stdin.read().split()
t = int(data[0]); out = []
for i in range(t):
    y, x = int(data[1 + 2 * i]), int(data[2 + 2 * i])
    z = max(y, x)               # which "layer" the cell is on
    if z % 2 == 0:
        v = z * z - x + 1 if y == z else (z - 1) ** 2 + y
    else:
        v = z * z - y + 1 if x == z else (z - 1) ** 2 + x
    out.append(v)
print("\n".join(map(str, out)))'''
S["1072"] = r'''n = int(input())
out = []
for k in range(1, n + 1):
    pairs = k * k * (k * k - 1) // 2         # all ways to place two knights
    attacks = 4 * (k - 1) * (k - 2)          # each 2x3 or 3x2 box holds 2 attacking pairs
    out.append(pairs - attacks)
print("\n".join(map(str, out)))'''
S["1092"] = r'''n = int(input())
total = n * (n + 1) // 2
if total % 2:
    print("NO")
else:
    need = total // 2
    first, second = [], []
    for i in range(n, 0, -1):    # biggest first: take i whenever it still fits
        if i <= need:
            first.append(i); need -= i
        else:
            second.append(i)
    print("YES")
    print(len(first)); print(*first)
    print(len(second)); print(*second)'''
S["1617"] = r'''n = int(input())
print(pow(2, n, 10**9 + 7))'''
S["1618"] = r'''n = int(input())
zeros, p = 0, 5
while p <= n:
    zeros += n // p             # multiples of 5, then extra 5s from 25, 125, ...
    p *= 5
print(zeros)'''
S["1754"] = r'''import sys
data = sys.stdin.read().split()
t = int(data[0]); out = []
for i in range(t):
    a, b = int(data[1 + 2 * i]), int(data[2 + 2 * i])
    ok = (a + b) % 3 == 0 and 2 * min(a, b) >= max(a, b)
    out.append("YES" if ok else "NO")
print("\n".join(out))'''
S["1755"] = r'''from collections import Counter
s = input().strip()
cnt = Counter(s)
odd = [ch for ch in cnt if cnt[ch] % 2]
if len(odd) > 1:
    print("NO SOLUTION")
else:
    mid = odd[0] if odd else ""
    half = "".join(ch * (cnt[ch] // 2) for ch in sorted(cnt) if ch != mid)
    middle = mid * cnt[mid] if mid else ""      # the odd letter's whole block goes in the middle
    print(half + middle + half[::-1])'''
S["2205"] = r'''n = int(input())
out = [format(i ^ (i >> 1), "0" + str(n) + "b") for i in range(1 << n)]
print("\n".join(out))'''
S["2165"] = r'''import sys
sys.setrecursionlimit(10000)
n = int(input())
moves = []
def hanoi(k, a, c, b):          # move k disks from a to c using b
    if k == 0:
        return
    hanoi(k - 1, a, b, c)
    moves.append(f"{a} {c}")
    hanoi(k - 1, b, c, a)
hanoi(n, 1, 3, 2)
print(len(moves)); print("\n".join(moves))'''
S["1622"] = r'''from itertools import permutations
s = input().strip()
words = sorted(set("".join(p) for p in permutations(s)))
print(len(words)); print("\n".join(words))'''
S["1623"] = r'''import sys
data = sys.stdin.read().split()
n = int(data[0]); w = list(map(int, data[1:1 + n]))
total = sum(w); best = total
for mask in range(1 << (n - 1)):            # apple n-1 stays in group 2: halves the work
    s = sum(w[i] for i in range(n - 1) if mask >> i & 1)
    best = min(best, abs(total - 2 * s))
print(best)'''
S["1624"] = r'''import sys
board = sys.stdin.read().split()
cols, d1, d2 = [False] * 8, [False] * 15, [False] * 15
count = 0
def place(r):
    global count
    if r == 8:
        count += 1; return
    for c in range(8):
        if board[r][c] == "." and not cols[c] and not d1[r + c] and not d2[r - c + 7]:
            cols[c] = d1[r + c] = d2[r - c + 7] = True
            place(r + 1)
            cols[c] = d1[r + c] = d2[r - c + 7] = False
place(0)
print(count)'''
S["2431"] = r'''import sys
data = sys.stdin.read().split()
q = int(data[0]); out = []
for i in range(q):
    k = int(data[1 + i])
    length, count, start = 1, 9, 1      # numbers with `length` digits: count of them from start
    while k > length * count:
        k -= length * count
        length += 1; count *= 10; start *= 10
    num = start + (k - 1) // length
    out.append(str(num)[(k - 1) % length])
print("\n".join(out))'''
