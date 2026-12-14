// 例 24-1 最少线缆连通站点：Kruskal（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m（站点数、可选线缆数），随后 m 行 u v w 表示一条可选线缆与造价；求连通全部站点的最小总造价。
// 下标约定：站点编号 1 到 n；边表 edges 与并查集 parent 一律 1 起，题面若给 0 基编号，读入后按题面口径处理。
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
            parent[x] = parent[parent[x]];  // 路径压缩：直接指向祖父
            x = parent[x];
        }
        return x;
    }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;           // 已在同一集合，加入会成环，跳过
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
            if (chosen == n - 1) break;  // 选满 n-1 条边即得到最小生成树
        }
    }
    cout << total << "\n";
    return 0;
}
