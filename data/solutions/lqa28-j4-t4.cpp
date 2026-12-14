// 卷四 T4（原创·仿真，模拟赋分 15 分）：二维费用背包。每件物品同时占用重量 w 与体积 v，
// 背包重量上限 W、体积上限 V，每件至多取一次，求最大价值。两个容量维度都倒序遍历。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, maxWeight, maxVolume;
    cin >> n >> maxWeight >> maxVolume;
    vector<int> weight(n), volume(n), value(n);
    for (int i = 0; i < n; ++i) {
        cin >> weight[i] >> volume[i] >> value[i];
    }
    vector<vector<long long>> dp(maxWeight + 1,
                                 vector<long long>(maxVolume + 1, 0));
    for (int i = 0; i < n; ++i) {
        for (int cw = maxWeight; cw >= weight[i]; --cw) {
            for (int cv = maxVolume; cv >= volume[i]; --cv) {
                dp[cw][cv] = max(dp[cw][cv],
                                 dp[cw - weight[i]][cv - volume[i]] + value[i]);
            }
        }
    }
    cout << dp[maxWeight][maxVolume] << "\n";
    return 0;
}
