# -*- coding: utf-8 -*-
"""第 0–10 章题目测试数据生成器。"""
import random
from common import L, F, arr, ra, rs, rtree_edges, rgraph_edges, rdag_edges, rgrid

SPECS = {}


def reg(pid):
    def deco(fn):
        SPECS[pid] = fn
        return fn
    return deco


# ================= 第 0 章 =================
@reg('lqa00-e1')
def _(r):
    return [F(L(*([1] * 8))), F(L(*([60] * 8))), F(L(*ra(r, 8, 1, 60))), F(L(*ra(r, 8, 1, 60)))]


@reg('lqa00-e2')
def _(r):
    return [F(L(0)), F(L(1)), F(L(7)), F(L(10))]


@reg('lqa00-p1')
def _(r):
    return [F(L(1)), F(L(86399999)), F(L(r.randint(10 ** 11, 10 ** 12))), F(L(10 ** 18 - 1))]


@reg('lqa00-p2')
def _(r):
    return [F(L(1), L(1)), F(L(13), L(5)), F(L(10 ** 5), L(777)), F(L(10 ** 6), L(10 ** 6 - 1))]


@reg('lqa00-p3')
def _(r):
    return [F(L(1), L(5)),
            F(L(3), arr(ra(r, 3, 1, 20))),
            F(L(50), arr(ra(r, 50, 1, 1000))),
            F(L(1000), arr(ra(r, 1000, 1, 10 ** 6)))]


# ================= 第 1 章 =================
def _entry_lines(r, t):
    names = set()
    out = [str(t)]
    for _ in range(t):
        n = r.randint(1, 100) if t == 1 else r.randint(1, 30)
        out.append(str(n))
        for _ in range(n):
            while True:
                nm = rs(r, r.randint(2, 8), 'abcdefghijklmnopqrstuvwxyz')
                if nm not in names:
                    names.add(nm)
                    break
            out.append('%s %d %d' % (nm, r.randint(1, 10 ** 6), r.randint(1, 10 ** 6)))
    return F(*out)


@reg('lqa01-e1')
def _(r):
    return [_entry_lines(r, 1), _entry_lines(r, 3), _entry_lines(r, 5), _entry_lines(r, 10)]


def _order(r):
    ymd = '%04d%02d%02d' % (r.randint(2019, 2026), r.randint(1, 12), r.randint(1, 28))
    code = rs(r, 3, '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    return ymd + '-' + code, code


@reg('lqa01-e2')
def _(r):
    out = []
    for i in range(4):
        o, c = _order(r)
        if i >= 2:  # 后两组给一个对不上的目标码
            other = rs(r, 3, '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            if other == c:
                other = 'Z' + c[1:]
            c = other
        out.append(F(o + ' ' + c))
    return out


@reg('lqa01-e3')
def _(r):
    out = []
    for n in (1, 5, 1000, 10 ** 5):
        ids = r.sample(range(1, 10 ** 9), n) if n <= 5000 else [r.randint(1, 10 ** 9) for _ in range(n)]
        lines = [str(n)] + ['%d %d' % (i, r.randint(1, 10 ** 9)) for i in ids]
        out.append(F(*lines))
    return out


@reg('lqa01-e4')
def _(r):
    return [F(L(3), arr(ra(r, 3, 1, 10 ** 9))),
            F(L(7), arr(ra(r, 7, 1, 20))),
            F(L(1000), arr(ra(r, 1000, 1, 10 ** 9))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, 1, 10 ** 9)))]


@reg('lqa01-p1')
def _(r):
    return [F(arr([100] * 10), L(100)),
            F(arr([200] * 10), L(120)),
            F(arr(ra(r, 10, 100, 200)), L(r.randint(100, 200))),
            F(arr(ra(r, 10, 100, 200)), L(r.randint(100, 200)))]


@reg('lqa01-p2')
def _(r):
    return []  # 无标准输入，保留原样（程序不读入）


@reg('lqa01-p3')
def _(r):
    out = []
    for n, m in ((5, 3), (20, 10), (500, 200), (5000, 2000)):
        m = min(m, n)
        if (3 * m) // 2 > n:
            m = (2 * n) // 3
        ids = r.sample(range(1000, 10000), n)
        lines = [L(n, m)] + ['%d %d' % (i, r.randint(1, 100)) for i in ids]
        out.append(F(*lines))
    return out


