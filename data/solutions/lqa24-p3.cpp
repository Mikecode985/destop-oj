// 练 24-3 最小生成树模板（洛谷 P3366【模板】最小生成树，外部模板题，非蓝桥杯真题；时限 1.00 s，内存 128.00 MB）
// 输入 n m，随后 m 行 u v w 表示一条无向边与长度；图连通时输出最小生成树各边长度之和，不连通输出 orz。
// 下标约定：结点编号 1 到 n；边表 edges 与并查集 parent 一律 1 起。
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

    int n, m;
    cin >> n >> m;
    vector<Edge> edges(m);
    for (int i = 0; i < m; ++i) {
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
    }
    sort(edges.begin(), edges.end(), [](const Edge &a, const Edge &b) {
        return a.w < b.w;
    });

    Dsu dsu(n);
    long long total = 0;
    int chosen = 0;
    for (const Edge &e : edges) {
        if (dsu.unite(e.u, e.v)) {
            total += e.w;
            ++chosen;
            if (chosen == n - 1) break;
        }
    }
    if (chosen == n - 1) {
        cout << total << "\n";
    } else {
        cout << "orz\n";  // 边数不足 n-1，图不连通
    }
    return 0;
}
