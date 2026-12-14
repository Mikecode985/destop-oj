// 练 19-1 开心的金明（洛谷 P1060，外部模板题，非蓝桥杯真题；时限 1 s、内存 64 MB）
// 总钱数为 n，共有 m 件物品，第 j 件价格 v[j]、重要度 p[j]（1 到 5）；
// 在总价格不超过 n 的前提下，使每件物品“价格 × 重要度”的总和最大。
// 这是 0-1 背包：重量是价格 v，价值是 v*p，容量是总钱数 n，容量倒序枚举。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    vector<long long> dp(n + 1, 0);
    for (int i = 0; i < m; ++i) {
        int v, p;
        cin >> v >> p;
        long long value = 1LL * v * p;  // 价值是价格与重要度的乘积
        for (int j = n; j >= v; --j) {
            dp[j] = max(dp[j], dp[j - v] + value);
        }
    }

    cout << dp[n] << "\n";
    return 0;
}
