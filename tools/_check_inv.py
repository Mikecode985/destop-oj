# -*- coding: utf-8 -*-
from collections import defaultdict

def p_inv(n, d, steps=2):
    dist = {(0, d): 1.0}
    N = n * (n - 1)
    for _ in range(steps):
        nd = defaultdict(float)
        for (pa, pb), pr in dist.items():
            for i in range(n):
                for j in range(n):
                    if i == j: continue
                    na = j if pa == i else (i if pa == j else pa)
                    nb = j if pb == i else (i if pb == j else pb)
                    nd[(na, nb)] += pr / N
        dist = nd
    return sum(pr for (pa, pb), pr in dist.items() if pa > pb)

def expect(n, steps=2):
    return sum((n - d) * p_inv(n, d, steps) for d in range(1, n))

def brute(n):
    tot = cnt = 0
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    for s1 in pairs:
        for s2 in pairs:
            a = list(range(n))
            a[s1[0]], a[s1[1]] = a[s1[1]], a[s1[0]]
            a[s2[0]], a[s2[1]] = a[s2[1]], a[s2[0]]
            tot += sum(1 for i in range(n) for j in range(i+1, n) if a[i] > a[j]); cnt += 1
    return tot / cnt

def brute1(n):
    tot = cnt = 0
    for i in range(n):
        for j in range(n):
            if i == j: continue
            a = list(range(n)); a[i], a[j] = a[j], a[i]
            tot += sum(1 for x in range(n) for y in range(x+1, n) if a[x] > a[y]); cnt += 1
    return tot / cnt
for n in (3,4,5):
    print(n, 'brute2', brute(n), 'formula2', expect(n), 'brute1', brute1(n), 'formula1', expect(n, 1))
print('n=51 one swap', expect(51, 1), 'two swaps', round(expect(51, 2), 4))
