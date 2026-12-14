// 卷二 T3（原创·仿真，模拟赋分 15 分）：多重背包。n 种物品，第 i 种重量 w[i]、
// 价值 v[i]、最多可取 cnt[i] 件，背包容量 C，求最大价值。
// 用二进制拆分把 cnt 拆成 1,2,4,...,余数 若干个“打包物品”，再做 0-1 背包。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, capacity;
    cin >> n >> capacity;
    vector<int> weight, value;
    for (int i = 0; i < n; ++i) {
        int w, v, cnt;
        cin >> w >> v >> cnt;
        int k = 1;
        while (cnt > 0) {
            int take = min(k, cnt);
            weight.push_back(w * take);
            value.push_back(v * take);
            cnt -= take;
            k <<= 1;
        }
    }
    vector<long long> dp(capacity + 1, 0);
    for (int i = 0; i < (int)weight.size(); ++i) {
        for (int c = capacity; c >= weight[i]; --c) {
            dp[c] = max(dp[c], dp[c - weight[i]] + value[i]);
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
