// 卷二 T4（原创·仿真，模拟赋分 15 分）：编辑距离。把字符串 a 变成 b，
// 每次可插入、删除或替换一个字符，求最少操作次数。
// dp[i][j] 表示 a 前 i 个字符变成 b 前 j 个字符的最少次数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string a, b;
    cin >> a >> b;
    int n = (int)a.size();
    int m = (int)b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
    for (int i = 0; i <= n; ++i) {
        dp[i][0] = i;
    }
    for (int j = 0; j <= m; ++j) {
        dp[0][j] = j;
    }
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            if (a[i - 1] == b[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else {
                dp[i][j] = min(dp[i - 1][j] + 1,
                               min(dp[i][j - 1] + 1, dp[i - 1][j - 1] + 1));
            }
        }
    }
    cout << dp[n][m] << "\n";
    return 0;
}
