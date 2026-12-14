# -*- coding: utf-8 -*-
"""独立复算结果填空题答案，和题库里存的答案对照。"""
import json, io, math, itertools, datetime, re
from fractions import Fraction

data = json.load(io.open('data/problems.json', encoding='utf-8'))
ANS = {p['id']: p['answer'] for p in data['problems'] if p.get('mode') == 'fill'}

def cmp(pid, val):
    got = ANS.get(pid)
    ok = str(got).strip() == str(val).strip()
    print(('OK  ' if ok else 'FAIL'), pid, 'stored=', repr(got), 'computed=', repr(val))
    return ok

def sum_1_to(n): return n * (n + 1) // 2
def is_prime(n):
    if n < 2: return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0: return False
    return True

# 03-2 魔法矩阵
def magic(n=13):
    tot = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            v = i * j * (i + j)
            if i == j: v *= 2
            if i in (1, n) or j in (1, n): v //= 2 if v % 2 == 0 else Fraction(v, 2)
            if n % 2 == 1 and i == j == (n + 1) // 2: v += 100
            tot += v
    return tot

# 03-3 拼正方形
def square_side(c2, c1):
    s = 0
    while True:
        ns = s + 1
        need2 = (ns // 2) ** 2
        need1 = ns * ns - 4 * need2
        if need2 <= c2 and need1 <= c1:
            s = ns
        else:
            return s

# 04-3 / 05-1 日期统计
ARR = "5 6 8 6 9 1 6 1 2 4 9 1 9 8 2 3 6 4 7 7 5 9 5 0 3 8 7 5 8 1 5 8 6 1 8 3 0 3 7 9 2 7 0 5 8 8 5 7 0 9 9 1 9 4 4 6 8 6 3 3 8 5 1 6 3 4 6 7 0 7 8 2 7 6 8 9 5 6 5 6 1 4 0 1 0 0 9 4 8 0 9 1 2 8 5 0 2 5 3 3"
def date_count():
    a = list(map(int, ARR.split()))
    def is_subseq(s):
        k = 0
        for ch in s:
            while k < len(a) and a[k] != int(ch):
                k += 1
            if k == len(a): return False
            k += 1
        return True
    c = 0
    d = datetime.date(2023, 1, 1)
    while d.year == 2023:
        if is_subseq(d.strftime('%Y%m%d')): c += 1
        d += datetime.timedelta(days=1)
    return c

# 05-6 艺术与篮球
STROKE = {'0':13,'1':1,'2':2,'3':3,'4':5,'5':4,'6':4,'7':2,'8':2,'9':2}
def basketball():
    d = datetime.date(2000,1,1); end = datetime.date(2024,4,13); c = 0
    while d <= end:
        s = d.strftime('%Y%m%d')
        if sum(STROKE[ch] for ch in s) > 50: c += 1
        d += datetime.timedelta(days=1)
    return c

# 05-7 顺子日期
def shunzi():
    c = 0
    d = datetime.date(2022,1,1); end = datetime.date(2022,12,31)
    while d <= end:
        s = d.strftime('%Y%m%d')
        if any(s[i:i+3] in ('012','123','234','345','456','567','678','789') for i in range(6)):
            c += 1
        d += datetime.timedelta(days=1)
    return c

# 05-5 回文日期 2020
def pal2020():
    c = 0
    d = datetime.date(2020,1,1)
    while d.year == 2020:
        s = d.strftime('%Y%m%d')
        if s == s[::-1]: c += 1
        d += datetime.timedelta(days=1)
    return c

# 14-2 进制
def base_ok(num, b):
    while num:
        if num % b >= 10: return False
        num //= b
    return True

# 14-3 双阶乘
def dfact_mod(n, m=100000):
    r = 1
    for k in range(n, 0, -2): r = r * k % m
    return r

# 15-1 直线
def lines(w=20, h=21):
    from math import gcd
    pts = [(x, y) for x in range(w) for y in range(h)]
    seen = set()
    for i in range(len(pts)):
        x1, y1 = pts[i]
        for j in range(i + 1, len(pts)):
            x2, y2 = pts[j]
            A, B = y2 - y1, x1 - x2
            C = -(A * x1 + B * y1)
            g = gcd(gcd(abs(A), abs(B)), abs(C))
            A, B, C = A // g, B // g, C // g
            if A < 0 or (A == 0 and B < 0): A, B, C = -A, -B, -C
            seen.add((A, B, C))
    return len(seen)

# 15-5 第 n 个质数
def nth_prime(n):
    c = 0; x = 1
    while c < n:
        x += 1
        if is_prime(x): c += 1
    return x

# 15-6 货物摆放
def placements(n):
    c = 0; i = 1
    while i * i * i <= n:
        if n % i == 0:
            m = n // i; j = i
            while j * j <= m:
                if m % j == 0:
                    k = m // j
                    c += 1 if j == k else 2
                j += 1
        i += 1
    return c

# 16-3 逆序对期望（两次随机交换）
def inv_expect(n=51):
    # 状态：a、b 两个元素的位置（a<b 原序）。一步随机交换位置 i,j（有序，i≠j）
    from collections import defaultdict
    dist = {(0, 1): 1.0}
    N = n * (n - 1)
    for _ in range(2):
        nd = defaultdict(float)
        for (pa, pb), pr in dist.items():
            for i in range(n):
                for j in range(n):
                    if i == j: continue
                    q = 1.0 / N
                    na = j if pa == i else (i if pa == j else pa)
                    nb = j if pb == i else (i if pb == j else pb)
                    nd[(na, nb)] += pr * q
        dist = nd
    p_inv = sum(pr for (pa, pb), pr in dist.items() if pa > pb)
    return round(p_inv * n * (n - 1) / 2, 2)

# 16-p3 相乘
def mod_inv_solve():
    MOD = 1000000007
    return 999999999 * pow(2021, MOD - 2, MOD) % MOD

# 00-f1 最近均衡数
def nearest_balanced(N):
    best = None
    for L in range(2, 64, 2):
        if L < N.bit_length() - 2 or L > N.bit_length() + 3: continue
        half = L // 2
        bits = [(N >> (L - 1 - k)) & 1 for k in range(L)]
        # 枚举第一个偏离点
        for pos in range(L):
            # 前缀与 N 相同，pos 处取比 N 大的位（若 N 位为 0 取 1）
            for take in (0, 1):
                if take <= bits[pos]: continue
                ones = sum(bits[:pos]) + take
                zeros = pos + 1 - ones
                if ones > half or zeros > half: continue
                rem = L - pos - 1
                need1 = half - ones
                if need1 < 0 or need1 > rem: continue
                # 大于 N 时，剩余位让数值最小：把 1 放在最低的 need1 位
                x = 0
                for b in bits[:pos] + [take]: x = (x << 1) | b
                tail = [0] * rem
                for k in range(need1): tail[rem - 1 - k] = 1
                for b in tail: x = (x << 1) | b
                d = abs(x - N)
                if best is None or d < best[0] or (d == best[0] and x < best[1]): best = (d, x)
            # 前缀相同、pos 处取比 N 小的位
            for take in (0, 1):
                if take >= bits[pos]: continue
                ones = sum(bits[:pos]) + take
                zeros = pos + 1 - ones
                if ones > half or zeros > half: continue
                rem = L - pos - 1
                need1 = half - ones
                if need1 < 0 or need1 > rem: continue
                x = 0
                for b in bits[:pos] + [take]: x = (x << 1) | b
                tail = [0] * rem
                for k in range(need1): tail[k] = 1  # 小于 N 时让高位尽量大
                for b in tail: x = (x << 1) | b
                d = abs(x - N)
                if best is None or d < best[0] or (d == best[0] and x < best[1]): best = (d, x)
        # N 自身是否均衡
        if bin(N).count('1') * 2 == N.bit_length() and N.bit_length() == L:
            best = (0, N) if best is None else min(best, (0, N))
    return best

checks = []
checks.append(cmp('lqa03-f2', magic(13)))
checks.append(cmp('lqa03-f3', square_side(7385137888721, 10470245)))
checks.append(cmp('lqa04-e3', date_count()))
checks.append(cmp('lqa05-f1', date_count()))
checks.append(cmp('lqa05-f5', pal2020()))
checks.append(cmp('lqa05-f6', basketball()))
checks.append(cmp('lqa05-f7', shunzi()))
checks.append(cmp('lqa14-p3', dfact_mod(2021)))
checks.append(cmp('lqa15-e1', lines(20, 21)))
checks.append(cmp('lqa15-e5', nth_prime(2025)))
checks.append(cmp('lqa15-e6', placements(2021041820210418)))
checks.append(cmp('lqa16-e3', inv_expect(51)))
checks.append(cmp('lqa16-p3', mod_inv_solve()))
d, x = nearest_balanced(2026202620262026)
checks.append(cmp('lqa00-f1', x))
print('---', sum(checks), '/', len(checks))