@reg('lqa01-p4')
def _(r):
    out = []
    for n, m in ((2, 6), (10, 20), (1000, 2000), (20000, 20000)):
        vs = ra(r, n, 1, 10 ** 9)
        times = sorted(r.sample(range(1, 10 ** 6), m))
        lines = [L(n, m), arr(vs)]
        for a in times:
            lines.append(L(a, r.randint(1, n), r.randint(1, 10 ** 9), r.randint(1, 10 ** 9)))
        out.append(F(*lines))
    return out


# ================= 第 3 章 =================
@reg('lqa03-e1')
def _(r):
    return [F(L(1), L(1)),
            F(L(5), arr([3, 6, 2, 2, 7])),
            F(L(500), arr(ra(r, 500, 1, 1000))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, 1, 10 ** 5)))]


@reg('lqa03-e2')
def _(r):
    out = []
    for n in (1, 4, 12, 20):
        B = r.randint(1, 30 * n)
        lines = [L(n, B)] + [L(r.randint(1, 30), r.randint(1, 30)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa03-p1')
def _(r):
    return [F(L(1, 1)), F(L(3, 6)), F(L(1000, 1000)), F(L(10 ** 5, 10 ** 5))]


@reg('lqa03-p2')
def _(r):
    return [F(L(1)), F(L(24)), F(L(10 ** 5)), F(L(10 ** 7))]


@reg('lqa03-p3')
def _(r):
    return [F(L(6)), F(L(8)), F(L(10)), F(L(13))]


# ================= 第 4 章 =================
@reg('lqa04-p1')
def _(r):
    return [F(L(1), arr([1])),
            F(L(4), arr([1, 3, 6, 9])),
            F(L(2000), arr(ra(r, 2000, 1, 1000))),
            F(L(2 * 10 ** 5), arr(ra(r, 2 * 10 ** 5, 1, 1000)))]


@reg('lqa04-p2')
def _(r):
    out = []
    for n, m in ((2, 3), (6, 10), (50, 1000), (100, 10 ** 6)):
        a0 = r.randint(1, 10 ** 6)
        d = r.randint(1, 5000)
        vals = [a0 + d * i for i in range(n)]
        out.append(F(L(n, m), arr(vals)))
    return out


@reg('lqa04-p3')
def _(r):
    out = []
    for k, t, m in ((1, 1, 1), (3, 3, 100), (1000, 500, 10 ** 6), (10 ** 5, 10 ** 5, 10 ** 9)):
        pattern = ra(r, k, 1, 10 ** 5)
        target = r.choice(pattern)  # t 是班次编号，必须在周期里出现过
        out.append(F(L(k, target, m), arr(pattern)))
    return out


# ================= 第 5 章 =================
def _rand_date(r):
    import datetime
    y = r.randint(1, 9999)
    mo = r.randint(1, 12)
    d = r.randint(1, 28)
    return y, mo, d


@reg('lqa05-e1')
def _(r):
    out = []
    for _ in range(4):
        y1, m1, d1 = _rand_date(r)
        y2, m2, d2 = _rand_date(r)
        out.append(F(L(y1, m1, d1), L(y2, m2, d2), L(r.randint(0, 6))))
    return out


@reg('lqa05-e2')
def _(r):
    return [F(L(0, 2)),
            F(L(2022, 9)),
            F(L(r.randint(1, 10 ** 6), r.randint(2, 16))),
            F(L(2 ** 31 - 1, 16))]


# ================= 第 6 章 =================
@reg('lqa06-e1')
def _(r):
    return [F(L(0)), F(L(85)), F(L(r.randint(1, 10 ** 6))), F(L(2 ** 31 - 1))]


@reg('lqa06-e2')
def _(r):
    out = []
    for pairs in (1, 3, 50, 1000):
        vals = []
        for _ in range(pairs):
            v = r.randint(0, 10 ** 9)
            vals += [v, v]
        vals.append(r.randint(0, 10 ** 9))
        r.shuffle(vals)
        out.append(F(L(len(vals)), arr(vals)))
    return out


@reg('lqa06-e3')
def _(r):
    return [F(L(2), arr([0, 0])),
            F(L(6), arr([1, 2, 4, 9, 2, 7])),
            F(L(500), arr(ra(r, 500, 0, 2 ** 20))),
            F(L(2 * 10 ** 5), arr(ra(r, 2 * 10 ** 5, 0, 2 ** 20)))]


@reg('lqa06-e4')
def _(r):
    return [F(L(1), arr([0])),
            F(L(5), arr([1, 2, 3, 4, 5])),
            F(L(1000), arr(ra(r, 1000, 0, 2 ** 20))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, 0, 2 ** 20)))]


