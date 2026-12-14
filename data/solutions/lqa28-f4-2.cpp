// 卷四填空 28-4-2（原创·仿真，5 分）：二维费用背包小数据手算。背包重量上限 6、体积上限 5，
// 3 件物品的（重量,体积,价值）依次为 (2,2,3)、(3,1,4)、(1,4,5)，每件至多取一次。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int maxWeight = 6;
    const int maxVolume = 5;
    vector<int> weight = {2, 3, 1};
    vector<int> volume = {2, 1, 4};
    vector<int> value = {3, 4, 5};
    vector<vector<int>> dp(maxWeight + 1, vector<int>(maxVolume + 1, 0));
    for (int i = 0; i < (int)weight.size(); ++i) {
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
