// 例 19-2 纪念品无限采购（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 摊位上有 n 种纪念品，第 i 种重量 w[i]、价值 v[i]，每种都可以无限次采购。
// 求总重量不超过 V 时能获得的最大总价值。
// 完全背包：与 0-1 背包只有枚举方向不同，容量从 w[i] 正序枚举到 V，
// 这样 dp[j-w[i]] 可能已经包含当前物品，同一格可被当前物品反复更新，从而允许无限选取。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, V;
    cin >> n >> V;
    vector<int> w(n), v(n);
    for (int i = 0; i < n; ++i) {
        cin >> w[i] >> v[i];
    }

    vector<long long> dp(V + 1, 0);
    for (int i = 0; i < n; ++i) {
        for (int j = w[i]; j <= V; ++j) {
            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);
        }
    }

    cout << dp[V] << "\n";
    return 0;
}
