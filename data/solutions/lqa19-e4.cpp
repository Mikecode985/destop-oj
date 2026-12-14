// 例 19-4 通天之分组背包（洛谷 P1757，外部模板题，非蓝桥杯真题；时限 1 s、内存 128 MB）
// 背包容量为 m，共有 n 件物品，第 i 件重量 a[i]、价值 b[i]、所属组号 c[i]；
// 同一组内的物品相互冲突，每组至多选择一件，求不超过容量的最大总价值。
// 分组背包三层循环：组 → 容量 → 组内物品。
// 每组先复制一份上一组的 dp 作为 ndp（本组一件都不选），组内所有转移都从旧 dp 读取，
// 因此同一组最多贡献一件；若从正在更新的 ndp 读取，就会在同一组里选多件。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int m, n;
    cin >> m >> n;

    map<int, vector<pair<int, int>>> groups;  // 组号 -> 该组的 (重量, 价值) 列表
    for (int i = 0; i < n; ++i) {
        int a, b, c;
        cin >> a >> b >> c;
        groups[c].push_back(make_pair(a, b));
    }

    vector<long long> dp(m + 1, 0);
    for (map<int, vector<pair<int, int>>>::const_iterator it = groups.begin();
         it != groups.end(); ++it) {
        const vector<pair<int, int>>& items = it->second;
        vector<long long> ndp = dp;  // 本组一件都不选时，结果与上一组相同
        for (int j = 0; j <= m; ++j) {
            for (size_t k = 0; k < items.size(); ++k) {
                int weight = items[k].first;
                int value = items[k].second;
                if (j >= weight) {
                    ndp[j] = max(ndp[j], dp[j - weight] + value);
                }
            }
        }
        dp.swap(ndp);
    }

    cout << dp[m] << "\n";
    return 0;
}
