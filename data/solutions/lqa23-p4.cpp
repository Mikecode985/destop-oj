// 练 23-4 P1144 最短路计数：无权图上用 BFS 按层扩展，同步统计各点最短路径条数并对 100003 取模。
// 输入 n m；随后 m 行 u v 为无向无权边；输出从 1 号点到每个点的最短路径条数，对 100003 取模，每行一个。
// 下标约定：节点编号 1 到 n；dist、cnt 与邻接表 g 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，n、m 很大时更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);  // 无向边加两次
        g[v].push_back(u);
    }

    const int MOD = 100003;
    vector<int> dist(n + 1, -1);
    vector<int> cnt(n + 1, 0);
    queue<int> q;
    dist[1] = 0;
    cnt[1] = 1;
    q.push(1);

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : g[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;  // 首次到达：BFS 分层距离确定
                cnt[v] = cnt[u];
                q.push(v);
            } else if (dist[v] == dist[u] + 1) {
                cnt[v] = (cnt[v] + cnt[u]) % MOD;  // 同层另一条最短路径：累加取模
            }
        }
    }

    for (int i = 1; i <= n; ++i) {
        cout << cnt[i] << "\n";
    }
    return 0;
}
