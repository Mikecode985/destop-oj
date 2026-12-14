// 卷二 T2（原创·仿真，模拟赋分 10 分）：完全背包。n 种物品，每种有无限件，
// 第 i 种重量 w[i]、价值 v[i]，背包容量 C，求总重量不超过 C 时的最大价值。
// 完全背包容量维度正序遍历，使同一物品可被重复选取。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, capacity;
    cin >> n >> capacity;
    vector<int> weight(n), value(n);
    for (int i = 0; i < n; ++i) {
        cin >> weight[i] >> value[i];
    }
    vector<long long> dp(capacity + 1, 0);
    for (int i = 0; i < n; ++i) {
        for (int c = weight[i]; c <= capacity; ++c) {
            dp[c] = max(dp[c], dp[c - weight[i]] + value[i]);
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
