# -*- coding: utf-8 -*-
"""第 18–25 章题目测试数据生成器。"""
import random
from common import L, F, arr, ra, rs, rtree_edges, rgraph_edges, rdag_edges, rgrid

SPECS = {}


def reg(pid):
    def deco(fn):
        SPECS[pid] = fn
        return fn
    return deco


def _grid_st(mapchar, n, m, r):
    """造一张含恰好一个 S、一个 T 的网格。"""
    g = [['.'] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if r.random() < 0.2:
                g[i][j] = '#'
    a = (r.randrange(n), r.randrange(m))
    b = (r.randrange(n), r.randrange(m))
    while b == a:
        b = (r.randrange(n), r.randrange(m))
    g[a[0]][a[1]] = 'S'
    g[b[0]][b[1]] = 'T'
    return [''.join(row) for row in g]


# ================= 第 18 章 =================
@reg('lqa18-e1')
def _(r):
    out = []
    for n, m in ((1, 2), (4, 5), (20, 20), (60, 60)):
        if n * m < 2:
            continue
        out.append(F(L(n, m), *_grid_st(None, n, m, r)))
    return out


def _mine_chain(n, x0, y0, rnd, w=20):
    """在宽 w 的竖条里逐格走（每步只动 1 格），相邻两雷距离恰为 1，必然连锁。"""
    pts = []
    x, y, dx = x0, y0, 1
    for _ in range(n):
        pts.append((x, y, 1))
        nx = x + dx
        if nx < x0 or nx >= x0 + w:
            dx = -dx
            y += 1
        else:
            x = nx
    return pts


@reg('lqa18-e2')
def _(r):
    out = []
    # 0 颗雷
    out.append(F(L(0, 0)))
    # 孤立 2 颗 + 1 枚火箭（原样保留）
    out.append(F(L(2, 1), L(2, 2, 4), L(4, 4, 2), L(0, 0, 5)))

    def case(chains, rockets):
        mines = [m for ch in chains for m in ch]
        lines = [L(len(mines), len(rockets))]
        lines += [L(*m) for m in mines]
        lines += [L(*k) for k in rockets]
        return F(*lines)

    # 一条 50 颗的连锁链，火箭在链头
    c1 = _mine_chain(50, 100, 100, r)
    out.append(case([c1], [(100, 100, 0)]))
    # 两条链，只引爆第一条
    c2 = _mine_chain(80, 1000, 500, r)
    c3 = _mine_chain(80, 3000, 900, r)
    out.append(case([c2, c3], [(1000, 500, 0)]))
    # 大链 400 颗，火箭只炸链头，另加 5 颗远处孤立雷（不该被引爆）
    c4 = _mine_chain(400, 0, 300, r) + [(5000 + 10 * i, 5000, 1) for i in range(5)]
    out.append(case([c4], [(0, 300, 0)]))
    # 4 颗围成一圈（互相在半径 1 内），考察 visited 去重不死循环
    out.append(case([[(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]], [(0, 0, 0)]))
    return out


@reg('lqa18-e3')
def _(r):
    out = []
    for n, m in ((1, 1), (3, 3), (20, 20), (50, 50)):
        g = [''.join(r.choice('..S#') for _ in range(m)) for _ in range(n)]
        if 'S' not in ''.join(g):
            g[0] = 'S' + g[0][1:]
        out.append(F(L(n, m), *g))
    return out


@reg('lqa18-e4')
def _(r):
    out = []
    for n, m in ((1, 2), (3, 4), (20, 30), (60, 60)):
        out.append(F(L(n, m), *_grid_st(None, n, m, r)))
    return out


@reg('lqa18-e5')
def _(r):
    out = []
    for n, m in ((2, 2), (2, 3), (3, 3)):
        out.append(F(L(n, m), *rgrid(r, n, m, '01')))
    return out


@reg('lqa18-p1')
def _(r):
    out = []
    for n, m in ((1, 1), (3, 3), (50, 50), (200, 200)):
        out.append(F(L(n, m, r.randint(1, n), r.randint(1, m))))
    return out


@reg('lqa18-p2')
def _(r):
    out = []
    # 随机 k 基本不可能让 b 从 a 走到，答案会整齐地全是 -1；先修一条 ±1 的通道
    for n, a, b in ((1, 1, 1), (5, 1, 5), (5, 4, 3), (50, 25, 49), (200, 80, 76)):
        k = [r.randint(0, n) for _ in range(n)]
        for i in range(min(a, b), max(a, b) + 1):
            k[i - 1] = 1
        k[a - 1] = 1
        out.append(F(L(n, a, b), arr(k)))
    # 再来一组跳板式：a 一下跳到 b
    n, a, b = 40, 7, 31
    k = [r.randint(0, n) for _ in range(n)]
    k[a - 1] = b - a
    out.append(F(L(n, a, b), arr(k)))
    return out


@reg('lqa18-p3')
def _(r):
    """八数码：目标态是 123804765，必须从这里倒走，走 123456780 会造出不可达状态。"""
    out = []
    goal = list('123804765')

    def nbrs(pos):
        i, j = divmod(pos, 3)
        res = []
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + di, j + dj
            if 0 <= x < 3 and 0 <= y < 3:
                res.append(x * 3 + y)
        return res

    for steps in (0, 1, 12, 60, 200):
        s = goal[:]
        z = 4
        if steps == 0:
            out.append(F(''.join(s)))
            continue
        prev = -1
        for _ in range(steps):
            cand = [p for p in nbrs(z) if p != prev]  # 不走回头路，避免来回抵消
            nxt = r.choice(cand)
            s[z], s[nxt] = s[nxt], s[z]
            prev, z = z, nxt
        out.append(F(''.join(s)))
    return out


# ================= 第 19 章 =================
@reg('lqa19-e1')
def _(r):
    out = []
    for n, V in ((1, 1), (4, 8), (50, 500), (100, 1000)):
        lines = [L(n, V)] + [L(r.randint(1, 1000), r.randint(1, 1000)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa19-e2')
def _(r):
    out = []
    for n, V in ((1, 1), (3, 10), (50, 500), (100, 1000)):
        lines = [L(n, V)] + [L(r.randint(1, 1000), r.randint(1, 1000)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa19-e3')
def _(r):
    out = []
    for n, V in ((1, 1), (3, 10), (50, 500), (100, 1000)):
        lines = [L(n, V)] + [L(r.randint(1, 1000), r.randint(1, 1000), r.randint(1, 100)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa19-e4')
def _(r):
    out = []
    for n, m in ((1, 1), (3, 45), (40, 500), (100, 1000)):
        k = r.randint(1, min(100, n))
        lines = [L(m, n)]
        for _ in range(n):
            lines.append(L(r.randint(0, 20), r.randint(0, 100), r.randint(1, k)))
        out.append(F(*lines))
    return out


@reg('lqa19-e5')
def _(r):
    out = []
    for n in (1, 3, 30, 100):
        w = ra(r, n, 1, min(1000, 100000 // n))
        out.append(F(L(n), arr(w)))
    return out


@reg('lqa19-p1')
def _(r):
    out = []
    for n, m in ((1, 1), (1000, 5), (10000, 15), (29000, 24)):
        lines = [L(n, m)] + [L(r.randint(1, 10000), r.randint(1, 5)) for _ in range(m)]
        out.append(F(*lines))
    return out


@reg('lqa19-p2')
def _(r):
    out = []
    for t, m in ((1, 1), (70, 3), (5000, 100), (10 ** 6, 100)):
        lines = [L(t, m)] + [L(r.randint(1, min(10000, t)), r.randint(1, 10000)) for _ in range(m)]
        out.append(F(*lines))
    return out


@reg('lqa19-p3')
def _(r):
    out = []
    for n, W in ((1, 1), (4, 20), (50, 5000), (100, 40000)):
        lines = [L(n, W)]
        wcap = max(1, W // max(1, n // 2))  # 重量跟容量同量级，否则整题答案都是 0
        for _ in range(n):
            cnt = r.randint(1, min(100, max(1, 100000 // n)))
            lines.append(L(r.randint(1, 1000), r.randint(1, wcap), cnt))
        out.append(F(*lines))
    return out


# ================= 第 20 章 =================
@reg('lqa20-e1')
def _(r):
    return [F(rs(r, n, '0123456789')) for n in (1, 5, 2000, 50000)]


@reg('lqa20-e2')
def _(r):
    out = []
    for la, lb in ((1, 1), (5, 3), (200, 150), (1000, 900)):
        out.append(F(rs(r, la, 'abc'), rs(r, lb, 'abc')))
    return out


@reg('lqa20-e3')
def _(r):
    out = []
    for la, lb in ((1, 1), (5, 3), (200, 150), (1000, 900)):
        out.append(F(rs(r, la, 'abcd'), rs(r, lb, 'abcd')))
    return out


@reg('lqa20-e4')
def _(r):
    out = []
    for n in (1, 5, 50, 200):
        out.append(F(L(n), arr(ra(r, n, 1, 1000))))
    return out


@reg('lqa20-e5')
def _(r):
    return [F(rs(r, n, '()')) for n in (1, 4, 200, 2000)]


@reg('lqa20-p1')
def _(r):
    return [F(rs(r, n, 'ab3bdA1')) for n in (1, 5, 200, 1000)]


@reg('lqa20-p2')
def _(r):
    out = []
    # m 太小时每包都能被两个小朋友整段拿走，极差恒为 0；改成 m 接近 n、且重叠受限
    for n, m in ((1, 1), (5, 2), (5, 5), (6, 6), (7, 9), (3, 4)):
        out.append(F(L(n, m), arr(ra(r, n, 1, 100))))
    return out


@reg('lqa20-p3')
def _(r):
    out = []
    for n in (4, 6, 50, 100):
        out.append(F(L(n), arr(ra(r, n, 1, 1000))))
    return out


# ================= 第 21 章 =================
@reg('lqa21-e1')
def _(r):
    out = []
    for t in (1, 3, 100, 1000):
        lines = [str(t)]
        for _ in range(t):
            n = r.randint(1, 10 ** 6)
            m = r.randint(2, 10 ** 6)
            lines.append(L(n, m, r.randint(1, n)))
        out.append(F(*lines))
    return out


@reg('lqa21-e2')
def _(r):
    out = []
    for n in (1, 2, 1000, 20000):
        edges = rtree_edges(r, n) if n > 1 else []
        out.append(F(L(n), *[L(u, v) for u, v in edges]) if edges else F(L(n)))
    return out


@reg('lqa21-e3')
def _(r):
    out = []
    for n in (1, 4, 100, 2000):
        edges = rtree_edges(r, n) if n > 1 else []
        lines = [L(n), arr(ra(r, n, 1, 10000))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa21-e4')
def _(r):
    out = []
    for n in (1, 5, 1000, 20000):
        lines = [str(n)] + [str(r.randint(1, i - 1)) for i in range(2, n + 1)]
        out.append(F(*lines))
    return out


@reg('lqa21-e5')
def _(r):
    out = []
    for m in (1, 2, 5, 10):
        lines = [str(m)]
        for _ in range(m):
            n = r.randint(1, 30)
            k = r.randint(1, 2 ** (n - 1))
            lines.append(L(n, k))
        out.append(F(*lines))
    return out


@reg('lqa21-p1')
def _(r):
    out = []
    for n in (1, 3, 10, 26):
        letters = list('abcdefghijklmnopqrstuvwxyz')[:n]
        kids = {}
        avail = letters[1:]
        for i, ch in enumerate(letters):
            kids[ch] = []
        for ch in letters[1:]:
            p = r.choice(letters[:letters.index(ch)])
            if len(kids[p]) < 2:
                kids[p].append(ch)
            else:
                # 挂到还有空位的祖先下
                cands = [x for x in letters[:letters.index(ch)] if len(kids[x]) < 2]
                if not cands:
                    break
                kids[r.choice(cands)].append(ch)
        lines = [str(n)]
        for ch in letters:
            k = kids[ch] + ['*'] * (2 - len(kids[ch]))
            lines.append(ch + ''.join(k))
        out.append(F(*lines))
    return out


@reg('lqa21-p2')
def _(r):
    out = []
    for n in (1, 3, 6, 8):
        letters = list('ABCDEFGH')[:n]
        r.shuffle(letters)
        s = ''.join(letters)
        out.append(F(s, s[::-1] if r.random() < 0.3 else ''.join(sorted(s))))
    return out


@reg('lqa21-p3')
def _(r):
    out = []
    for n in (1, 5, 40, 100):
        kids = {i: [] for i in range(1, n + 1)}
        for i in range(2, n + 1):
            cands = [p for p in range(1, i) if len(kids[p]) < 2]
            p = r.choice(cands)
            kids[p].append(i)
        lines = [str(n)]
        for i in range(1, n + 1):
            k = kids[i] + [0, 0]
            lines.append(L(r.randint(1, 100), k[0], k[1]))
        out.append(F(*lines))
    return out


@reg('lqa21-p4')
def _(r):
    out = []

    def build_tree(n):
        parent = [0] * (n + 1)
        kids = {i: [] for i in range(1, n + 1)}
        for i in range(2, n + 1):
            p = r.randint(1, i - 1)
            parent[i] = p
            kids[p].append(i)
        w = [0] * (n + 1)
        w[1] = 7
        for u in range(1, n + 1):
            hi = max(6, len(kids[u]) + 2)
            used = set()
            for v in kids[u]:
                val = r.randint(1, hi)
                while val in used:
                    val = r.randint(1, hi)
                used.add(val)
                w[v] = val
        return parent, kids, w

    def subtree(u, kids):
        res = [u]
        for v in kids[u]:
            res += subtree(v, kids)
        return res

    for n, m, breaks in ((1, 1, 0), (3, 2, 1), (12, 12, 2), (40, 37, 5), (60, 60, 0)):
        p1, k1, w1 = build_tree(n)
        p2, k2, w2 = build_tree(m)
        w2[1] = w1[1]  # 根权值必须一致，否则答案恒为 1
        if n == m:
            # 让第二棵树与第一棵树同构，再"打断"若干条分支，公共前缀长度才会多种多样
            k2 = {u: list(v) for u, v in k1.items()}
            p2 = list(p1)
            w2 = list(w1)
            w2[1] = w1[1]
            roots = list(k1[1])
            r.shuffle(roots)
            for u in roots[:min(breaks, len(roots))]:
                for v in subtree(u, k1):
                    w2[v] = w1[v] + 100000  # 整棵子树错位，匹配在这一层断掉
        e1 = [(p1[i], i) for i in range(2, n + 1)]
        e2 = [(p2[i], i) for i in range(2, m + 1)]
        out.append(F(L(n, m), arr(w1[1:]), arr(w2[1:]),
                     *([L(u, v) for u, v in e1] + [L(u, v) for u, v in e2])))
    return out


# ================= 第 22 章 =================
@reg('lqa22-e1')
def _(r):
    out = []
    for n, m in ((1, 1), (6, 7), (500, 1000), (5000, 5000)):
        lines = [L(n, m)]
        for _ in range(m):
            lines.append(L(r.randint(1, 2), r.randint(1, n), r.randint(1, n)))
        out.append(F(*lines))
    return out


@reg('lqa22-e2')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 4), (500, 800), (5000, 5000)):
        edges = rgraph_edges(r, n, m, connected=False)
        out.append(F(L(n, len(edges)), *[L(u, v) for u, v in edges]) if edges else F(L(n, 0)))
    return out


@reg('lqa22-e3')
def _(r):
    out = []
    for N, M, Q in ((1, 1, 1), (5, 3, 3), (300, 200, 200), (3000, 2000, 2000)):
        pre = [0]
        for _ in range(N):
            pre.append(pre[-1] + r.randint(-1000, 1000))
        known = []
        for _ in range(M):
            l = r.randint(1, N); rr = r.randint(l, N)
            known.append((l, rr, pre[rr] - pre[l - 1]))
        qs = []
        for _ in range(Q):
            l = r.randint(1, N); rr = r.randint(l, N)
            qs.append((l, rr))
        lines = [L(N, M, Q)] + [L(l, rr, s) for l, rr, s in known] + [L(l, rr) for l, rr in qs]
        out.append(F(*lines))
    return out


@reg('lqa22-p1')
def _(r):
    out = []
    for N, M in ((1, 1), (4, 7), (1000, 2000), (5000, 10000)):
        lines = [L(N, M)]
        for _ in range(M):
            lines.append(L(r.randint(1, 2), r.randint(1, N), r.randint(1, N)))
        out.append(F(*lines))
    return out


@reg('lqa22-p2')
def _(r):
    out = []
    for n, m, p in ((1, 0, 1), (6, 5, 3), (500, 400, 300), (3000, 2000, 2000)):
        lines = [L(n, m, p)]
        lines += [L(r.randint(1, n), r.randint(1, n)) for _ in range(m)]
        lines += [L(r.randint(1, n), r.randint(1, n)) for _ in range(p)]
        out.append(F(*lines))
    return out


@reg('lqa22-p3')
def _(r):
    out = []
    for n, m, k in ((2, 1, 1), (8, 13, 5), (300, 400, 50), (3000, 4000, 300)):
        edges = rgraph_edges(r, n, m, one_based=False, connected=False)
        dest = r.sample(range(n), min(k, n))
        lines = [L(n, len(edges))] + [L(u, v) for u, v in edges]
        lines.append(str(len(dest)))
        lines += [str(x) for x in dest]
        out.append(F(*lines))
    return out


# ================= 第 23 章 =================
@reg('lqa23-e1')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 7), (500, 1000), (5000, 10000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-e2')
def _(r):
    out = []
    for n, m, q in ((1, 0, 1), (4, 5, 3), (100, 200, 100), (300, 500, 300)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        qs = [(r.randint(1, n), r.randint(1, n)) for _ in range(q)]
        lines = [L(n, len(edges), q)] + [L(u, v, w) for u, v, w in edges] + [L(a, b) for a, b in qs]
        out.append(F(*lines))
    return out


@reg('lqa23-e3')
def _(r):
    out = []
    for n, m in ((1, 0), (4, 5), (300, 600), (3000, 6000)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges))] + [L(u, v, r.randint(-10 ** 4, 10 ** 4)) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-e4')
def _(r):
    out = []
    for n, m in ((2, 1), (4, 4), (500, 1000), (5000, 10000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-e5')
def _(r):
    out = []
    for n, m in ((2, 1), (6, 8), (300, 600), (3000, 6000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-p1')
def _(r):
    out = []
    for n in (2, 4, 50, 200):
        lines = [str(n)]
        for i in range(1, n):
            lines.append(arr(ra(r, n - i, 1, 1000)))
        out.append(F(*lines))
    return out


@reg('lqa23-p2')
def _(r):
    out = []
    for n, m in ((1, 0), (4, 5), (500, 2000), (3000, 8000)):
        edges = rdag_edges(r, n, m)
        s = r.randint(1, n)
        lines = [L(n, len(edges), s)] + [L(u, v, r.randint(0, 10 ** 4)) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-p3')
def _(r):
    out = []
    for n, m in ((1, 0), (4, 5), (1000, 3000), (5000, 12000)):
        edges = rdag_edges(r, n, m)
        s = r.randint(1, n)
        lines = [L(n, len(edges), s)] + [L(u, v, r.randint(0, 10 ** 4)) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa23-p4')
def _(r):
    out = []
    for n, m in ((2, 1), (4, 4), (300, 600), (2000, 4000)):
        edges = rgraph_edges(r, n, m, connected=True)
        lines = [L(n, len(edges))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


# ================= 第 24 章 =================
@reg('lqa24-e1')
def _(r):
    out = []
    for n, m in ((2, 1), (5, 6), (200, 400), (2000, 4000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa24-e2')
def _(r):
    out = []
    for n, m in ((2, 1), (4, 5), (100, 300), (800, 2000)):
        edges = rgraph_edges(r, n, m, connected=True, weight=(1, 10 ** 4))
        lines = [L(n, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


@reg('lqa24-e3')
def _(r):
    out = []
    for N, M in ((1, 0), (7, 2), (200, 100), (2000, 1000)):
        edges = rgraph_edges(r, N, M, connected=False)
        lines = [L(N, len(edges))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa24-p1')
def _(r):
    out = []
    for N in (1, 4, 20, 60):
        mat = [[0] * N for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                w = r.randint(1, 1000)
                mat[i][j] = mat[j][i] = w
        lines = [str(N)] + [arr(row) for row in mat]
        out.append(F(*lines))
    return out


@reg('lqa24-p2')
def _(r):
    out = []
    for n, m, q in ((2, 1, 1), (5, 4, 3), (200, 300, 100), (1000, 1500, 500)):
        edges = rgraph_edges(r, n, m, connected=False, weight=(1, 10 ** 4))
        qs = [(r.randint(1, n), r.randint(1, n)) for _ in range(q)]
        lines = [L(n, len(edges), q)] + [L(u, v, w) for u, v, w in edges] + [L(a, b) for a, b in qs]
        out.append(F(*lines))
    return out


@reg('lqa24-p3')
def _(r):
    out = []
    for N, M in ((2, 1), (4, 5), (500, 1000), (3000, 6000)):
        edges = rgraph_edges(r, N, M, connected=True, weight=(1, 10 ** 4))
        lines = [L(N, len(edges))] + [L(u, v, w) for u, v, w in edges]
        out.append(F(*lines))
    return out


# ================= 第 25 章 =================
@reg('lqa25-e1')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 5), (300, 600), (3000, 6000)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa25-e2')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 5), (300, 600), (3000, 6000)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa25-e3')
def _(r):
    out = []
    for n, m in ((1, 0), (5, 5), (12, 30), (20, 60)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges))] + [L(u, v, r.randint(1, 10000)) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa25-p1')
def _(r):
    out = []
    for n in (3, 7, 100, 1000):
        lines = [str(n)]
        for i in range(1, n + 1):
            preds = [p for p in range(1, i) if r.random() < 0.3][:100]
            lines.append(L(i, r.randint(1, 100), *(preds + [0])))
        out.append(F(*lines))
    return out


@reg('lqa25-p2')
def _(r):
    out = []
    for n, m in ((2, 1), (5, 7), (300, 600), (2000, 4000)):
        edges = rdag_edges(r, n, m)
        lines = [L(n, len(edges))] + [L(u, v) for u, v in edges]
        out.append(F(*lines))
    return out


@reg('lqa25-p3')
def _(r):
    out = []
    for n in (2, 4, 10, 20):
        letters = [chr(ord('A') + i) for i in range(n)]
        rels = []
        for i in range(n):
            for j in range(i + 1, n):
                if r.random() < 0.5:
                    rels.append(letters[i] + '<' + letters[j])
        if not rels:
            rels.append(letters[0] + '<' + letters[1])
        r.shuffle(rels)
        rels = rels[:min(len(rels), 600)]
        out.append(F(L(n, len(rels)), *rels))
    return out
