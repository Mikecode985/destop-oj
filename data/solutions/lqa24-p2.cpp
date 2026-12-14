// 练 24-2 网络稳定性（第 14 届 2023 省赛 C/C++ 大学 A 组 试题 G，洛谷 P9235；分值以当年试卷为准）
// 朴素参考解：Kruskal 降序建最大生成森林，每询问在生成树上 DFS 求路径最小边（即瓶颈边）。
// 大规模多询问可改用倍增求 LCA（见第 21 章）；Kruskal 重构树本章不展开。本解适合本章小数据验证正确性。
// 输入 n m q，随后 m 行 u v w，再 q 行 x y；x、y 不连通输出 -1。
// 下标约定：设备编号 1 到 n；边表 edges、并查集 parent、树邻接表 tree 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

struct Edge {
    int u, v;
    long long w;
};

struct Dsu {
    vector<int> parent, rankSize;
    explicit Dsu(int n) : parent(n + 1), rankSize(n + 1, 0) {
        for (int i = 0; i <= n; ++i) parent[i] = i;
    }
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (rankSize[a] < rankSize[b]) swap(a, b);
        parent[b] = a;
        if (rankSize[a] == rankSize[b]) ++rankSize[a];
        return true;
    }
};

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，读大量边更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, q;
    cin >> n >> m >> q;
    vector<Edge> edges(m);
    for (int i = 0; i < m; ++i) {
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
    }
    sort(edges.begin(), edges.end(), [](const Edge &a, const Edge &b) {
        return a.w > b.w;  // 降序：优先用稳定性高的边，得到最大生成森林
    });

    Dsu dsu(n);
    vector<vector<pair<int, long long>>> tree(n + 1);
    for (const Edge &e : edges) {
        if (dsu.unite(e.u, e.v)) {
            tree[e.u].push_back({e.v, e.w});
            tree[e.v].push_back({e.u, e.w});
        }
    }

    while (q--) {
        int x, y;
        cin >> x >> y;
        if (dsu.find(x) != dsu.find(y)) {
            cout << -1 << "\n";  // 不在同一连通块，没有任何路径
            continue;
        }
        if (x == y) {
            cout << 0 << "\n";
            continue;
        }
        vector<int> parent(n + 1, -1);
        vector<long long> parentW(n + 1, 0);
        stack<int> stk;
        stk.push(x);
        parent[x] = 0;
        while (!stk.empty()) {
            int u = stk.top();
            stk.pop();
            if (u == y) break;
            for (const auto &e : tree[u]) {
                int v = e.first;
                if (parent[v] == -1) {
                    parent[v] = u;
                    parentW[v] = e.second;
                    stk.push(v);
                }
            }
        }
        long long answer = (1LL << 60);
        for (int cur = y; cur != x; cur = parent[cur]) {
            answer = min(answer, parentW[cur]);  // 路径上的最小边权即瓶颈
        }
        cout << answer << "\n";
    }
    return 0;
}
