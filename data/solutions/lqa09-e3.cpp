// 例 9-3 商品库存管理（P10903，第 15 届 C 组）：差分求总覆盖，前缀统计覆盖 1 次的位置。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n、m 可达 3e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    cin >> n >> m;
    vector<int> diff(n + 2, 0);  // 多开一格容纳 r+1=n+1
    vector<pair<int, int>> ops(m + 1);
    for (int i = 1; i <= m; ++i) {
        int l, r;
        cin >> l >> r;
        ops[i] = {l, r};
        diff[l] += 1;
        diff[r + 1] -= 1;
    }
    vector<int> cover(n + 1, 0);
    vector<int> prefixOne(n + 1, 0);  // prefixOne[i]：1..i 中总覆盖次数恰为 1 的商品数
    int zeroCount = 0;
    int current = 0;
    for (int i = 1; i <= n; ++i) {
        current += diff[i];
        cover[i] = current;
        prefixOne[i] = prefixOne[i - 1] + (current == 1 ? 1 : 0);
        if (current == 0) ++zeroCount;
    }
    for (int i = 1; i <= m; ++i) {
        int l = ops[i].first;
        int r = ops[i].second;
        // 不执行第 i 个操作后为 0：原本覆盖 0 次的，加上区间内只被这一个操作覆盖的
        int answer = zeroCount + (prefixOne[r] - prefixOne[l - 1]);
        cout << answer << "\n";
    }
    return 0;
}
