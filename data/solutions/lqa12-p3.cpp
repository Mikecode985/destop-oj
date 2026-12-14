// 练 12-3 台阶上的最小花费（原创·仿真练习，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n 与 n 个非负整数 cost[1..n]（第 i 级台阶的花费），每次跨 1 级或 2 级，
// 从地面第 0 级（花费 0）走到第 n 级，求最小总花费。题目序号从 1 开始，数组多开一格对照。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 stdio 同步，n 最大 1e5 时读入更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> cost(n + 1, 0);  // cost[1..n] 对应题目第 1..n 级
    for (int i = 1; i <= n; ++i) cin >> cost[i];

    vector<long long> dp(n + 1, 0);  // dp[i]：走到第 i 级的最小花费
    dp[0] = 0;                       // 地面起点，花费为 0
    if (n >= 1) dp[1] = cost[1];     // 第 1 级只能从地面跨 1 级上来

    for (int i = 2; i <= n; ++i) {
        // 收尾一步跨 1 级来自 i-1、跨 2 级来自 i-2，取花费较小的一支再加本格
        dp[i] = min(dp[i - 1], dp[i - 2]) + cost[i];
    }

    cout << dp[n] << "\n";
    return 0;
}
