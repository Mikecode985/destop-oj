# -*- coding: utf-8 -*-
"""测试数据生成：公共工具。

设计：每个题目的生成器是一个函数 gen(r)，返回 2-6 条完整的 stdin 文本。
生成器只负责产"合法输入"，期望输出由参考解实跑得到（参考解已通过全库编译与样例校验）。
"""
import random
import string


def L(*xs):
    return ' '.join(str(x) for x in xs)


def F(*lines):
    """把多行拼成 stdin 文本。"""
    return '\n'.join(lines) + '\n'


def arr(xs):
    return ' '.join(str(x) for x in xs)


def ra(r, n, a, b):
    return [r.randint(a, b) for _ in range(n)]


def rs(r, n, alpha):
    return ''.join(r.choice(alpha) for _ in range(n))


def rtree_edges(r, n, one_based=True):
    """随机树：返回 n-1 条边，保证连通无环。"""
    ids = list(range(1, n + 1)) if one_based else list(range(n))
    perm = ids[:]
    r.shuffle(perm)
    edges = []
    for i in range(1, n):
        p = perm[r.randrange(0, i)]
        edges.append((p, perm[i]))
    r.shuffle(edges)
    return edges


def rgraph_edges(r, n, m, one_based=True, connected=True, weight=None, max_tries=200):
    """随机简单图（无自环、无重边）。weight=(a,b) 时带权。"""
    ids = list(range(1, n + 1)) if one_based else list(range(n))
    seen = set()
    out = []

    def add(u, v):
        k = (u, v) if u < v else (v, u)
        if u == v or k in seen:
            return False
        seen.add(k)
        out.append((u, v))
        return True

    if connected and n > 1:
        perm = ids[:]
        r.shuffle(perm)
        for i in range(1, n):
            add(perm[r.randrange(0, i)], perm[i])
    tries = 0
    while len(out) < m and tries < max_tries * max(1, m):
        tries += 1
        add(r.choice(ids), r.choice(ids))
        if len(out) >= n * (n - 1) // 2:
            break
    res = []
    for u, v in out:
        if weight:
            res.append((u, v, r.randint(weight[0], weight[1])))
        else:
            res.append((u, v))
    return res


def rdag_edges(r, n, m, one_based=True):
    """随机 DAG：只从小编号连向大编号，天然无环无重边。"""
    ids = list(range(1, n + 1)) if one_based else list(range(n))
    seen = set()
    out = []
    guard = 0
    while len(out) < m and guard < m * 50:
        guard += 1
        i = r.randrange(0, n - 1)
        j = r.randrange(i + 1, n)
        k = (ids[i], ids[j])
        if k in seen:
            continue
        seen.add(k)
        out.append(k)
    return out


def rgrid(r, n, m, chars):
    return [rs(r, m, chars) for _ in range(n)]


def one_of(r, *opts):
    return r.choice(opts)
