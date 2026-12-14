// 卷二填空 28-2-1（原创·仿真，5 分）：0-1 背包小数据手算。容量 8，物品 (重量,价值)
// 依次为 (2,3)(3,4)(4,5)(5,6)，每件至多取一次，求总重量不超过 8 时的最大价值。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int capacity = 8;
    vector<int> weight = {2, 3, 4, 5};
    vector<int> value = {3, 4, 5, 6};
    vector<int> dp(capacity + 1, 0);
    for (int i = 0; i < (int)weight.size(); ++i) {
        for (int c = capacity; c >= weight[i]; --c) {
            dp[c] = max(dp[c], dp[c - weight[i]] + value[i]);
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
