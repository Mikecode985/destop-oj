// 例 26-3 最强小队（第 15 届（2024）蓝桥杯软件赛 C/C++ 大学 B 组第二场 试题 G，真题）
// 选一个保持原序的子序列，首位与末位力量都严格大于队中其他成员，求最大人数。
// 对固定首尾 l、r，中间所有满足 a[i] < min(a[l], a[r]) 的元素都可入选，人数为 2 加计数。
// 骗分分层：n<=NAIVE_LIMIT 用三重循环枚举首尾并扫描中间（最贴题面的朴素暴力）；
// 更大的 n 用 O(n^2 log n) 的有序插入枚举：固定左端点 l，右端点 r 右移时把中间值
// 维护进有序 vector，用 lower_bound 统计小于阈值的中间元素个数。
#include <bits/stdc++.h>
using namespace std;

const int NAIVE_LIMIT = 100;

int solveNaive(const vector<long long>& a) {
    int n = (int)a.size();
    int best = 1;
    for (int l = 0; l < n; ++l) {
        for (int r = l + 1; r < n; ++r) {
            long long threshold = min(a[l], a[r]);
            int cnt = 2;
            for (int i = l + 1; i < r; ++i) {
                if (a[i] < threshold) {
                    ++cnt;
                }
            }
            best = max(best, cnt);
        }
    }
    return best;
}

int solveEnum(const vector<long long>& a) {
    int n = (int)a.size();
    int best = 1;
    for (int l = 0; l < n; ++l) {
        vector<long long> middle;
        for (int r = l + 1; r < n; ++r) {
            long long threshold = min(a[l], a[r]);
            int less = (int)(lower_bound(middle.begin(), middle.end(), threshold) - middle.begin());
            best = max(best, 2 + less);
            middle.insert(lower_bound(middle.begin(), middle.end(), a[r]), a[r]);
        }
    }
    return best;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    int ans = (n <= NAIVE_LIMIT) ? solveNaive(a) : solveEnum(a);
    cout << ans << "\n";
    return 0;
}
