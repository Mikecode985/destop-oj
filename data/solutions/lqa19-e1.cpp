// 例 19-1 行李箱（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 行李箱容量为 V，共有 n 件纪念品，第 i 件重量 w[i]、价值 v[i]，每件至多带一次。
// 求总重量不超过 V 时能带走的最大总价值。
// 0-1 背包一维滚动：dp[j] 表示容量不超过 j 时的最大价值；
// 每件物品把容量从 V 倒序枚举到 w[i]，保证转移用的是上一件物品的旧状态，同一件不会被重复选取。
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
        for (int j = V; j >= w[i]; --j) {
            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);
        }
    }

    cout << dp[V] << "\n";
    return 0;
}