@reg('lqa06-p1')
def _(r):
    return [F(L(0)), F(L(1314520)), F(L(r.randint(1, 2 ** 31))), F(L(2 ** 32 - 1))]


@reg('lqa06-p2')
def _(r):
    out = []
    for pairs in (1, 5, 2000, 50000):
        vals = []
        for _ in range(pairs):
            v = r.randint(1, 10 ** 9)
            vals += [v, v]
        vals.append(r.randint(1, 10 ** 9))
        r.shuffle(vals)
        out.append(F(L(len(vals)), arr(vals)))
    return out


@reg('lqa06-p3')
def _(r):
    out = []
    for n in (2, 5, 1000, 20000):
        m = r.randint(0, 10 ** 9)
        ops = ['AND', 'OR', 'XOR']
        lines = [L(n, m)] + ['%s %d' % (r.choice(ops), r.randint(0, 10 ** 9)) for _ in range(n)]
        out.append(F(*lines))
    return out


# ================= 第 7 章 =================
@reg('lqa07-e1')
def _(r):
    return [F(L(1, 1)), F(L(10, 3)), F(L(10 ** 5, 10 ** 5)), F(L(10 ** 6, 10 ** 6))]


@reg('lqa07-e2')
def _(r):
    out = []
    for n in (1, 6, 1000, 10 ** 5):
        out.append(F(L(n), arr([r.randrange(n) for _ in range(n)])))
    return out


@reg('lqa07-e3')
def _(r):
    out = []
    for t in (1, 4, 50, 100):
        lines = [str(t)] + [L(r.randint(1, 10 ** 6), r.randint(1, 3)) for _ in range(t)]
        out.append(F(*lines))
    return out


@reg('lqa07-p1')
def _(r):
    return [F(L(1), L(5)),
            F(L(5), arr([3, 1, 4, 1, 5])),
            F(L(2000), arr(ra(r, 2000, -10 ** 9, 10 ** 9))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, -10 ** 9, 10 ** 9)))]


@reg('lqa07-p2')
def _(r):
    out = []
    for n in (1, 10, 10 ** 4, 5 * 10 ** 5):
        out.append(F(L(n), arr(ra(r, n, 0, 100))))
    return out


@reg('lqa07-p3')
def _(r):
    return [F(L(1), L(0)),
            F(L(7), arr([1, 2, 3, 4, 5, 6, 7])),
            F(L(999), arr(ra(r, 999, 0, 10 ** 9))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, 0, 10 ** 9)))]


# ================= 第 8 章 =================
@reg('lqa08-e1')
def _(r):
    out = []
    for n, m in ((1, 1), (3, 3), (1000, 1000), (20000, 20000)):
        lines = [L(n, m)]
        for _ in range(m):
            lines.append(L(r.randint(0, 1), r.randint(1, n)))
        out.append(F(*lines))
    return out


@reg('lqa08-e2')
def _(r):
    out = []
    for n in (1, 3, 500, 5000):
        xs = ra(r, n, 0, 10 ** 9)
        ys = ra(r, n, 0, 10 ** 9)
        out.append(F(L(n), *([str(v) for v in xs + ys])))
    return out


@reg('lqa08-e3')
def _(r):
    out = []
    for n, q in ((1, 1), (5, 3), (1000, 1000), (20000, 20000)):
        base = sorted(ra(r, n, 0, 10 ** 9))
        lines = [L(n, q), arr(base)] + [str(r.randint(0, 10 ** 9)) for _ in range(q)]
        out.append(F(*lines))
    return out


