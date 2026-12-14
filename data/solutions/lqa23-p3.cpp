// 练 23-3 P4779【模板】单源最短路径（标准版）：大规模非负权有向图上的堆优化 Dijkstra，弹出过期堆元素时跳过。
// 输入 n m s；随后 m 行 u v w 为有向非负权边（规模可达 n<=1e5、m<=2e5）；
// 输出源点 s 到每个节点的最短距离，不可达输出 2147483647。
// 下标约定：节点编号 1 到 n；dist 与邻接表 g 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，大规模读入更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, s;
    cin >> n >> m >> s;
    vector<vector<pair<int, long long>>> g(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});  // 有向边只加一次
    }

    const long long INF = (1LL << 60);
    const long long NONE = 2147483647LL;
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> pq;
    dist[s] = 0;
    pq.push({0, s});

    while (!pq.empty()) {
        long long du = pq.top().first;
        int u = pq.top().second;
        pq.pop();
        if (du != dist[u]) continue;  // 标准版同样要跳过堆中过期元素
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});
            }
        }
    }

    for (int i = 1; i <= n; ++i) {
        if (i > 1) cout << " ";
        if (dist[i] == INF) cout << NONE;
        else cout << dist[i];
    }
    cout << "\n";
    return 0;
}
