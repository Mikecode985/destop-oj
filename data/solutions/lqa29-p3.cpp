// 练 29-3：洛谷 P1048 采药（外部洛谷模板题，非蓝桥杯真题）。
// 0-1 背包：容量 T、M 件物品，每件耗时 t_i、价值 v_i，求总耗时不超过 T 的最大价值。
// 容量倒序遍历保证每件物品至多选取一次，与附录 A.6 同一套一维转移写法。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int capacity, itemCount;
    cin >> capacity >> itemCount;
    vector<int> dp(capacity + 1, 0);

    for (int i = 0; i < itemCount; ++i) {
        int cost, value;
        cin >> cost >> value;
        for (int j = capacity; j >= cost; --j) {
            dp[j] = max(dp[j], dp[j - cost] + value);
        }
    }

    cout << dp[capacity] << "\n";
    return 0;
}
