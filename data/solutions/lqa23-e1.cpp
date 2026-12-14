// 例 23-1 换乘最少时间：堆优化 Dijkstra（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m（站点数、双向线路数），随后 m 行 u v w 表示一条双向线路与耗时；求 1 号站到 n 号站的最少耗时。
// 下标约定：站点编号 1 到 n；距离数组 dist 与邻接表 g 一律 1 起，题面若给 0 基编号，读入后统一加 1。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，读大量边更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, long long>>> g(n + 1);  // g[u] 存 (邻居 v, 边权 w)
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});  // 无向边要加两次
        g[v].push_back({u, w});
    }

    const long long INF = (1LL << 60);
    vector<long long> dist(n + 1, INF);
    // 小根堆：队首始终是当前距离最小的未确定节点，元素为 (当前距离, 节点编号)
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> pq;
    dist[1] = 0;
    pq.push({0, 1});

    while (!pq.empty()) {
        long long du = pq.top().first;
        int u = pq.top().second;
        pq.pop();
        if (du != dist[u]) continue;  // 堆中旧距离元素已过期，跳过，不能重复松弛
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;  // 松弛：经 u 到 v 更短
                pq.push({dist[v], v});
            }
        }
    }

    cout << dist[n] << "\n";  // 章首 5 点 7 边样例输出 10
    return 0;
}
