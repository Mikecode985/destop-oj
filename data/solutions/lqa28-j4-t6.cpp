// 卷四 T6（原创·仿真，模拟赋分 20 分）：混合背包。n 件物品，每行 type w v cnt：
// type=1 为 0-1 背包（至多 1 件，cnt 忽略）；type=2 为完全背包（无限件，cnt 忽略）；
// type=3 为多重背包（至多 cnt 件，二进制拆分）。背包容量 C，求最大价值。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, capacity;
    cin >> n >> capacity;
    vector<long long> dp(capacity + 1, 0);
    for (int i = 0; i < n; ++i) {
        int type, w, v, cnt;
        cin >> type >> w >> v >> cnt;
        if (type == 1) {
            for (int c = capacity; c >= w; --c) {
                dp[c] = max(dp[c], dp[c - w] + v);
            }
        } else if (type == 2) {
            for (int c = w; c <= capacity; ++c) {
                dp[c] = max(dp[c], dp[c - w] + v);
            }
        } else {
            int remain = cnt;
            int k = 1;
            while (remain > 0) {
                int take = min(k, remain);
                int packedWeight = w * take;
                int packedValue = v * take;
                for (int c = capacity; c >= packedWeight; --c) {
                    dp[c] = max(dp[c], dp[c - packedWeight] + packedValue);
                }
                remain -= take;
                k <<= 1;
            }
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
