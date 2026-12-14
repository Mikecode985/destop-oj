// 练 19-2 疯狂的采药（洛谷 P1616，外部模板题，非蓝桥杯真题；时限 1 s、内存 128 MB）
// 总采药时间为 t，共有 m 种草药，第 i 种采摘一次耗时 a[i]、价值 b[i]，每种可无限采摘。
// 求在总时间不超过 t 时能获得的最大总价值。
// 完全背包：容量（时间）正序枚举，允许同一种草药在同一轮被反复选取。
// t 最大为 1e7，dp 用 long long 防止价值累加溢出。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int t, m;
    cin >> t >> m;

    vector<long long> dp(t + 1, 0);
    for (int i = 0; i < m; ++i) {
        int a, b;
        cin >> a >> b;
        for (int j = a; j <= t; ++j) {
            dp[j] = max(dp[j], dp[j - a] + b);
        }
    }

    cout << dp[t] << "\n";
    return 0;
}