@reg('lqa08-e4')
def _(r):
    """冶炼金属：每组 A、B 必须来自同一个真实 V0，否则答案区间会空掉。"""
    out = []
    for n in (1, 3, 100, 1000):
        v0 = r.randint(1, 300)
        lines = [str(n)]
        for _ in range(n):
            b = r.randint(1, 10 ** 9 // v0)
            a = v0 * b + r.randint(0, v0 - 1)
            lines.append(L(a, b))
        out.append(F(*lines))
    return out


@reg('lqa08-e5')
def _(r):
    out = []
    for n, k in ((1, 0), (3, 1), (1000, 5000), (20000, 10 ** 6)):
        a = ra(r, n, 1, 10 ** 9)
        out.append(F(L(n, k), arr(a)))
    return out


@reg('lqa08-e6')
def _(r):
    out = []
    for n, x in ((2, 1), (5, 1), (100, 5), (2000, 10)):
        h = [r.choice([0, 0, r.randint(1, 10 ** 4)]) for _ in range(n - 1)]
        out.append(F(L(n, x), arr(h)))
    return out


@reg('lqa08-p1')
def _(r):
    out = []
    for n, m in ((1, 1), (11, 3), (1000, 1000), (20000, 2000)):
        a = sorted(ra(r, n, 0, 10 ** 6))
        qs = [r.choice(a + [r.randint(0, 10 ** 6)]) for _ in range(m)]
        out.append(F(L(n, m), arr(a), arr(qs)))
    return out


@reg('lqa08-p2')
def _(r):
    out = []
    for n in (1, 4, 2000, 20000):
        c = r.randint(1, 10 ** 6)
        out.append(F(L(n, c), arr(ra(r, n, 0, 10 ** 6))))
    return out


@reg('lqa08-p3')
def _(r):
    out = []
    for n in (1, 4, 1000, 20000):
        hs = ra(r, n, 1, 4 * 10 ** 5)
        m = r.randint(1, max(1, sum(hs) - 1))
        out.append(F(L(n, m), arr(hs)))
    return out


@reg('lqa08-p4')
def _(r):
    out = []
    for c in (1, 3, 100, 1000):
        lines = [str(c)]
        for _ in range(c):
            t = r.randint(0, 100)
            v = r.randint(0, 10 ** 6)
            l = v * t + r.randint(0, 10 ** 6)
            lines.append(L(l, v, t))
        out.append(F(*lines))
    return out


# ================= 第 9 章 =================
@reg('lqa09-e1')
def _(r):
    out = []
    for n, m, q in ((1, 1, 1), (3, 4, 5), (100, 100, 200), (500, 500, 1000)):
        lines = [L(n, m, q)]
        for _ in range(n):
            lines.append(arr(ra(r, m, 0, 10 ** 9)))
        for _ in range(q):
            x1 = r.randint(1, n); x2 = r.randint(x1, n)
            y1 = r.randint(1, m); y2 = r.randint(y1, m)
            lines.append(L(x1, y1, x2, y2))
        out.append(F(*lines))
    return out


@reg('lqa09-e2')
def _(r):
    out = []
    for n, m, k in ((1, 1, 1), (3, 4, 10), (50, 50, 5000), (200, 200, 10 ** 5)):
        lines = [L(n, m, k)]
        for _ in range(n):
            lines.append(arr(ra(r, m, 0, 1000)))
        out.append(F(*lines))
    return out


@reg('lqa09-e3')
def _(r):
    out = []
    for n, m in ((1, 1), (5, 3), (1000, 1000), (20000, 20000)):
        lines = [L(n, m)]
        for _ in range(m):
            l = r.randint(1, n); rr = r.randint(l, n)
            lines.append(L(l, rr))
        out.append(F(*lines))
    return out


@reg('lqa09-e4')
def _(r):
    out = []
    for n, q in ((1, 1), (5, 4), (1000, 1000), (20000, 20000)):
        a = ra(r, n, 0, 10 ** 9)
        lines = [L(n, q), arr(a)]
        for _ in range(q):
            l = r.randint(1, n); rr = r.randint(l, n)
            lines.append(L(l, rr))
        out.append(F(*lines))
    return out


@reg('lqa09-e5')
def _(r):
    return [F(L(1), L(1)),
            F(L(4), arr([1, 3, 6, 9])),
            F(L(2000), arr(ra(r, 2000, 1, 1000))),
            F(L(2 * 10 ** 5), arr(ra(r, 2 * 10 ** 5, 1, 1000)))]


@reg('lqa09-p1')
def _(r):
    """读取指令：W 必须是 C 的整数倍；k=W/C 不超过 1..n 的总和。"""
    out = []
    for t in (2, 3, 6, 10):
        lines = [str(t)]
        for _ in range(t):
            n = r.randint(1, 10 ** 5)
            c = r.randint(1, min(100, max(1, n)))
            kmax = n * (n + 1) // 2
            k = r.choice([0, r.randint(1, min(kmax, 10 ** 9 // max(1, c)))])
            w = k * c
            while w > 10 ** 9:
                k //= 2
                w = k * c
            lines.append(L(n, c, w))
        out.append(F(*lines))
    return out


@reg('lqa09-p2')
def _(r):
    out = []
    for n, m in ((1, 1), (4, 4), (1000, 1000), (20000, 20000)):
        x = r.randint(0, 2 ** 20 - 1)
        a = ra(r, n, 0, 2 ** 20 - 1)
        lines = [L(n, m, x), arr(a)]
        for _ in range(m):
            l = r.randint(1, n); rr = r.randint(l, n)
            lines.append(L(l, rr))
        out.append(F(*lines))
    return out


@reg('lqa09-p3')
def _(r):
    return [F(L(4), arr([1, -1, -2, 3])),
            F(L(5), arr([1, -1, -2, 3, 5])),
            F(L(1000), arr(ra(r, 1000, -10 ** 9, 10 ** 9))),
            F(L(10 ** 5), arr(ra(r, 10 ** 5, -10 ** 9, 10 ** 9)))]


# ================= 第 10 章 =================
@reg('lqa10-e1')
def _(r):
    out = []
    for n in (1, 6, 1000, 20000):
        a = sorted(ra(r, n, -10 ** 9, 10 ** 9))
        if n >= 2:
            i = r.randrange(n)
            j = r.randrange(n)
            target = a[i] + a[j]  # 保证至少有一组解，避免答案退化成 -1 -1
        else:
            target = a[0]
        out.append(F(L(n, target), arr(a)))
    # 再补一组故意无解的：target 超出任何两数之和的范围
    a = sorted(ra(r, 2000, 1, 10 ** 6))
    out.append(F(L(2000, 2 * 10 ** 9), arr(a)))
    return out


@reg('lqa10-e2')
def _(r):
    out = []
    for n in (1, 7, 1000, 20000):
        k = r.randint(1, n)
        out.append(F(L(n, k), arr(ra(r, n, 0, 10 ** 9))))
    return out


@reg('lqa10-e3')
def _(r):
    out = []
    for n, m in ((1, 1), (7, 3), (500, 20), (20000, 50)):
        m = min(m, n)
        base = list(range(1, m + 1)) + [r.randint(1, m) for _ in range(n - m)]
        r.shuffle(base)
        out.append(F(L(n, m), arr(base)))
    return out


@reg('lqa10-e4')
def _(r):
    out = []
    for n in (3, 6, 200, 1500):
        a = ra(r, n, -10 ** 9, 10 ** 9)
        if n >= 3:
            # 目标值取三数之和，否则巨大随机 target 几乎不可能被凑出来，答案会整齐地退化为 0
            i, j, k = r.sample(range(n), 3)
            target = a[i] + a[j] + a[k]
        else:
            target = sum(a)
        out.append(F(L(n, target), arr(a)))
    # 再来一组小值域，去重逻辑（同一三元组只算一次）才有机会被踩到
    n = 60
    a = [r.randint(-3, 3) for _ in range(n)]
    out.append(F(L(n, r.randint(-2, 2)), arr(a)))
    return out


@reg('lqa10-p1')
def _(r):
    vals = [10, 15, 10000, 1999999]
    return [F(L(v)) for v in vals]


@reg('lqa10-p2')
def _(r):
    out = []
    for n, m in ((1, 1), (12, 5), (1000, 20), (20000, 100)):
        m = min(m, n)
        base = list(range(1, m + 1)) + [r.randint(1, m) for _ in range(n - m)]
        r.shuffle(base)
        out.append(F(L(n, m), arr(base)))
    return out


@reg('lqa10-p3')
def _(r):
    out = []
    for n in (1, 4, 2000, 20000):
        c = r.randint(1, 10 ** 6)
        out.append(F(L(n, c), arr(ra(r, n, 0, 10 ** 6))))
    return out
