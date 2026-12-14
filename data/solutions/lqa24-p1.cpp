// 练 24-1 最短网络 Agri-Net（洛谷 P1546，外部模板题，非蓝桥杯真题；时限 1.00 s，内存 128 MB）
// 输入 N，随后 N 行 N 个整数的邻接矩阵（按空白连续读入，换行不影响）；输出最小生成树总权。
// 下标约定：农场编号 1 到 N；邻接矩阵 w 与横切边距离 dist 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，读矩阵更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<vector<long long>> w(n + 1, vector<long long>(n + 1, 0));
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) {
            cin >> w[i][j];
        }
    }

    const long long INF = (1LL << 60);
    vector<long long> dist(n + 1, INF);
    vector<bool> used(n + 1, false);
    dist[1] = 0;
    long long total = 0;
    for (int it = 0; it < n; ++it) {
        int u = -1;
        for (int i = 1; i <= n; ++i) {
            if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;  // 取最小横切边点
        }
        used[u] = true;
        total += dist[u];
        for (int v = 1; v <= n; ++v) {
            if (!used[v] && w[u][v] < dist[v]) dist[v] = w[u][v];
        }
    }
    cout << total << "\n";
    return 0;
}
