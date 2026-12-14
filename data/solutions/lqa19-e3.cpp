// 例 19-3 限量特产（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 共有 n 种特产，第 i 种重量 w[i]、价值 v[i]、库存 m[i] 件，每种最多买 m[i] 件。
// 求总重量不超过 V 时的最大总价值。
// 多重背包二进制拆分：把数量 m 拆成 1、2、4、……、余数 个“包”，
// 每个包当作一件 0-1 物品（重量与价值都乘以包内件数），这些包的件数和能覆盖 0 到 m 的任意整数；
// 拆分后对每个包按 0-1 背包容量倒序处理。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, V;
    cin >> n >> V;

    vector<int> bundleW, bundleV;
    for (int i = 0; i < n; ++i) {
        int w, v, m;
        cin >> w >> v >> m;
        int block = 1;
        while (m > 0) {
            int take = min(block, m);  // 本包包含 take 件，最后一包取余数
            bundleW.push_back(w * take);
            bundleV.push_back(v * take);
            m -= take;
            block <<= 1;
        }
    }

    vector<long long> dp(V + 1, 0);
    for (size_t k = 0; k < bundleW.size(); ++k) {
        for (int j = V; j >= bundleW[k]; --j) {
            dp[j] = max(dp[j], dp[j - bundleW[k]] + bundleV[k]);
        }
    }

    cout << dp[V] << "\n";
    return 0;
}
