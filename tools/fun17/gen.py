# -*- coding: utf-8 -*-
"""生成 UESTC Fun 赛 12 题的测试数据，独立校验参考解，并合并进主题库。
用法：python gen.py          仅生成 + 校验（写 tools/fun17/fun17_problems.json）
      python gen.py --merge  校验通过后合并进 data/problems.json 与 data/solutions/
"""
import itertools
import json
import os
import random
import subprocess
import sys
import time
from bisect import bisect_left, insort
from collections import deque
from functools import lru_cache

sys.setrecursionlimit(100000)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from bank import P, SOL, DIFF_LABELS  # noqa: E402

GPP = r"C:\Program Files (x86)\Embarcadero\Dev-Cpp\TDM-GCC-64\bin\g++.exe"
RNG = random.Random(20261122)
CREATE_NO_WINDOW = 0x08000000


def norm_out(text):
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    lines = [ln.rstrip(" \t") for ln in text.split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


# ---------------------------------------------------------------- 参考实现（Python）

def py_fun1_a(inp):
    it = iter(inp.split())
    T = int(next(it))
    out = []
    for _ in range(T):
        n, m, k = int(next(it)), int(next(it)), int(next(it))
        out.append(str(min(n, -(-k // m))))
    return "\n".join(out)


PITCH = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
DEGREE = ["I", "#I", "II", "#II", "III", "IV", "#IV", "V", "#V", "VI", "#VI", "VII"]


def py_fun1_b(inp):
    lines = inp.split("\n")
    n = int(lines[0])
    x = PITCH.index(lines[1].strip())
    notes = lines[2].split()
    assert len(notes) == n
    return " ".join(DEGREE[(PITCH.index(y) - x) % 12] for y in notes)


def py_fun1_c_brute(inp):
    it = iter(inp.split())
    n, q = int(next(it)), int(next(it))
    a = [int(next(it)) for _ in range(n)]
    s = [0] * (n + 1)
    for i in range(1, n + 1):
        s[i] = s[i - 1] + a[i - 1]
    out = []
    for _ in range(q):
        l, r, p = int(next(it)), int(next(it)), int(next(it))
        mod = 1 << p
        ans = 1
        for i in range(l, r + 1):
            for j in range(i, r + 1):
                ans = ans * ((s[j] - s[i - 1]) % mod) % mod
                if ans == 0:
                    break
            if ans == 0:
                break
        out.append(str(ans))
    return "\n".join(out)


def py_fun1_c(inp):
    it = iter(inp.split())
    n, q = int(next(it)), int(next(it))
    a = [int(next(it)) for _ in range(n)]
    s = [0] * (n + 1)
    for i in range(1, n + 1):
        s[i] = s[i - 1] + a[i - 1]
    out = []
    for _ in range(q):
        l, r, p = int(next(it)), int(next(it)), int(next(it))
        if r - l + 1 >= 11:
            out.append("0")
            continue
        mod = 1 << p
        ans = 1
        for i in range(l, r + 1):
            for j in range(i, r + 1):
                ans = ans * ((s[j] - s[i - 1]) % mod) % mod
        out.append(str(ans))
    return "\n".join(out)


def enc_d(s):
    t = [s[0]]
    for i in range(1, len(s)):
        x, y = int(s[i - 1]), int(s[i])
        z = 0
        while z == x or z == y:
            z += 1
        t.append(str(z))
        t.append(s[i])
    return "".join(t)


def py_fun1_d(inp):
    it = iter(inp.split())
    T = int(next(it))
    out = []
    for _ in range(T):
        n = int(next(it))
        s = next(it)
        assert len(s) == n
        out.append(enc_d(s))
    return "\n".join(out)


def py_fun1_e_brute(inp):
    it = iter(inp.split())
    n = int(next(it))
    iv = [(int(next(it)), int(next(it))) for _ in range(n)]
    segs = set()
    for i in range(n):
        for j in range(i + 1, n):
            lo = max(iv[i][0], iv[j][0])
            hi = min(iv[i][1], iv[j][1])
            if lo <= hi:
                segs.add((lo, hi))
    res = [s for s in segs
           if not any(t != s and t[0] <= s[0] and s[1] <= t[1] for t in segs)]
    res.sort()
    return str(len(res)) + ("\n" + "\n".join("%d %d" % s for s in res) if res else "")


def py_fun1_e(inp):
    it = iter(inp.split())
    n = int(next(it))
    iv = [(int(next(it)), int(next(it))) for _ in range(n)]
    U = max(r for _, r in iv)
    add = [[] for _ in range(U + 2)]
    for l, r in iv:
        add[l].append(r)
    m1 = m2 = 0
    ans = []
    for x in range(1, U + 1):
        last = m2
        for r in add[x]:
            if r >= m1:
                m2, m1 = m1, r
            elif r > m2:
                m2 = r
        if m2 >= x and m2 > last:
            ans.append((x, m2))
    return str(len(ans)) + ("\n" + "\n".join("%d %d" % s for s in ans) if ans else "")


def sim_f(order, v):
    ta = tb = 0
    for i in order:
        a, b, c = v[i]
        ta += a
        tb = max(tb, ta + c) + b
    return tb


def py_fun1_f_brute(inp):
    it = iter(inp.split())
    n = int(next(it))
    v = [(int(next(it)), int(next(it)), int(next(it))) for _ in range(n)]
    return str(min(sim_f(o, v) for o in itertools.permutations(range(n))))


def johnson(v):
    front = [i for i in range(len(v)) if v[i][0] <= v[i][1]]
    back = [i for i in range(len(v)) if v[i][0] > v[i][1]]
    front.sort(key=lambda i: v[i][0] + v[i][2])
    back.sort(key=lambda i: -(v[i][1] + v[i][2]))
    return sim_f(front + back, v)


def py_fun1_f(inp):
    it = iter(inp.split())
    n = int(next(it))
    v = [(int(next(it)), int(next(it)), int(next(it))) for _ in range(n)]
    return str(johnson(v))


def py_fun2_a(inp):
    lines = inp.strip().split("\n")
    n = int(lines[0])
    h, cnt = None, 0
    out = []
    for ln in lines[1:1 + n]:
        id_, hi, s = ln.split()
        hi = int(hi)
        if hi != h:
            h, cnt = hi, 0
        resp = "none"
        if s == "laizhiniukeniang":
            cnt += 1
            if cnt <= 3:
                resp = "photo"
            elif cnt == 4:
                resp = "meiyoula"
        out.append(id_ + " " + resp)
    return "\n".join(out)


def py_fun2_b(inp):
    it = iter(inp.split())
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = int(next(it)), int(next(it))
        a = [int(next(it)) for _ in range(n)]
        b = [int(next(it)) for _ in range(n)]
        ok = True
        for i in range(n):
            d = b[i] - a[i] + k
            if d < 0 or d > 2 * k or d % 2:
                ok = False
        out.append("YES" if ok else "NO")
    return "\n".join(out)


def py_fun2_c_brute(inp):
    it = iter(inp.split())
    n, m = int(next(it)), int(next(it))
    y = [0] * (n + 1)
    for _ in range(n):
        x, yy = int(next(it)), int(next(it))
        y[x] = yy
    ans = 0
    for i in range(1, n + 1):
        h = min(y[j] + abs(i - j) for j in range(1, n + 1))
        ans += y[i] - h
    return str(ans)


def py_fun2_c(inp):
    it = iter(inp.split())
    n, m = int(next(it)), int(next(it))
    y = [0] * (n + 1)
    for _ in range(n):
        x, yy = int(next(it)), int(next(it))
        y[x] = yy
    h = y[:]
    for i in range(2, n + 1):
        h[i] = min(h[i], h[i - 1] + 1)
    for i in range(n - 1, 0, -1):
        h[i] = min(h[i], h[i + 1] + 1)
    return str(sum(y[i] - h[i] for i in range(1, n + 1)))


def enc_git(s, x):
    t = list(s)
    for g in range(len(x) // 2):
        a = ord(x[2 * g]) - 97
        b = ord(x[2 * g + 1]) - 97
        base = 30 * g
        if b > 0:
            t[base + a] = chr(97 + (ord(s[base + a]) - 97 + b) % 26)
        elif a > 0:
            t[base + 26] = chr(97 + (ord(s[base + 26]) - 97 + a) % 26)
    return "".join(t)


def py_fun2_d(inp):
    it = iter(inp.split())
    T = int(next(it))
    out = []
    for _ in range(T):
        n, m, k = int(next(it)), int(next(it)), int(next(it))
        s, x = next(it), next(it)
        assert len(s) == n and len(x) == m and n == 30 * (m // 2)
        t = enc_git(s, x)
        assert sum(1 for i in range(n) if t[i] != s[i]) <= k
        out.append(t)
    return "\n".join(out)


def py_fun2_e_brute(inp):
    it = iter(inp.split())
    n = int(next(it))
    ab = [(int(next(it)), int(next(it))) for _ in range(n)]
    best = None
    for perm in itertools.permutations(range(n)):
        mx = max(ab[perm[j]][0] + (j + 1) * ab[perm[j]][1] for j in range(n))
        if best is None or mx < best:
            best = mx
    return str(best)


def py_fun2_e(inp):
    it = iter(inp.split())
    n = int(next(it))
    ab = [(int(next(it)), int(next(it))) for _ in range(n)]

    def fdiv(u, v):
        return u // v  # Python // 即向下取整，v>0

    def check(X):
        pre, suf = [], []
        for a, b in ab:
            if b > 0:
                r = fdiv(X - a, b)
                if r < 1:
                    return False
                pre.append(min(r, n))
            elif b < 0:
                l = -fdiv(X - a, -b)
                if l > n:
                    return False
                suf.append(max(l, 1))
            else:
                if a > X:
                    return False
                pre.append(n)
        pre.sort()
        for i, r in enumerate(pre):
            if r < i + 1:
                return False
        suf.sort(reverse=True)
        for i, l in enumerate(suf):
            if l > n - i:
                return False
        return True

    lo, hi = -3 * 10 ** 14, 3 * 10 ** 14
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return str(lo)


def kamui_bf(n, m, k, x, t, c, a, p):
    """独立暴力：直接按游戏规则搜索状态 (时刻, 虚化结束, 神威就绪, 双方冷却, 剩余次数)。"""
    @lru_cache(maxsize=None)
    def f(i, se, ra, cd, q):
        if i > n:
            return 0
        if cd > i:
            return f(cd, se, ra, cd, q)
        best = 0
        if se >= i:  # 虚化中：机器人落空
            best = max(best, a[i - 1] + f(i + t, 0, ra, i + t, q))  # 攻击
            best = max(best, f(i + 1, se, ra, cd, q))               # 等待
        else:
            if q > 0 and ra <= i:
                d = x if p[i - 1] == "1" else k
                best = max(best, f(i, i + d - 1, i + c, cd, q - 1))  # 使用神威
            best = max(best, f(i + t, 0, ra, i + t, q))              # 被命中
        return best

    for q in range(n + 1):
        if f(1, 0, 1, 0, q) >= m:
            return q
    return -1


def kamui_dp(n, m, k, x, t, c, a, p):
    """题解 DP + 单调队列（Python 版，用于生成大数据期望输出）。"""
    S = n + x + t + 9
    f = [0] * (S + 2)
    Q = (n + c - 1) // c
    for q in range(1, Q + 1):
        g = [0] * (S + 2)
        w = [0] * (n + 2)
        for i in range(1, n + 1):
            w[i] = a[i - 1] + f[i + t]
        u, v = deque(), deque()
        for i in range(n, 0, -1):
            while u and u[0][0] >= i + k:
                u.popleft()
            while v and v[0][0] >= i + x:
                v.popleft()
            while u and u[-1][1] <= w[i]:
                u.pop()
            while v and v[-1][1] <= w[i]:
                v.pop()
            u.append((i, w[i]))
            v.append((i, w[i]))
            d = x if p[i - 1] == "1" else k
            val = g[i + t]
            val = max(val, u[0][1] if p[i - 1] == "0" else v[0][1])
            j = i + d + (t if d < c else 0)
            val = max(val, f[j])
            g[i] = val
        if g[1] >= m:
            return q
        f = g
    return -1


def kamui_multiset(n, m, k, x, t, c, a, p):
    """题解 DP + 有序表窗口（另一种实现，交叉验证用）。"""
    S = n + x + t + 9
    f = [0] * (S + 2)
    Q = (n + c - 1) // c
    for q in range(1, Q + 1):
        g = [0] * (S + 2)
        w = [0] * (n + 2)
        for i in range(1, n + 1):
            w[i] = a[i - 1] + f[i + t]
        u, v = [], []
        for i in range(n, 0, -1):
            insort(u, w[i])
            insort(v, w[i])
            if i + k <= n:
                u.pop(bisect_left(u, w[i + k]))
            if i + x <= n:
                v.pop(bisect_left(v, w[i + x]))
            d = x if p[i - 1] == "1" else k
            val = g[i + t]
            val = max(val, u[-1] if p[i - 1] == "0" else v[-1])
            j = i + d + (t if d < c else 0)
            val = max(val, f[j])
            g[i] = val
        if g[1] >= m:
            return q
        f = g
    return -1


def py_fun2_f(inp):
    it = iter(inp.split())
    n, m, k, x, t, c = (int(next(it)) for _ in range(6))
    a = [int(next(it)) for _ in range(n)]
    p = next(it)
    return str(kamui_dp(n, m, k, x, t, c, a, p))


# ---------------------------------------------------------------- 交叉验证

def cross_checks():
    print("== 交叉验证（独立算法互查） ==", flush=True)
    # fun1-c：阈值法 vs 全暴力（含 len 11..60，验证定理）
    for it in range(120):
        n = RNG.randint(1, 60)
        a = [RNG.randint(1, 10 ** 9) for _ in range(n)]
        q = 8
        lines = ["%d %d" % (n, q), " ".join(map(str, a))]
        for _ in range(q):
            l = RNG.randint(1, n)
            r = RNG.randint(l, n)
            lines.append("%d %d %d" % (l, r, RNG.randint(1, 30)))
        inp = "\n".join(lines)
        assert py_fun1_c(inp) == py_fun1_c_brute(inp), ("fun1-c", it)
    print("fun1-c 阈值法 vs 暴力 120 组 OK", flush=True)

    # fun1-e：扫描 vs 配对暴力
    for it in range(200):
        n = RNG.randint(1, 9)
        U = RNG.randint(2, 14)
        iv = []
        for _ in range(n):
            l = RNG.randint(1, U)
            r = RNG.randint(l, U)
            iv.append((l, r))
        inp = str(n) + "\n" + "\n".join("%d %d" % v for v in iv)
        assert py_fun1_e(inp) == py_fun1_e_brute(inp), ("fun1-e", it, inp)
    print("fun1-e 扫描 vs 暴力 200 组 OK", flush=True)

    # fun1-f：Johnson vs 全排列
    for it in range(250):
        n = RNG.randint(1, 7)
        v = [(RNG.randint(1, 30), RNG.randint(1, 30), RNG.randint(0, 30)) for _ in range(n)]
        inp = str(n) + "\n" + "\n".join("%d %d %d" % x for x in v)
        assert py_fun1_f(inp) == py_fun1_f_brute(inp), ("fun1-f", it, inp)
    print("fun1-f Johnson vs 全排列 250 组 OK", flush=True)

    # fun2-c：两遍扫描 vs O(n^2) 定义式
    for it in range(200):
        n = RNG.randint(1, 12)
        m = RNG.randint(n, 25)
        ys = RNG.sample(range(1, m + 1), n)
        xs = list(range(1, n + 1))
        RNG.shuffle(xs)
        inp = "%d %d\n" % (n, m) + "\n".join("%d %d" % (xs[i], ys[i]) for i in range(n))
        assert py_fun2_c(inp) == py_fun2_c_brute(inp), ("fun2-c", it, inp)
    print("fun2-c 扫描 vs 定义式 200 组 OK", flush=True)

    # fun2-e：二分 vs 全排列
    for it in range(250):
        n = RNG.randint(1, 7)
        ab = [(RNG.randint(-20, 20), RNG.randint(-8, 8)) for _ in range(n)]
        inp = str(n) + "\n" + "\n".join("%d %d" % x for x in ab)
        assert py_fun2_e(inp) == py_fun2_e_brute(inp), ("fun2-e", it, inp)
    print("fun2-e 二分 vs 全排列 250 组 OK", flush=True)

    # fun2-f：DP vs 游戏规则暴力
    for it in range(220):
        n = RNG.randint(2, 9)
        k = RNG.randint(1, n - 1)
        x = RNG.randint(k + 1, n)
        t = RNG.randint(1, n)
        c = RNG.randint(1, t)
        a = [RNG.randint(0, 12) for _ in range(n)]
        p = "".join(RNG.choice("01") for _ in range(n))
        m = RNG.randint(1, max(1, sum(a)))
        got = kamui_dp(n, m, k, x, t, c, a, p)
        exp = kamui_bf(n, m, k, x, t, c, a, p)
        assert got == exp, ("fun2-f bf", it, (n, m, k, x, t, c, a, p), got, exp)
    print("fun2-f DP vs 规则暴力 220 组 OK", flush=True)

    # fun2-f：单调队列 vs 有序表（中等规模）
    for it in range(40):
        n = RNG.randint(20, 120)
        k = RNG.randint(1, n - 1)
        x = RNG.randint(k + 1, n)
        t = RNG.randint(1, n)
        c = RNG.randint(1, t)
        a = [RNG.randint(0, 10 ** 9) for _ in range(n)]
        p = "".join(RNG.choice("01") for _ in range(n))
        m = RNG.randint(1, max(1, sum(a)))
        assert kamui_dp(n, m, k, x, t, c, a, p) == kamui_multiset(n, m, k, x, t, c, a, p), ("fun2-f ms", it)
    print("fun2-f 单调队列 vs 有序表 40 组 OK", flush=True)


# ---------------------------------------------------------------- 测试生成

def mk(inp, solver):
    out = solver(inp)
    return {"in": inp, "out": out}


def gen_tests():
    T = {}
    by_id = {p["id"]: p for p in P}

    def start(pid):
        T[pid] = [dict(s) for s in by_id[pid]["samples"]]

    # ---- fun1-a
    start("fun1-a")
    T["fun1-a"].append(mk("6\n1 1 1\n1 1000000000 1000000000\n1000000000 1 1000000000\n1000000000 1000000000 1\n2 3 6\n2 3 7", py_fun1_a))
    lines = ["200"] + ["%d %d %d" % (RNG.randint(1, 50), RNG.randint(1, 50), RNG.randint(1, 50)) for _ in range(200)]
    T["fun1-a"].append(mk("\n".join(lines), py_fun1_a))
    lines = ["500"] + ["%d %d %d" % (RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9)) for _ in range(500)]
    T["fun1-a"].append(mk("\n".join(lines), py_fun1_a))
    lines = ["20000"] + ["%d %d %d" % (RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9)) for _ in range(20000)]
    T["fun1-a"].append(mk("\n".join(lines), py_fun1_a))

    # ---- fun1-b
    start("fun1-b")
    for x in ("C", "B", "F#", "A#"):
        inp = "12\n%s\n%s" % (x, " ".join(PITCH))
        T["fun1-b"].append(mk(inp, py_fun1_b))
    notes = [RNG.choice(PITCH) for _ in range(1000)]
    T["fun1-b"].append(mk("1000\n%s\n%s" % (RNG.choice(PITCH), " ".join(notes)), py_fun1_b))
    notes = [RNG.choice(PITCH) for _ in range(100000)]
    T["fun1-b"].append(mk("100000\n%s\n%s" % (RNG.choice(PITCH), " ".join(notes)), py_fun1_b))

    # ---- fun1-c
    start("fun1-c")
    for it in range(8):
        n = RNG.randint(1, 10)
        q = RNG.randint(1, 12)
        a = [RNG.randint(1, 10 ** 9) for _ in range(n)]
        lines = ["%d %d" % (n, q), " ".join(map(str, a))]
        for _ in range(q):
            l = RNG.randint(1, n)
            r = RNG.randint(l, n)
            lines.append("%d %d %d" % (l, r, RNG.randint(1, 30)))
        T["fun1-c"].append(mk("\n".join(lines), py_fun1_c_brute))
    # 边界：长度 1..12 全枚举（n=12 全暴力可算）
    n = 12
    a = [RNG.randint(1, 10 ** 9) for _ in range(n)]
    qs = [(l, l + ln - 1, p) for ln in range(1, 13) for l in range(1, n - ln + 2) for p in (1, 15, 30)]
    lines = ["%d %d" % (n, len(qs)), " ".join(map(str, a))] + ["%d %d %d" % q for q in qs]
    T["fun1-c"].append(mk("\n".join(lines), py_fun1_c_brute))
    # 奇偶构造 + 中等规模全暴力
    for pat in ([1] * 30, [2] * 30, [1, 2] * 15):
        n = len(pat)
        qs = [(1, n, 30), (1, 10, 30), (2, 11, 30), (1, 11, 30), (5, 20, 29), (1, n, 1)]
        lines = ["%d %d" % (n, len(qs)), " ".join(map(str, pat))] + ["%d %d %d" % q for q in qs]
        T["fun1-c"].append(mk("\n".join(lines), py_fun1_c_brute))
    n, q = 60, 40
    a = [RNG.randint(1, 10 ** 9) for _ in range(n)]
    lines = ["%d %d" % (n, q), " ".join(map(str, a))]
    for _ in range(q):
        l = RNG.randint(1, n)
        r = RNG.randint(l, n)
        lines.append("%d %d %d" % (l, r, RNG.randint(1, 30)))
    T["fun1-c"].append(mk("\n".join(lines), py_fun1_c_brute))
    # 压力：长期望 0 + 短区间暴力
    n, q = 30000, 30000
    a = [RNG.randint(1, 10 ** 9) for _ in range(n)]
    lines = ["%d %d" % (n, q), " ".join(map(str, a))]
    for _ in range(q):
        if RNG.random() < 0.4:
            l = RNG.randint(1, n - 10)
            r = l + RNG.randint(0, 9)
        else:
            l = RNG.randint(1, n)
            r = RNG.randint(l, n)
        lines.append("%d %d %d" % (l, r, RNG.randint(1, 30)))
    T["fun1-c"].append(mk("\n".join(lines), py_fun1_c))

    # ---- fun1-d
    start("fun1-d")
    cases = [(1, "0"), (1, "1"), (1, "2")] + [(2, str(x) + str(y)) for x in range(3) for y in range(3)]
    lines = [str(len(cases))]
    for n, s in cases:
        lines += [str(n), s]
    T["fun1-d"].append(mk("\n".join(lines), py_fun1_d))
    cases = [(RNG.randint(1, 30), "".join(RNG.choice("012") for _ in range(30))) for _ in range(200)]
    cases = [(len(s), s) for _, s in cases]
    lines = [str(len(cases))]
    for n, s in cases:
        lines += [str(n), s]
    T["fun1-d"].append(mk("\n".join(lines), py_fun1_d))
    total, cases = 0, []
    while total < 150000:
        n = min(RNG.randint(1000, 5000), 150000 - total)
        cases.append((n, "".join(RNG.choice("012") for _ in range(n))))
        total += n
    lines = [str(len(cases))]
    for n, s in cases:
        lines += [str(n), s]
    T["fun1-d"].append(mk("\n".join(lines), py_fun1_d))

    # ---- fun1-e
    start("fun1-e")
    for it in range(10):
        n = RNG.randint(1, 8)
        U = RNG.randint(2, 12)
        iv = []
        for _ in range(n):
            l = RNG.randint(1, U)
            iv.append((l, RNG.randint(l, U)))
        T["fun1-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % v for v in iv), py_fun1_e_brute))
    for it in range(5):
        n = RNG.randint(30, 60)
        U = RNG.randint(20, 80)
        iv = []
        for _ in range(n):
            l = RNG.randint(1, U)
            iv.append((l, RNG.randint(l, U)))
        T["fun1-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % v for v in iv), py_fun1_e_brute))
    T["fun1-e"].append(mk("5\n7 7\n7 7\n7 7\n1 200000\n1 200000", py_fun1_e_brute))
    n = 30000
    iv = []
    for _ in range(n):
        l = RNG.randint(1, 200000)
        iv.append((l, RNG.randint(l, 200000)))
    T["fun1-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % v for v in iv), py_fun1_e))
    iv = [(RNG.randint(1, 50), RNG.randint(1, 50)) for _ in range(2000)]
    iv = [(min(l, r), max(l, r)) for l, r in iv] * 10
    T["fun1-e"].append(mk(str(len(iv)) + "\n" + "\n".join("%d %d" % v for v in iv), py_fun1_e))

    # ---- fun1-f
    start("fun1-f")
    T["fun1-f"].append(mk("1\n1000000000 1000000000 1000000000", py_fun1_f))
    for it in range(12):
        n = RNG.randint(1, 7)
        v = [(RNG.randint(1, 40), RNG.randint(1, 40), RNG.randint(0, 40)) for _ in range(n)]
        T["fun1-f"].append(mk(str(n) + "\n" + "\n".join("%d %d %d" % x for x in v), py_fun1_f_brute))
    n = 200
    v = [(RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9), RNG.randint(0, 10 ** 9)) for _ in range(n)]
    T["fun1-f"].append(mk(str(n) + "\n" + "\n".join("%d %d %d" % x for x in v), py_fun1_f))
    n = 20000
    v = [(RNG.randint(1, 10 ** 9), RNG.randint(1, 10 ** 9), RNG.randint(0, 10 ** 9)) for _ in range(n)]
    T["fun1-f"].append(mk(str(n) + "\n" + "\n".join("%d %d %d" % x for x in v), py_fun1_f))

    # ---- fun2-a
    start("fun2-a")
    crafted = [
        (1, 0, "laizhiniukeniang"), (2, 0, "laizhiniukeniang"), (3, 0, "laizhiniukeniang"),
        (4, 0, "laizhiniukeniang"), (5, 0, "laizhiniukeniang"), (6, 0, "laizhiniukeniang"),
        (7, 1, "LAIZHINIUKE NIANG".replace(" ", "")), (8, 1, "laizhiniukeniang"),
        (9, 1, "laizhiniukenian"), (10, 1, "laizhiniukeniangg"), (11, 1, "laizhiniukeniang"),
        (12, 1, "laizhiniukeniang"), (13, 1, "laizhiniukeniang"), (14, 2, "laizhiniukeniang"),
        (15, 1000000000, "laizhiniukeniang"), (16, 1000000000, "laizhiniukeniang"),
        (17, 1000000000, "laizhiniukeniang"), (18, 1000000000, "laizhiniukeniang"),
    ]
    T["fun2-a"].append(mk(str(len(crafted)) + "\n" + "\n".join("%d %d %s" % c for c in crafted), py_fun2_a))
    for it in range(5):
        n = RNG.randint(20, 200)
        h = 0
        lines = [str(n)]
        for i in range(n):
            h += RNG.randint(0, 2)
            s = RNG.choice(["laizhiniukeniang"] * 5 + ["Laizhiniukeniang", "laizhiniukeniangx", "hello", "abc123"])
            lines.append("%d %d %s" % (RNG.randint(1, 10 ** 9), h, s))
        T["fun2-a"].append(mk("\n".join(lines), py_fun2_a))
    n = 20000
    h = 0
    lines = [str(n)]
    ids = RNG.sample(range(1, 10 ** 9), n)
    for i in range(n):
        h += RNG.randint(0, 1)
        r = RNG.random()
        if r < 0.45:
            s = "laizhiniukeniang"
        elif r < 0.6:
            s = RNG.choice(["Laizhiniukeniang", "laizhiniukeniangx", "xlaizhiniukeniang", "meiyoula"])
        else:
            s = "".join(RNG.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
                        for _ in range(RNG.randint(1, 40)))
        lines.append("%d %d %s" % (ids[i], h, s))
    T["fun2-a"].append(mk("\n".join(lines), py_fun2_a))

    # ---- fun2-b
    start("fun2-b")
    edge = "6\n1 0\n5\n5\n1 0\n5\n6\n2 3\n0 0\n3 -3\n2 3\n0 0\n3 -2\n1 1000000000\n-1000000000\n1000000000\n1 1000000000\n1000000000\n-1000000000"
    T["fun2-b"].append(mk(edge, py_fun2_b))
    for it in range(10):
        t = RNG.randint(1, 20)
        lines = [str(t)]
        for _ in range(t):
            n = RNG.randint(1, 10)
            k = RNG.randint(0, 20)
            a = [RNG.randint(-30, 30) for _ in range(n)]
            if RNG.random() < 0.5:
                b = [a[i] + 2 * RNG.randint(0, k) - k for i in range(n)]
            else:
                b = [RNG.randint(-30, 30) for _ in range(n)]
            lines += ["%d %d" % (n, k), " ".join(map(str, a)), " ".join(map(str, b))]
        T["fun2-b"].append(mk("\n".join(lines), py_fun2_b))
    t = 2000
    lines = [str(t)]
    remaining = 20000
    for tc in range(t):
        n = min(RNG.randint(1, 30), remaining - (t - tc - 1))
        n = max(1, n)
        remaining -= n
        k = RNG.randint(0, 10 ** 9)
        a = [RNG.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        if RNG.random() < 0.5:
            b = [a[i] + 2 * RNG.randint(0, k) - k for i in range(n)]
        else:
            b = [RNG.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        lines += ["%d %d" % (n, k), " ".join(map(str, a)), " ".join(map(str, b))]
    T["fun2-b"].append(mk("\n".join(lines), py_fun2_b))

    # ---- fun2-c
    start("fun2-c")
    for it in range(10):
        n = RNG.randint(1, 12)
        m = RNG.randint(n, 25)
        ys = RNG.sample(range(1, m + 1), n)
        xs = list(range(1, n + 1))
        RNG.shuffle(xs)
        T["fun2-c"].append(mk("%d %d\n" % (n, m) + "\n".join("%d %d" % (xs[i], ys[i]) for i in range(n)), py_fun2_c_brute))
    n, m = 200, 10 ** 9
    ys = RNG.sample(range(1, m + 1), n)
    xs = list(range(1, n + 1))
    RNG.shuffle(xs)
    T["fun2-c"].append(mk("%d %d\n" % (n, m) + "\n".join("%d %d" % (xs[i], ys[i]) for i in range(n)), py_fun2_c_brute))
    T["fun2-c"].append(mk("1 1000000000\n1 1000000000", py_fun2_c))
    n, m = 30000, 10 ** 9
    ys = [RNG.randint(1, m) for _ in range(n)]
    xs = list(range(1, n + 1))
    RNG.shuffle(xs)
    T["fun2-c"].append(mk("%d %d\n" % (n, m) + "\n".join("%d %d" % (xs[i], ys[i]) for i in range(n)), py_fun2_c))

    # ---- fun2-d
    start("fun2-d")
    cases = []
    for a in range(26):
        for b in range(26):
            s = "".join(RNG.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(30))
            cases.append((s, chr(97 + a) + chr(97 + b)))
    lines = [str(len(cases))]
    for s, x in cases:
        lines += ["30 2 1", s, x]
    T["fun2-d"].append(mk("\n".join(lines), py_fun2_d))
    lines = ["300"]
    for _ in range(300):
        s = "".join(RNG.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(600))
        x = "".join(RNG.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(40))
        lines += ["600 40 20", s, x]
    T["fun2-d"].append(mk("\n".join(lines), py_fun2_d))

    # ---- fun2-e
    start("fun2-e")
    for it in range(12):
        n = RNG.randint(1, 7)
        ab = [(RNG.randint(-20, 20), RNG.randint(-8, 8)) for _ in range(n)]
        T["fun2-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % x for x in ab), py_fun2_e_brute))
    T["fun2-e"].append(mk("1\n-1000000000 -1000000000", py_fun2_e))
    T["fun2-e"].append(mk("4\n5 0\n-3 0\n5 0\n2 0", py_fun2_e))
    T["fun2-e"].append(mk("3\n0 -1000000000\n0 -1000000000\n0 -1000000000", py_fun2_e))
    n = 100
    ab = [(RNG.randint(-10 ** 9, 10 ** 9), RNG.randint(-10 ** 9, 10 ** 9)) for _ in range(n)]
    T["fun2-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % x for x in ab), py_fun2_e))
    n = 20000
    ab = [(RNG.randint(-10 ** 9, 10 ** 9), RNG.randint(-10 ** 9, 10 ** 9)) for _ in range(n)]
    T["fun2-e"].append(mk(str(n) + "\n" + "\n".join("%d %d" % x for x in ab), py_fun2_e))

    # ---- fun2-f
    start("fun2-f")
    for it in range(15):
        n = RNG.randint(2, 9)
        k = RNG.randint(1, n - 1)
        x = RNG.randint(k + 1, n)
        t = RNG.randint(1, n)
        c = RNG.randint(1, t)
        a = [RNG.randint(0, 12) for _ in range(n)]
        p = "".join(RNG.choice("01") for _ in range(n))
        m = RNG.randint(1, max(1, sum(a) + 3))
        inp = "%d %d %d %d %d %d\n%s\n%s" % (n, m, k, x, t, c, " ".join(map(str, a)), p)
        exp = kamui_bf(n, m, k, x, t, c, a, p)
        T["fun2-f"].append({"in": inp, "out": str(exp)})
    n = 150
    k, x, t, c = 3, 40, 7, 3
    a = [RNG.randint(0, 10 ** 9) for _ in range(n)]
    p = "".join(RNG.choice("01") for _ in range(n))
    m = sum(a) // 3
    inp = "%d %d %d %d %d %d\n%s\n%s" % (n, m, k, x, t, c, " ".join(map(str, a)), p)
    assert kamui_dp(n, m, k, x, t, c, a, p) == kamui_multiset(n, m, k, x, t, c, a, p)
    T["fun2-f"].append({"in": inp, "out": str(kamui_dp(n, m, k, x, t, c, a, p))})
    n = 2000
    k, x, t, c = 1, 2000, 1, 1
    a = [RNG.randint(0, 10 ** 9) for _ in range(n)]
    p = "".join(RNG.choice("01") for _ in range(n))
    m = sum(a) // 2
    inp = "%d %d %d %d %d %d\n%s\n%s" % (n, m, k, x, t, c, " ".join(map(str, a)), p)
    T["fun2-f"].append({"in": inp, "out": str(kamui_dp(n, m, k, x, t, c, a, p))})
    n = 2000
    k, x, t, c = 2, 500, 3, 2
    a = [RNG.randint(0, 10 ** 9) for _ in range(n)]
    p = "".join(RNG.choice("01") for _ in range(n))
    m = 10 ** 18
    inp = "%d %d %d %d %d %d\n%s\n%s" % (n, m, k, x, t, c, " ".join(map(str, a)), p)
    T["fun2-f"].append({"in": inp, "out": str(kamui_dp(n, m, k, x, t, c, a, p))})
    return T


# ---------------------------------------------------------------- C++ 验证

def verify_cpp(tests):
    print("== C++ 参考解逐测试验证 ==", flush=True)
    tmp = os.path.join(HERE, ".verify")
    os.makedirs(tmp, exist_ok=True)
    all_ok = True
    for p in P:
        pid = p["id"]
        src = os.path.join(tmp, pid + ".cpp")
        exe = os.path.join(tmp, pid + ".exe")
        with open(src, "w", encoding="utf-8", newline="\n") as f:
            f.write(SOL[pid])
        r = subprocess.run([GPP, "-std=c++17", "-O2", "-o", exe, src],
                           capture_output=True, text=True, creationflags=CREATE_NO_WINDOW)
        if r.returncode != 0:
            print(pid, "CE:", r.stderr[:500])
            all_ok = False
            continue
        worst_ms = 0
        ok = True
        for i, t in enumerate(tests[pid], 1):
            inp = t["in"]
            if not inp.endswith("\n"):
                inp += "\n"
            tl = p["time_limit"] + 3
            try:
                rr = subprocess.run([exe], input=inp, capture_output=True, text=True,
                                    encoding="utf-8", errors="replace", timeout=tl,
                                    creationflags=CREATE_NO_WINDOW)
            except subprocess.TimeoutExpired:
                print(pid, "case", i, "TLE")
                ok = False
                all_ok = False
                continue
            ms = 0
            if rr.returncode != 0:
                print(pid, "case", i, "RE", rr.returncode, rr.stderr[:200])
                ok = False
                all_ok = False
                continue
            if norm_out(rr.stdout) != norm_out(t["out"]):
                print(pid, "case", i, "WA")
                print("  expect:", t["out"][:200])
                print("  actual:", rr.stdout[:200])
                ok = False
                all_ok = False
        print(pid, "PASS" if ok else "FAIL", "(%d tests)" % len(tests[pid]), flush=True)
    return all_ok


def verify_samples():
    """样例必须与 Python 参考一致（fun1-d/fun2-d 为改编新样例，同样校验）。"""
    solvers = {
        "fun1-a": py_fun1_a, "fun1-b": py_fun1_b, "fun1-c": py_fun1_c_brute,
        "fun1-d": py_fun1_d, "fun1-e": py_fun1_e_brute, "fun1-f": py_fun1_f_brute,
        "fun2-a": py_fun2_a, "fun2-b": py_fun2_b, "fun2-c": py_fun2_c_brute,
        "fun2-d": py_fun2_d, "fun2-e": py_fun2_e_brute, "fun2-f": py_fun2_f,
    }
    for p in P:
        for i, s in enumerate(p["samples"], 1):
            got = solvers[p["id"]](s["in"])
            assert norm_out(got) == norm_out(s["out"]), (p["id"], "sample", i, got[:200], s["out"][:200])
    print("== 全部样例与参考实现一致 ==", flush=True)


# ---------------------------------------------------------------- 合并

def build_entries(tests):
    entries = []
    for p in P:
        pid = p["id"]
        code = SOL[pid]
        lines = len([x for x in code.splitlines() if x.strip()])
        e = dict(p)
        e["tests"] = tests[pid]
        e["code_files"] = [{"name": pid + ".cpp", "code": code}]
        e["hint_md"] = p["hints"][0] if p["hints"] else ""
        e["difficulty_note"] = "%s。知识点：%s。参考解约 %d 行非空代码。" % (
            p["source"].split("；")[0], "、".join(p["tags"]), lines)
        e["difficulty_factors"] = [
            {"name": nm, "level": lv, "note": nt} for nm, lv, nt in p["factors"]
        ]
        e.pop("factors", None)
        entries.append(e)
    return entries


def merge(entries):
    path = os.path.join(ROOT, "data", "problems.json")
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    bak = path + ".bak-fun17-20261122"
    if not os.path.exists(bak):
        with open(bak, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
    existing = {p["id"] for p in data["problems"]}
    added = 0
    for e in entries:
        if e["id"] in existing:
            data["problems"] = [e if p["id"] == e["id"] else p for p in data["problems"]]
        else:
            data["problems"].append(e)
            added += 1
    meta = data["meta"]
    meta["count"] = len(data["problems"])
    counts = meta.setdefault("counts", {})
    counts["contest"] = sum(1 for p in data["problems"] if p["kind"] == "contest")
    dc = meta.setdefault("difficulty_counts", {})
    for lv in range(1, 8):
        dc[str(lv)] = sum(1 for p in data["problems"] if p.get("difficulty") == lv)
    chs = meta.setdefault("chapters", [])
    if 35 not in chs:
        chs.append(35)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)
    sol_dir = os.path.join(ROOT, "data", "solutions")
    for e in entries:
        with open(os.path.join(sol_dir, e["id"] + ".cpp"), "w", encoding="utf-8", newline="\n") as f:
            f.write(e["code_files"][0]["code"])
    print("合并完成：新增 %d 题，题库共 %d 题" % (added, meta["count"]), flush=True)


def main():
    t0 = time.time()
    verify_samples()
    cross_checks()
    tests = gen_tests()
    for pid, ts in tests.items():
        sizes = [len(t["in"]) for t in ts]
        print(pid, "tests=%d max_in=%dKB" % (len(ts), max(sizes) // 1024), flush=True)
    ok = verify_cpp(tests)
    if not ok:
        print("存在失败，未合并")
        sys.exit(1)
    entries = build_entries(tests)
    out = os.path.join(HERE, "fun17_problems.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=1)
    print("已写出", out, flush=True)
    if "--merge" in sys.argv:
        merge(entries)
    print("总耗时 %.1fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()