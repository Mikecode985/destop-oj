// 练 9-3 综合应变指标（dotcpp 3361，第 17 届 A 组 G）：前缀和 + 四段绝对值 DP。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    cin >> n;
    vector<long long> pre(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long x;
        cin >> x;
        pre[i] = pre[i - 1] + x;
    }
    const long long NEG = -(1LL << 60);
    vector<long long> dp(n + 1, NEG);
    for (int i = 1; i <= n; ++i) {  // 第一段在切点 i 结束
        dp[i] = pre[i] >= 0 ? pre[i] : -pre[i];
    }
    for (int seg = 2; seg <= 4; ++seg) {
        vector<long long> nextDp(n + 1, NEG);
        long long bestMinus = NEG;  // max(dp[j] - pre[j])
        long long bestPlus = NEG;   // max(dp[j] + pre[j])
        for (int i = seg; i <= n; ++i) {
            int j = i - 1;
            if (dp[j] != NEG) {
                bestMinus = max(bestMinus, dp[j] - pre[j]);
                bestPlus = max(bestPlus, dp[j] + pre[j]);
            }
            long long p = pre[i];
            nextDp[i] = max(p + bestMinus, -p + bestPlus);  // |pre[i]-pre[j]| 展开
        }
        dp.swap(nextDp);
    }
    cout << dp[n] << "\n";
    return 0;
}
