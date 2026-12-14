// 练 19-3 宝物筛选（洛谷 P1776，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// 采集车最大载重为 W，共有 n 种宝物，第 i 种价值 v[i]、重量 w[i]、数量 m[i] 件。
// 求载重不超过 W 时能获得的最大价值。
// 多重背包：把每种宝物的数量 m 二进制拆成 1、2、4、……、余数个包，
// 每个包按 0-1 背包倒序处理，拆分包的件数和可覆盖 0 到 m 的任意件数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, W;
    cin >> n >> W;

    vector<int> bundleW, bundleV;
    for (int i = 0; i < n; ++i) {
        int v, w, m;
        cin >> v >> w >> m;
        int block = 1;
        while (m > 0) {
            int take = min(block, m);
            bundleW.push_back(w * take);
            bundleV.push_back(v * take);
            m -= take;
            block <<= 1;
        }
    }

    vector<long long> dp(W + 1, 0);
    for (size_t k = 0; k < bundleW.size(); ++k) {
        for (int j = W; j >= bundleW[k]; --j) {
            dp[j] = max(dp[j], dp[j - bundleW[k]] + bundleV[k]);
        }
    }

    cout << dp[W] << "\n";
    return 0;
}
