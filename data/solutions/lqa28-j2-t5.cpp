// 卷二 T5（原创·仿真，模拟赋分 20 分）：矩阵链乘法。n 个矩阵依次相乘，
// 第 i 个矩阵维度为 p[i-1] × p[i]，不同加括号方式的标量乘法次数不同，求最小值。
// 区间 DP：dp[i][j] 为第 i 到第 j 个矩阵相乘的最小代价，枚举最后一次分割点 k。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> p(n + 1);
    for (int i = 0; i <= n; ++i) {
        cin >> p[i];
    }
    vector<vector<long long>> dp(n + 1, vector<long long>(n + 1, 0));
    for (int len = 2; len <= n; ++len) {
        for (int i = 1; i + len - 1 <= n; ++i) {
            int j = i + len - 1;
            dp[i][j] = LLONG_MAX;
            for (int k = i; k < j; ++k) {
                long long cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j];
                dp[i][j] = min(dp[i][j], cost);
            }
        }
    }
    cout << dp[1][n] << "\n";
    return 0;
}
