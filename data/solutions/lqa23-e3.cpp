// 例 23-3 负权线路与 SPFA（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m；m 行 u v w 为有向线路，w 可能为负（虚构的反向优惠设定，样例不含负权环）；
// 求 1 号站到 n 号站的最短耗时，不可达时输出 -1。
// 下标约定：站点编号 1 到 n；距离数组 dist 与邻接表 g 一律 1 起。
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
        g[u].push_back({v, w});  // 有向边只加一次
    }

    const long long INF = (1LL << 60);
    vector<long long> dist(n + 1, INF);
    vector<bool> inQueue(n + 1, false);  // 标记节点是否已在队列中，避免重复入队
    queue<int> q;
    dist[1] = 0;
    q.push(1);
    inQueue[1] = true;

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        inQueue[u] = false;
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;  // 松弛成功，v 的最短距离被更新
                if (!inQueue[v]) {      // 已在队列中就不再重复入队
                    q.push(v);
                    inQueue[v] = true;
                }
            }
        }
    }

    if (dist[n] == INF) cout << -1 << "\n";
    else cout << dist[n] << "\n";  // 负权样例输出 6
    return 0;
}
