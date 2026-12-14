// lqexam3-19 带障碍网格的最小路径和
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    const long long INF = LLONG_MAX / 4;
    vector<vector<long long>> dp(n, vector<long long>(m, INF));
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            long long x;
            cin >> x;
            if (x == -1) continue;  // 障碍格子不可达
            if (i == 0 && j == 0) { dp[i][j] = x; continue; }
            long long best = INF;
            if (i > 0) best = min(best, dp[i - 1][j]);
            if (j > 0) best = min(best, dp[i][j - 1]);
            if (best < INF) dp[i][j] = best + x;
        }
    }
    cout << (dp[n - 1][m - 1] >= INF ? -1 : dp[n - 1][m - 1]) << "\n";
    return 0;
}
