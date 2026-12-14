# -*- coding: utf-8 -*-
"""第 26–29 章题目测试数据生成器。"""
import random
from common import L, F, arr, ra, rs, rtree_edges, rgraph_edges, rdag_edges, rgrid

SPECS = {}


def reg(pid):
    def deco(fn):
        SPECS[pid] = fn
        return fn
    return deco


# ================= 第 26 章 =================
@reg('lqa26-e1')
def _(r):
    return [F(rs(r, n, '01?')) for n in (1, 6, 500, 20000)]


@reg('lqa26-e2')
def _(r):
    return [F(L(1)), F(L(7)), F(L(10 ** 6)), F(L(10 ** 18))]


@reg('lqa26-e3')
def _(r):
    out = []
    for n in (1, 3, 500, 5000):
        out.append(F(L(n), arr(ra(r, n, 1, 10 ** 9))))
    return out


@reg('lqa26-p1')
def _(r):
    out = []
    for d, ln in ((1, 1), (2, 7), (10, 100), (50, 1000)):
        lines = [str(d)]
        for _ in range(d):
            n = ln
            lines.append(rs(r, n, '01'))
            lines.append(rs(r, n, '01'))
        out.append(F(*lines))
    return out


@reg('lqa26-p2')
def _(r):
    out = []
    for N, K in ((2, 1), (5, 3), (500, 100), (3000, 1500)):
        out.append(F(L(N, K), arr(ra(r, N, 0, 10 ** 8))))
    return out


@reg('lqa26-p3')
def _(r):
    """基环树：n 点 n 边连通无向简单图（参考解是枚举版，只能小规模）。"""
    out = []
    for n in (3, 4, 6, 8):
        edges = set()
        perm = list(range(1, n + 1))
        r.shuffle(perm)
        for i in range(1, n):  # 先连成树
            u, v = perm[r.randrange(0, i)], perm[i]
            edges.add((min(u, v), max(u, v)))
        while len(edges) < n:  # 再加一条边形成唯一环
            u, v = r.randint(1, n), r.randint(1, n)
            if u != v:
                edges.add((min(u, v), max(u, v)))
        lines = [str(n), arr([r.randint(0, 1) for _ in range(n)])]
        lines += [L(u, v) for u, v in sorted(edges)]
        out.append(F(*lines))
    return out


@reg('lqa26-p4')
def _(r):
    out = []
    for t, n in ((1, 1), (4, 5), (20, 50), (50, 200)):
        lines = [str(t)]
        for _ in range(t):
            lines.append(str(n))
            lines.append(arr(ra(r, n, 0, 10 ** 9)))
        out.append(F(*lines))
    return out


# ================= 第 27 章 =================
@reg('lqa27-e1')
def _(r):
    out = []
    for n in (1, 5, 300, 3000):
        out.append(F(L(n), arr(ra(r, n, 0, 10 ** 9))))
    return out


# lqa27-e2：参考解从 argv 取参数、不读 stdin，判题口传不了参数，跳过（保留原样例）。

@reg('lqa27-p1')
def _(r):
    out = []
    for n in (1, 5, 1000, 20000):
        out.append(F(L(n), arr(ra(r, n, 1, 10 ** 9))))
    return out


@reg('lqa27-p2')
def _(r):
    out = []
    for n, m in ((1, 1), (11, 3), (2000, 2000), (20000, 5000)):
        a = sorted(ra(r, n, 0, 10 ** 9))
        qs = [r.choice(a) for _ in range(m)]
        out.append(F(L(n, m), arr(a), arr(qs)))
    return out


@reg('lqa27-p3')
def _(r):
    out = []
    for n, m in ((1, 1), (4, 2), (1000, 1000), (20000, 5000)):
        a = ra(r, n, 1, 10 ** 4)
        lines = [str(n), arr(a), str(m)]
        for _ in range(m):
            l = r.randint(1, n); rr = r.randint(l, n)
            lines.append(L(l, rr))
        out.append(F(*lines))
    return out


@reg('lqa27-p4')
def _(r):
    out = []
    for _ in range(4):
        out.append(F(arr(ra(r, 10, 100, 200)), L(r.randint(100, 120))))
    return out


# ================= 第 28 章（四套模拟卷）=================
@reg('lqa28-j1-t1')
def _(r):
    out = []
    for n in (1, 6, 500, 5000):
        lines = [str(n)]
        onboard = 0
        for _ in range(n):
            down = r.randint(0, max(0, onboard))
            onboard -= down
            up = r.randint(0, 10 ** 6)
            onboard += up
            lines.append(L(down, up))
        out.append(F(*lines))
    return out


@reg('lqa28-j1-t2')
def _(r):
    out = []
    for n in (1, 5, 500, 3000):
        ids = r.sample(range(1, 10 ** 9), n) if n <= 3000 else [r.randint(1, 10 ** 9) for _ in range(n)]
        lines = [str(n)] + [L(i, r.randint(1, 10 ** 9)) for i in ids]
        out.append(F(*lines))
    return out


@reg('lqa28-j1-t3')
def _(r):
    return [F(L(0)), F(L(1)), F(L(137)), F(L(10 ** 9))]


