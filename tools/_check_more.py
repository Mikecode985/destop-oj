# -*- coding: utf-8 -*-
import itertools, math
from fractions import Fraction

# 15-6 货物摆放：有序三元组计数
def placements(n):
    c = 0; i = 1
    while i * i * i <= n:
        if n % i == 0:
            m = n // i; j = i
            while j * j <= m:
                if m % j == 0:
                    k = m // j
                    if i == j == k: c += 1
                    elif i == j or j == k: c += 3
                    else: c += 6
                j += 1
        i += 1
    return c
print('placements', placements(2021041820210418))

# 拼正方形精确验证
C2, C1 = 7385137888721, 10470245
def feasible(s):
    need2 = (s // 2) ** 2
    need1 = s * s - 4 * need2
    return need2 <= C2 and need1 <= C1
print('square 5435122', feasible(5435122), '5435123', feasible(5435123))
print('need2', (5435122//2)**2, 'C2', C2)

# 逆序对期望：小 n 暴力枚举两次交换，验证模拟
def brute(n):
    tot = 0; cnt = 0
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    for s1 in pairs:
        for s2 in pairs:
            a = list(range(n))
            a[s1[0]], a[s1[1]] = a[s1[1]], a[s1[0]]
            a[s2[0]], a[s2[1]] = a[s2[1]], a[s2[0]]
            inv = sum(1 for i in range(n) for j in range(i+1, n) if a[i] > a[j])
            tot += inv; cnt += 1
    return tot / cnt
for n in (3, 4, 5):
    print('brute n=', n, brute(n))

def sim(n, steps=2):
    from collections import defaultdict
    dist = {(0, 1): 1.0}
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
    p_inv = sum(pr for (pa, pb), pr in dist.items() if pa > pb)
    return p_inv * n * (n - 1) / 2
for n in (3, 4, 5):
    print('sim n=', n, sim(n))
print('sim n=51', sim(51))
