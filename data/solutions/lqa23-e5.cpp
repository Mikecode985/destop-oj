// 例 23-5 带权最短路计数：在带权图上用堆优化 Dijkstra 同时求最短距离与路径条数，只输出距离和条数，不做路径还原。
// 输入 n m；m 行 u v w 为双向正权线路；求 1→n 的最短距离与最短路径条数（对 1000000007 取模），不还原路径。
// 与例 23-4 的分工：例 23-4 是小图计数加前驱还原，本题是规模更大的带权计数取模编程题，只输出距离与条数。
// 下标约定：站点编号 1 到 n；dist、cnt 与邻接表 g 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, long long>>> g(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }

    const long long INF = (1LL << 60);
    const long long MOD = 1000000007LL;
    vector<long long> dist(n + 1, INF);
    vector<long long> cnt(n + 1, 0);
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> pq;

    dist[1] = 0;
    cnt[1] = 1;
    pq.push({0, 1});

    while (!pq.empty()) {
        long long du = pq.top().first;
        int u = pq.top().second;
        pq.pop();
        if (du != dist[u]) continue;  // 跳过堆中过期元素
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            long long nd = dist[u] + w;
            if (nd < dist[v]) {
                dist[v] = nd;          // 更短：条数重置
                cnt[v] = cnt[u];
                pq.push({dist[v], v});
            } else if (nd == dist[v]) {
                cnt[v] = (cnt[v] + cnt[u]) % MOD;  // 相等：累加并取模
            }
        }
    }

    cout << dist[n] << "\n";
    cout << cnt[n] << "\n";
    return 0;
}
