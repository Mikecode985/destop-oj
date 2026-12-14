// 卷四 T5（原创·仿真，模拟赋分 20 分）：无向正权图上从 s 到 t 的最短路径条数，结果对
// 1000000007 取模。Dijkstra 松弛时：更短距离重置条数，相等距离累加条数。
#include <bits/stdc++.h>
using namespace std;

static const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<vector<pair<int, long long>>> graph(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        graph[u].push_back({v, w});
        graph[v].push_back({u, w});
    }
    const long long INF = LLONG_MAX / 4;
    vector<long long> dist(n + 1, INF);
    vector<long long> ways(n + 1, 0);
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> pq;
    dist[s] = 0;
    ways[s] = 1;
    pq.push({0, s});
    while (!pq.empty()) {
        pair<long long, int> cur = pq.top();
        pq.pop();
        long long d = cur.first;
        int u = cur.second;
        if (d != dist[u]) {
            continue;
        }
        for (const auto &edge : graph[u]) {
            int v = edge.first;
            long long w = edge.second;
            long long nd = d + w;
            if (nd < dist[v]) {
                dist[v] = nd;
                ways[v] = ways[u];
                pq.push({nd, v});
            } else if (nd == dist[v]) {
                ways[v] = (ways[v] + ways[u]) % MOD;
            }
        }
    }
    cout << ways[t] << "\n";
    return 0;
}
