// 卷三填空 28-3-2（原创·仿真，5 分）：5 个顶点的无向带权图，用 Prim 求最小生成树权值。
// 从顶点 1 出发，每次选未加入集合中距离最近的顶点，累加其边权并松弛邻边。
#include <bits/stdc++.h>
using namespace std;

struct Edge {
    int u, v, w;
};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int n = 5;
    vector<vector<pair<int, int>>> graph(n + 1);
    vector<Edge> edges = {
        {1, 2, 1}, {1, 3, 4}, {2, 3, 2},
        {2, 4, 5}, {3, 4, 3}, {3, 5, 6}, {4, 5, 2}
    };
    for (const Edge &e : edges) {
        graph[e.u].push_back({e.v, e.w});
        graph[e.v].push_back({e.u, e.w});
    }
    const long long INF = LLONG_MAX / 4;
    vector<long long> dist(n + 1, INF);
    vector<char> used(n + 1, false);
    dist[1] = 0;
    long long total = 0;
    for (int it = 0; it < n; ++it) {
        int u = -1;
        for (int i = 1; i <= n; ++i) {
            if (!used[i] && (u == -1 || dist[i] < dist[u])) {
                u = i;
            }
        }
        used[u] = true;
        total += dist[u];
        for (const auto &pr : graph[u]) {
            int v = pr.first;
            int w = pr.second;
            if (!used[v] && w < dist[v]) {
                dist[v] = w;
            }
        }
    }
    cout << total << "\n";
    return 0;
}
