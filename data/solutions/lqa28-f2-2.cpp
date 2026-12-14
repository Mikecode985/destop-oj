// 卷二填空 28-2-2（原创·仿真，5 分）：完全背包小数据手算。容量 6，两种物品
// (重量,价值) 分别为 (2,3) 与 (3,4)，每种物品可取任意件，求不超过容量时的最大价值。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int capacity = 6;
    vector<int> weight = {2, 3};
    vector<int> value = {3, 4};
    vector<int> dp(capacity + 1, 0);
    for (int i = 0; i < (int)weight.size(); ++i) {
        for (int c = weight[i]; c <= capacity; ++c) {
            dp[c] = max(dp[c], dp[c - weight[i]] + value[i]);
        }
    }
    cout << dp[capacity] << "\n";
    return 0;
}
