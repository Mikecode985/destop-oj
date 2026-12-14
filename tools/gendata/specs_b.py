# -*- coding: utf-8 -*-
"""第 11–17 章题目测试数据生成器。"""
import random
from common import L, F, arr, ra, rs, rtree_edges, rgraph_edges, rdag_edges, rgrid

SPECS = {}


def reg(pid):
    def deco(fn):
        SPECS[pid] = fn
        return fn
    return deco


# ================= 第 11 章 =================
@reg('lqa11-e1')
def _(r):
    return [F(L(1)), F(L(7)), F(L(10 ** 5)), F(L(10 ** 9))]


@reg('lqa11-e2')
def _(r):
    out = []
    for n, m in ((1, 1), (3, 6), (100, 1000), (2000, 5000)):
        lines = [L(n, m)] + [L(r.randint(1, 10 ** 6), r.randint(1, 10 ** 6)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa11-e3')
def _(r):
    out = []
    for n, m in ((1, 1), (5, 2), (1000, 500), (20000, 5000)):
        a = ra(r, n, 1, 10 ** 6)
        lines = [str(n), arr(a), str(m)]
        for _ in range(m):
            l = r.randint(1, n); rr = r.randint(l, n)
            lines.append(L(l, rr))
        out.append(F(*lines))
    return out


@reg('lqa11-e4')
def _(r):
    out = []
    for n, S in ((1, 1), (3, 6), (100, 1000), (2000, 10 ** 5)):
        lines = [L(n, S)] + [L(r.randint(1, 10 ** 6), r.randint(1, 10 ** 6)) for _ in range(n)]
        out.append(F(*lines))
    return out


@reg('lqa11-p1')
def _(r):
    out = []
    for n in (1, 4, 1000, 20000):
        p = r.randint(0, n); q = r.randint(0, n)
        out.append(F(L(n, p, q), arr(ra(r, n, 0, 10 ** 5))))
    return out


@reg('lqa11-p2')
def _(r):
    out = []
    for n in (1, 6, 1000, 20000):
        out.append(F(L(n), arr(ra(r, n, 1, 10 ** 18))))
    return out


@reg('lqa11-p3')
def _(r):
    out = []
    for n in (1, 3, 1000, 20000):
        out.append(F(L(n), arr(ra(r, n, 0, 10 ** 9)), arr(ra(r, n, 0, 10 ** 9)), arr(ra(r, n, 0, 10 ** 9))))
    return out


# ================= 第 12 章 =================
@reg('lqa12-e1')
def _(r):
    return [F(L(v)) for v in (1, 2, 6, 40)]


@reg('lqa12-e2')
def _(r):
    return [F(L(v)) for v in (1, 2, 6, 10 ** 5)]


@reg('lqa12-e3')
def _(r):
    return [F(L(1), L(5)),
            F(L(8), arr([3, 1, 4, 1, 5, 9, 2, 6])),
            F(L(200), arr(ra(r, 200, 1, 100))),
            F(L(1000), arr(ra(r, 1000, 1, 1000)))]


@reg('lqa12-e4')
def _(r):
    out = []
    # 障碍密度要给得克制，并且先清出一条从左上到右下的单调通路，否则答案会整片退化成 0
    for R, C, p in ((1, 1, 0.0), (3, 4, 0.2), (30, 30, 0.12), (100, 100, 0.15)):
        g = [['#' if r.random() < p else '.' for _ in range(C)] for _ in range(R)]
        i = j = 0
        g[0][0] = '.'
        while i < R - 1 or j < C - 1:
            g[i][j] = '.'
            if i == R - 1:
                j += 1
            elif j == C - 1:
                i += 1
            elif r.random() < 0.5:
                i += 1
            else:
                j += 1
        g[R - 1][C - 1] = '.'
        out.append(F(L(R, C), *[''.join(row) for row in g]))
    # 起点被挡的边界
    out.append(F(L(2, 2), '.#', '..'))
    return out


@reg('lqa12-e5')
def _(r):
    out = []
    for R, C in ((1, 1), (3, 3), (30, 40), (100, 100)):
        lines = [L(R, C)] + [arr(ra(r, C, 0, 10000)) for _ in range(R)]
        out.append(F(*lines))
    return out


@reg('lqa12-p1')
def _(r):
    return [F(L(v)) for v in (1, 2, 5, 40)]


@reg('lqa12-p2')
def _(r):
    return [F(L(1), L(5)),
            F(L(8), arr([3, 1, 4, 1, 5, 9, 2, 6])),
            F(L(2000), arr(ra(r, 2000, 1, 10 ** 9))),
            F(L(20000), arr(ra(r, 20000, 1, 10 ** 9)))]


@reg('lqa12-p3')
def _(r):
    out = []
    for n in (1, 4, 1000, 20000):
        out.append(F(L(n), arr(ra(r, n, 0, 10 ** 9))))
    return out


# ================= 第 13 章 =================
@reg('lqa13-e1')
def _(r):
    out = []
    for n in (1, 4, 1000, 20000):
        out.append(F(L(n), arr(ra(r, n, -10 ** 6, 10 ** 6))))
    return out


@reg('lqa13-e2')
def _(r):
    out = []
    for n in (2, 10, 5000, 50000):
        k = r.randint(2, n)
        s = rs(r, n, 'ab')
        c1 = r.choice('ab'); c2 = r.choice('ab')
        out.append(F(L(k), s + ' ' + c1 + ' ' + c2))
    return out


@reg('lqa13-e3')
def _(r):
    out = []
    for n in (1, 3, 100, 1000):
        out.append(F(L(n), arr(ra(r, n, 0, 10 ** 9))))
    return out


@reg('lqa13-e4')
def _(r):
    out = []
    # cnt>0 时把 t 真的插进 s 里若干次，否则随机串几乎不可能包含 t，答案会恒定 0
    for ls, lt, cnt in ((1, 1, 1), (5, 3, 1), (500, 100, 3), (5000, 1000, 2)):
        s = rs(r, ls, 'ab')
        t = rs(r, lt, 'ab')
        if cnt:
            s = list(s)
            for _ in range(cnt):
                p = r.randrange(max(1, len(s) - lt + 1))
                s[p:p + lt] = list(t)
            s = ''.join(s)
        out.append(F(s, t))
    return out


@reg('lqa13-e5')
def _(r):
    return [F(rs(r, n, 'abcd')) for n in (1, 4, 2000, 50000)]


@reg('lqa13-p1')
def _(r):
    return [F(rs(r, n, 'abcde')) for n in (1, 7, 200, 1000)]


@reg('lqa13-p2')
def _(r):
    out = []
    for t, ln in ((1, 1), (3, 6), (8, 50), (10, 200)):
        out.append(F(str(t), *[rs(r, ln, 'ab') for _ in range(t)]))
    return out


@reg('lqa13-p3')
def _(r):
    out = []
    for n in (1, 3, 50, 200):
        out.append(F(str(n), *[rs(r, r.randint(1, 20), 'abc') for _ in range(n)]))
    return out


# ================= 第 14 章 =================
@reg('lqa14-e1')
def _(r):
    out = []
    for n, d in ((1, '1.5'), (2, '3.14'), (50, '0.1'), (200, '2.718281828')):
        out.append(F('%d %s' % (n, d)))
    return out


def _bigint(r, digits):
    s = str(r.randint(1, 9)) + ''.join(str(r.randint(0, 9)) for _ in range(digits - 1))
    return s


@reg('lqa14-e3')
def _(r):
    out = []
    for d1, d2 in ((1, 1), (3, 5), (200, 300), (1000, 800)):
        out.append(F(_bigint(r, d1), _bigint(r, d2)))
    return out


@reg('lqa14-p1')
def _(r):
    out = []
    for N, la, lb in ((2, 1, 1), (11, 3, 3), (1000, 50, 40), (1000, 2000, 1500)):
        la = max(1, min(la, 10 ** 5)); lb = max(1, min(lb, la if True else 10 ** 5))
        a = [r.randint(1, N - 1)] + [r.randint(0, N - 1) for _ in range(la - 1)]
        if lb == la:
            b = [min(a[0], r.randint(1, N - 1))] + [r.randint(0, N - 1) for _ in range(lb - 1)]
            if b[0] == a[0] and b[1:] > a[1:]:
                b[1:] = a[1:]
        else:
            b = [r.randint(1, N - 1)] + [r.randint(0, N - 1) for _ in range(lb - 1)]
        out.append(F(L(N), L(la), arr(a), L(lb), arr(b)))
    return out


@reg('lqa14-p2')
def _(r):
    out = []
    for d1, d2 in ((1, 1), (5, 7), (150, 200), (500, 400)):
        out.append(F(_bigint(r, d1), _bigint(r, d2)))
    return out


# ================= 第 15 章 =================
@reg('lqa15-e2')
def _(r):
    return [F(L(1, 1, 2)),
            F(L(2, 10, 9)),
            F(L(r.randint(0, 10 ** 9), r.randint(0, 10 ** 9), r.randint(2, 2 ** 31 - 1))),
            F(L(10 ** 9, 10 ** 9, 2 ** 31 - 1))]


@reg('lqa15-e3')
def _(r):
    return [F(L(1)), F(L(12)), F(L(10 ** 6)), F(L(10 ** 12))]


@reg('lqa15-e4')
def _(r):
    return [F(L(1)), F(L(5)), F(L(1000)), F(L(10000))]


@reg('lqa15-p1')
def _(r):
    return [F(L(1, 1)), F(L(1, 5)), F(L(1000, 5000)), F(L(1, 10 ** 9))]


@reg('lqa15-p2')
def _(r):
    out = []
    for t, hi in ((1, 10), (8, 100), (200, 10 ** 6), (1000, 10 ** 12)):
        out.append(F(str(t), *[str(r.randint(1, hi)) for _ in range(t)]))
    return out


@reg('lqa15-p3')
def _(r):
    out = []
    # 不能把这对公因数固定放在 1、2 号位，否则答案永远是 "1 2"；改成随机值域 + 一处埋雷
    for n in (2, 5, 200, 3000):
        a = ra(r, n, 2, 10 ** 6)
        out.append(F(L(n), arr(a)))
    n = 300
    a = ra(r, n, 2, 10 ** 6)
    i = r.randrange(n - 1)
    p = r.choice([2, 3, 5, 7, 11, 13])
    a[i] = p * r.randint(1, 100)
    a[i + 1] = p * r.randint(1, 100)
    out.append(F(L(n), arr(a)))
    return out


# ================= 第 16 章 =================
@reg('lqa16-e2')
def _(r):
    return [F(L(0, 0)),
            F(L(5, 2)),
            F(L(200, 100)),
            F(L(1000, 500))]


@reg('lqa16-e5')
def _(r):
    return [F(L(0, 0)),
            F(L(10, 3)),
            F(L(1000, 500)),
            F(L(200000, 100000))]


@reg('lqa16-p1')
def _(r):
    return [F(L(1, 1, 1, 1)),
            F(L(20, 3, 5, 7)),
            F(L(10 ** 6, 4, 6, 9)),
            F(L(10 ** 9, 997, 991, 983))]


@reg('lqa16-p2')
def _(r):
    """黑客：T = n*m+2，T 个数 = 打乱的 n、m 与 n*m 个矩阵元素。"""
    out = []
    for n, m in ((1, 1), (2, 3), (5, 6), (60, 40)):
        elems = [n, m] + [r.randint(1, 9) for _ in range(n * m)]  # 小值域才有重复、排列数才有变化
        r.shuffle(elems)
        out.append(F(str(n * m + 2), arr(elems)))
    return out


# ================= 第 17 章 =================
@reg('lqa17-e1')
def _(r):
    out = []
    for t, n in ((1, 1), (2, 3), (5, 8), (10, 10)):
        lines = [str(t)]
        for _ in range(t):
            lines.append(str(n))
            for _ in range(n):
                lines.append(L(r.randint(0, 10 ** 5), r.randint(0, 10 ** 5), r.randint(0, 100)))
        out.append(F(*lines))
    return out


@reg('lqa17-e2')
def _(r):
    out = []
    for n in (1, 5, 10, 12):
        k = r.randint(1, n)
        budget = r.randint(1, 200)
        out.append(F(L(n, k, budget), arr(ra(r, n, 1, 20))))
    return out


@reg('lqa17-e3')
def _(r):
    out = []
    for t, m, n in ((1, 1, 1), (2, 5, 5), (5, 20, 20), (10, 50, 50)):
        lines = [str(t)]
        for _ in range(t):
            lines.append(L(m, n))
            lines += rgrid(r, m, n, '01')
        out.append(F(*lines))
    return out


@reg('lqa17-e4')
def _(r):
    out = []
    for m, d in ((1, 1), (3, 3), (6, 4), (8, 6)):
        limit = r.randint(1, 2 * d)
        out.append(F(L(m, d, limit)))
    return out


@reg('lqa17-p1')
def _(r):
    out = []
    for n in (1, 3, 6, 8):
        pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
        m = r.randint(0, len(pairs))
        chosen = r.sample(pairs, m) if m else []
        out.append(F(L(n, m), *[L(u, v) for u, v in chosen]) if chosen else F(L(n, m)))
    return out


def _dragon_snake(n, k):
    """奇数 n：纯上下左右蛇形，必从 (0,0) 走到 (n-1,n-1)，且无对角交叉。"""
    g = [[0] * n for _ in range(n)]
    step = 0
    for i in range(n):
        cols = range(n) if i % 2 == 0 else range(n - 1, -1, -1)
        for j in cols:
            g[i][j] = step % k
            step += 1
    return g


def _dragon_dfs(n, k, rnd, budget=300000):
    """偶数 n：蛇形到不了右下角，用 8 方向随机 DFS 造一条合法哈密顿路径。"""
    vis = [[False] * n for _ in range(n)]
    vis[0][0] = True
    used = set()
    path = [(0, 0)]
    nodes = [0]

    def free_cnt(x, y):
        c = 0
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n and not vis[nx][ny]:
                    c += 1
        return c

    def dfs(x, y):
        nodes[0] += 1
        if nodes[0] > budget:
            raise TimeoutError
        if len(path) == n * n:
            return x == n - 1 and y == n - 1
        cand = []
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if not (0 <= nx < n and 0 <= ny < n) or vis[nx][ny]:
                    continue
                if dx and dy and frozenset(((x, ny), (nx, y))) in used:
                    continue  # 2×2 方格的两条对角线不能同时使用
                cand.append((free_cnt(nx, ny), rnd.random(), dx, dy, nx, ny))
        cand.sort()
        for _, _, dx, dy, nx, ny in cand:
            dg = bool(dx and dy)
            if dg:
                used.add(frozenset(((x, y), (nx, ny))))
            vis[nx][ny] = True
            path.append((nx, ny))
            try:
                if dfs(nx, ny):
                    return True
            except TimeoutError:
                pass
            path.pop()
            vis[nx][ny] = False
            if dg:
                used.discard(frozenset(((x, y), (nx, ny))))
        return False

    try:
        ok = dfs(0, 0)
    except TimeoutError:
        ok = False
    if not ok:
        return None
    g = [[0] * n for _ in range(n)]
    for s, (i, j) in enumerate(path):
        g[i][j] = s % k
    return g


@reg('lqa17-p2')
def _(r):
    out = []
    for n, k in ((3, 3), (5, 2), (7, 4), (9, 6)):
        out.append(F(L(n, k), *[arr(row) for row in _dragon_snake(n, k)]))
    for n, k in ((4, 3), (6, 5)):
        g = _dragon_dfs(n, k, r)
        if g:
            out.append(F(L(n, k), *[arr(row) for row in g]))
    return out


@reg('lqa17-p3')
def _(r):
    out = []
    for n, m in ((2, 2), (3, 4), (5, 5), (5, 4)):
        g = rgrid(r, n, m, '001')  # 多给 0，保证多数格可走
        g = [row.replace('1', '0') if r.random() < 0.5 else row for row in g]
        sx = r.randint(1, n); sy = r.randint(1, m)
        tx = r.randint(1, n); ty = r.randint(1, m)
        out.append(F(L(n, m), *g, L(sx, sy, tx, ty)))
    return out
