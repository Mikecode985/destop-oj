// 例 23-2 任意两站租金：Floyd 全源最短路（原创·仿真例题，模拟赋分 5 分，时限 1 s，内存 256 MB）
// 输入 n m q；m 行 u v w 为双向线路；随后 q 行 a b 为询问，输出 a 到 b 的最少耗时。
// 下标约定：站点编号 1 到 n；距离矩阵 dist[i][j] 一律 1 起，对角线 dist[i][i]=0。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, q;
    cin >> n >> m >> q;
    const long long INF = (1LL << 60);
    vector<vector<long long>> dist(n + 1, vector<long long>(n + 1, INF));
    for (int i = 1; i <= n; ++i) dist[i][i] = 0;  // 自己到自己为 0

    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        if (w < dist[u][v]) {  // 平行边只保留最小权
            dist[u][v] = w;
            dist[v][u] = w;
        }
    }

    // k 是中转点，必须放在最外层：逐层把 k 加入“可用中转集合”
    for (int k = 1; k <= n; ++k) {
        for (int i = 1; i <= n; ++i) {
            if (dist[i][k] == INF) continue;  // 相加前判 INF，避免溢出
            for (int j = 1; j <= n; ++j) {
                if (dist[k][j] == INF) continue;
                if (dist[i][k] + dist[k][j] < dist[i][j]) {
                    dist[i][j] = dist[i][k] + dist[k][j];
                }
            }
        }
    }

    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << dist[a][b] << "\n";
    }
    return 0;
}
