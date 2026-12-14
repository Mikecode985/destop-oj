// 练 26-4 蓝桥竞技（第 17 届（2026）蓝桥杯软件赛 C/C++ 大学 B 组 试题 D，真题）
// T 组数据，每组 N 种位置、第 i 种有 A_i 名选手；每队 5 人且来自 5 种不同位置，
// 要求所有选手恰好分完。充要条件：总人数是 5 的倍数，且最大单种人数不超过总人数除以 5。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        long long sum = 0;
        long long maxCount = 0;
        for (int i = 0; i < n; ++i) {
            long long x;
            cin >> x;
            sum += x;
            maxCount = max(maxCount, x);
        }
        if (sum % 5 != 0 || maxCount > sum / 5) {
            cout << "F\n";
        } else {
            cout << "T\n";
        }
    }
    return 0;
}