@reg('lqa28-j1-t4')
def _(r):
    return [F('()'), F('(]'), F(rs(r, 50, '()[]{}')), F(rs(r, 2000, '()[]{}'))]


@reg('lqa28-j1-t5')
def _(r):
    out = []
    for n in (1, 6, 500, 5000):
        out.append(F(L(n), arr(ra(r, n, -10 ** 9, 10 ** 9))))
    return out


@reg('lqa28-j1-t6')
def _(r):
    out = []
    # 价格必须和预算同量级，否则"两件总价不超过 S"一对都凑不出来，答案全是 0
    for n, s, hi in ((1, 1, 1), (5, 10, 12), (500, 1000, 400),
                     (2000, 200000, 100000), (3000, 10 ** 6, 10 ** 6)):
        out.append(F(L(n, s), arr(ra(r, n, 1, hi))))
    return out


@reg('lqa28-j2-t1')
def _(r):
    out = []
    for la, lb in ((1, 1), (5, 3), (200, 180), (900, 800)):
        out.append(F(rs(r, la, 'abc'), rs(r, lb, 'abc')))
    return out


@reg('lqa28-j2-t2')
def _(r):
    out = []
    for n, C in ((1, 1), (3, 10), (50, 500), (100, 1000)):
        lines = [L(n, C)] + [L(r.randint(1, 1000), r.randint(1, 1000)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa28-j2-t3')
def _(r):
    out = []
    for n, C in ((1, 1), (3, 10), (50, 500), (100, 1000)):
        lines = [L(n, C)] + [L(r.randint(1, 1000), r.randint(1, 1000), r.randint(1, 100)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa28-j2-t4')
def _(r):
    out = []
    for la, lb in ((1, 1), (6, 7), (200, 180), (400, 350)):
        out.append(F(rs(r, la, 'abcd'), rs(r, lb, 'abcd')))
    return out


@reg('lqa28-j2-t5')
def _(r):
    out = []
    for n in (2, 4, 30, 60):
        out.append(F(L(n), arr(ra(r, n + 1, 1, 100))))
    return out


@reg('lqa28-j2-t6')
def _(r):
    out = []
    for n, C in ((1, 1), (4, 5), (50, 500), (100, 1000)):
        out.append(F(L(n, C), arr(ra(r, n, 1, 1000))))
    return out


@reg('lqa28-j3-t1')
def _(r):
    out = []
    for n in (1, 3, 6, 8):
        pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
        m = r.randint(0, len(pairs))
        chosen = r.sample(pairs, m) if m else []
        out.append(F(L(n, m), *[L(u, v) for u, v in chosen]) if chosen else F(L(n, 0)))
    return out


@reg('lqa28-j3-t2')
def _(r):
    out = []
    for n, m in ((2, 1), (5, 5), (300, 600), (3000, 6000)):
        edges = rgraph_edges(r, n, m, connected=True)
        out.append(F(L(n, len(edges), 1, n), *[L(u, v) for u, v in edges]))
    return out


@reg('lqa28-j3-t3')
def _(r):
    out = []
    for n, m, q in ((1, 0, 1), (5, 3, 2), (500, 400, 300), (3000, 2000, 2000)):
        lines = [L(n, m, q)]
        lines += [L(r.randint(1, n), r.randint(1, n)) for _ in range(m)]
        lines += [L(r.randint(1, n), r.randint(1, n)) for _ in range(q)]
        out.append(F(*lines))
    return out


@reg('lqa28-j3-t4')
def _(r):
    out = []
    for n, m in ((2, 1), (4, 5), (300, 600), (3000, 6000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 9))
        out.append(F(L(n, len(edges), 1, n), *[L(u, v, w) for u, v, w in edges]))
    return out


@reg('lqa28-j3-t5')
def _(r):
    out = []
    for n, m in ((2, 1), (4, 5), (300, 600), (2000, 4000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 9))
        out.append(F(L(n, len(edges)), *[L(u, v, w) for u, v, w in edges]))
    return out


@reg('lqa28-j3-t6')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 4), (300, 600), (3000, 6000)):
        edges = rdag_edges(r, n, m)
        out.append(F(L(n, len(edges)), *[L(u, v) for u, v in edges]))
    return out


@reg('lqa28-j4-t1')
def _(r):
    return [F(L(1, 1)), F(L(1, 10)), F(L(1, 10 ** 6)), F(L(1, 10 ** 9))]


@reg('lqa28-j4-t2')
def _(r):
    out = []
    for n in (1, 5, 500, 5000):
        edges = rtree_edges(r, n) if n > 1 else []
        lines = [str(n), arr(ra(r, n, 1, 10 ** 9))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa28-j4-t3')
def _(r):
    out = []
    for n in (2, 3, 50, 120):
        edges = rgraph_edges(r, n, n * (n - 1) // 2 if n <= 50 else n * 4, connected=True, weight=(1, 10 ** 9))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa28-j4-t4')
def _(r):
    out = []
    for n, W, V in ((1, 1, 1), (4, 8, 6), (50, 50, 50), (100, 100, 100)):
        lines = [L(n, W, V)]
        for _ in range(n):
            lines.append(L(r.randint(1, W), r.randint(1, V), r.randint(1, 10 ** 9)))
        out.append(F(*lines))
    return out


@reg('lqa28-j4-t5')
def _(r):
    out = []

    def grid(k, wlo, whi):
        edges = []
        for i in range(k):
            for j in range(k):
                u = i * k + j + 1
                if j + 1 < k:
                    edges.append((u, u + 1, r.randint(wlo, whi)))
                if i + 1 < k:
                    edges.append((u, u + k, r.randint(wlo, whi)))
        return k * k, edges

    out.append(F(L(2, 1, 1, 2), L(1, 2, 5)))
    for k in (3, 4, 8, 20):
        n, edges = grid(k, 1, 1)  # 全 1 权重 → 最短路条数等于组合数 C(2k-2,k-1)
        out.append(F(L(n, len(edges), 1, n), *[L(u, v, w) for u, v, w in edges]))
    for k in (6, 30):
        n, edges = grid(k, 1, 2)  # 混合权重，条数不再整齐
        out.append(F(L(n, len(edges), 1, n), *[L(u, v, w) for u, v, w in edges]))
    # 随机小图，多解与唯一解都会出现
    edges = rgraph_edges(r, 40, 90, connected=True, weight=(1, 3))
    out.append(F(L(40, len(edges), 1, 40), *[L(u, v, w) for u, v, w in edges]))
    return out


@reg('lqa28-j4-t6')
def _(r):
    out = []
    for n, C in ((1, 1), (3, 10), (50, 500), (100, 1000)):
        lines = [L(n, C)]
        for _ in range(n):
            t = r.randint(1, 3)
            cnt = r.randint(1, 100) if t == 3 else r.choice([0, 1])
            lines.append(L(t, r.randint(1, 100), r.randint(1, 100), cnt))
        out.append(F(*lines))
    return out


@reg('lqa28-p25')
def _(r):
    out = []
    for n in (3, 5, 500, 5000):
        out.append(F(L(n), arr(ra(r, n, 1, 10 ** 5))))
    return out


@reg('lqa28-p26')
def _(r):
    out = []
    # 矿洞坐标要落在 m 能走到的一侧，否则一颗都挖不到，答案整片是 0
    for n, m, span in ((1, 1, 1), (5, 4, 3), (500, 1000, 1500),
                       (3000, 10 ** 5, 2 * 10 ** 5)):
        coords = [r.randint(-span, span) for _ in range(n)]
        out.append(F(L(n, m), arr(coords)))
    # 一半近一半远：考察"只挖得到近处那批"的边界
    n, m = 600, 50
    coords = [r.randint(-40, 40) for _ in range(n // 2)]
    coords += [r.randint(10 ** 5, 10 ** 6) for _ in range(n // 2)]
    r.shuffle(coords)
    out.append(F(L(n, m), arr(coords)))
    return out


@reg('lqa28-p27')
def _(r):
    out = []
    for n in (1, 3, 500, 3000):
        out.append(F(L(n), arr(ra(r, n, 0, 10 ** 9))))
    return out


@reg('lqa28-p28')
def _(r):
    out = []
    for n1, n2, m in ((1, 1, 1), (3, 3, 10), (50, 40, 500), (500, 500, 3000)):
        out.append(F(L(n1, n2), str(m), arr(ra(r, m, 0, min(10 ** 4, n1 + n2)))))
    return out


# ================= 第 29 章 =================@reg('lqa29-e1')
def _(r):
    out = []
    for n in (1, 3, 7):
        out.append(F(L(n), arr(ra(r, n, 0, 5))))
    return out


@reg('lqa29-e2')
def _(r):
    out = []
    for L0, k in ((20, 0), (30, 3), (35, 5), (40, 8)):
        if k:
            out.append(F(L(L0, k), arr(ra(r, k, 1, 12))))
        else:
            out.append(F(L(L0, k), ''))
    return out


@reg('lqa29-e3')
def _(r):
    out = []
    for _ in range(3):
        out.append(F(arr(ra(r, 5, 0, 4)), arr(ra(r, 5, 0, 3))))
    return out


@reg('lqa29-p1')
def _(r):
    out = []
    for n, m in ((1, 1), (4, 7), (1000, 3000), (5000, 10000)):
        lines = [L(n, m)]
        for _ in range(m):
            lines.append(L(r.randint(1, 2), r.randint(1, n), r.randint(1, n)))
        out.append(F(*lines))
    return out


@reg('lqa29-p2')
def _(r):
    out = []
    for n, m in ((1, 0), (4, 6), (1000, 3000), (5000, 10000)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges), 1)] + [L(u, v, r.randint(1, 10 ** 4)) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa29-p3')
def _(r):
    out = []
    for T, M in ((1, 1), (70, 3), (500, 30), (1000, 80)):
        lines = [L(T, M)] + [L(r.randint(1, min(T, 1000)), r.randint(1, 100)) for _ in range(M)]
        out.append(F(*lines))
    return out
