// 例 24-2 稠密站点网：堆优化 Prim（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m，随后 m 行 u v w 表示一条双向线缆与造价；从 1 号站点向外生长，求连通全部站点的最小总造价。
// 下标约定：站点编号 1 到 n；邻接表 g、横切边距离数组 dist 一律 1 起，题面若给 0 基编号，读入后统一加 1。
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
    vector<long long> dist(n + 1, INF);  // dist[u]：u 到已加入集合的最小横切边权
    vector<bool> used(n + 1, false);
    // 小根堆：队首始终是当前横切边最小的未定顶点，元素为 (横切边权, 顶点编号)
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> pq;
    dist[1] = 0;
    pq.push({0, 1});

    long long total = 0;
    int chosen = 0;
    while (!pq.empty()) {
        long long du = pq.top().first;
        int u = pq.top().second;
        pq.pop();
        if (used[u]) continue;       // 已加入生成树的点不再处理
        if (du != dist[u]) continue;  // 堆中旧横切边元素已过期，跳过，不能重复选边
        used[u] = true;
        total += du;
        ++chosen;
        for (const auto &e : g[u]) {
            int v = e.first;
            long long w = e.second;
            if (!used[v] && w < dist[v]) {
                dist[v] = w;
                pq.push({w, v});
            }
        }
    }
    cout << total << "\n";
    return 0;
}
