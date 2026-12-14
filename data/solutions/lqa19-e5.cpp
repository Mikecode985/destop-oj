// 例 19-5 砝码称重（第 12 届 2021 蓝桥杯软件赛 C/C++ 大学 A 组 试题 F，程序设计，15 分）
// 一架天平和 N 个砝码，第 i 个砝码重量 W[i]，砝码可以放在天平两边。
// 求一共能称出多少种不同的正整数重量。
// 砝码放左边记 +W、放右边记 -W、不放记 0，所有可能的带符号和就是可称重量；
// 用偏移数组 reach[s] 记录带符号和 s 是否可达，每个砝码从旧状态扩展出 s+W 与 s-W，
// 最后统计正的可达和个数（0 不算一种重量）。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<int> w(n);
    int total = 0;
    for (int i = 0; i < n; ++i) {
        cin >> w[i];
        total += w[i];
    }

    const int offset = total;
    vector<char> reach(2 * total + 1, 0);
    reach[offset] = 1;  // 不带任何砝码时带符号和为 0

    for (int i = 0; i < n; ++i) {
        vector<char> next = reach;  // 本砝码不放，状态保持不变
        for (int s = -total; s <= total; ++s) {
            if (!reach[offset + s]) {
                continue;
            }
            if (offset + s + w[i] <= 2 * total) {
                next[offset + s + w[i]] = 1;  // 砝码放在一侧，和增加 W
            }
            if (offset + s - w[i] >= 0) {
                next[offset + s - w[i]] = 1;  // 砝码放在另一侧，和减少 W
            }
        }
        reach.swap(next);
    }

    int answer = 0;
    for (int x = 1; x <= total; ++x) {
        if (reach[offset + x]) {
            ++answer;
        }
    }
    cout << answer << "\n";
    return 0;
}
