// 例 11-3 重新排序（第 13 届 2022 省赛 C/C++ 大学 C 组 H 题）
// 差分统计每个位置被查询覆盖的次数，再把数组值与覆盖次数分别降序配对相乘。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n、m 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n;
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    int m;
    cin >> m;
    vector<long long> diff(n + 2, 0);
    for (int q = 0; q < m; ++q) {
        int l, r;
        cin >> l >> r;  // 题面按 1 起编号，差分下标直接用 1..n
        ++diff[l];
        --diff[r + 1];
    }
    vector<long long> cnt(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        cnt[i] = cnt[i - 1] + diff[i];  // 前缀和还原每个位置的覆盖次数
    }
    long long original = 0;
    for (int i = 1; i <= n; ++i) {
        original += a[i - 1] * cnt[i];  // 原数组下所有查询结果之和
    }
    vector<long long> values = a;
    vector<long long> covers;
    for (int i = 1; i <= n; ++i) {
        covers.push_back(cnt[i]);
    }
    sort(values.begin(), values.end(), greater<long long>());
    sort(covers.begin(), covers.end(), greater<long long>());
    long long best = 0;
    for (int i = 0; i < n; ++i) {
        best += values[i] * covers[i];  // 大值配大覆盖次数，交换论证保证最优
    }
    cout << best - original << "\n";
    return 0;
}
