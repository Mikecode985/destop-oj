// 练 23-1 P1359 租用游艇：用邻接矩阵 Floyd 求有向正权图上的单源最短路径（本题三角输入，只求 1→n）。
// 输入 n；随后 n-1 行，第 i 行有 n-i 个整数，依次为从码头 i 到码头 j（j=i+1..n）的租金；
// 求从码头 1 到码头 n 的最少租金。
// 下标约定：码头编号 1 到 n；距离矩阵 d 一律 1 起，对角线 d[i][i]=0。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    const long long INF = (1LL << 60);
    vector<vector<long long>> d(n + 1, vector<long long>(n + 1, INF));
    for (int i = 1; i <= n; ++i) d[i][i] = 0;

    for (int i = 1; i <= n - 1; ++i) {
        for (int j = i + 1; j <= n; ++j) {
            cin >> d[i][j];  // 输入只给 i<j 的单向租金
        }
    }

    for (int k = 1; k <= n; ++k) {
        for (int i = 1; i <= n; ++i) {
            if (d[i][k] == INF) continue;
            for (int j = 1; j <= n; ++j) {
                if (d[k][j] == INF) continue;
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
            }
        }
    }

    cout << d[1][n] << "\n";
    return 0;
}
