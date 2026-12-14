// 卷二 T6（原创·仿真，模拟赋分 20 分）：0-1 背包恰好装满的方案数。
// n 件物品各有重量 w[i]，每件至多取一次，求总重量恰好等于容量 C 的选取方案数，
// 结果对 1000000007 取模。dp[c] 表示恰好装满重量 c 的方案数，dp[0]=1。
#include <bits/stdc++.h>
using namespace std;

static const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, capacity;
    cin >> n >> capacity;
    vector<int> weight(n);
    for (int i = 0; i < n; ++i) {
        cin >> weight[i];
    }
    vector<long long> dp(capacity + 1, 0);
    dp[0] = 1;
    for (int i = 0; i < n; ++i) {
        for (int c = capacity; c >= weight[i]; --c) {
            dp[c] = (dp[c] + dp[c - weight[i]]) % MOD;
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
