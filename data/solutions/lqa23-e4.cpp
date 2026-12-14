// 例 23-4 最短路径条数与还原（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m；m 行 u v w 为双向正权线路；求 1→n 的最短距离、最短路径条数（对 1e9+7 取模）与一条最短路径。
// 输出三行：最短距离；最短路径条数；一条最短路径的节点序列（空格隔开）。
// 下标约定：站点编号 1 到 n；dist、cnt、pre 与邻接表 g 一律 1 起。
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
    vector<long long> cnt(n + 1, 0);  // cnt[v]：1 到 v 的最短路径条数
    vector<int> pre(n + 1, 0);         // pre[v]：一条最短路径上 v 的前驱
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
        if (du != dist[u]) continue;
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            long long nd = dist[u] + w;
            if (nd < dist[v]) {
                dist[v] = nd;          // 更短：旧条数作废，重置为 cnt[u]
                cnt[v] = cnt[u];
                pre[v] = u;
                pq.push({dist[v], v});
            } else if (nd == dist[v]) {
                cnt[v] = (cnt[v] + cnt[u]) % MOD;  // 同样最短：累加新路径
            }
        }
    }

    vector<int> path;
    int x = n;
    while (x != 0) {           // 从终点沿前驱反向回溯
        path.push_back(x);
        if (x == 1) break;
        x = pre[x];
    }
    reverse(path.begin(), path.end());  // 反转为从起点到终点的顺序

    cout << dist[n] << "\n";
    cout << cnt[n] << "\n";
    for (int i = 0; i < (int)path.size(); ++i) {
        if (i) cout << " ";
        cout << path[i];
    }
    cout << "\n";
    return 0;
}
