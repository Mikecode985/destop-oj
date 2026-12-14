// 填 16-2（原创结果填空，仿真）：均匀骰子一直掷到第一次出现 6 点，
// 求期望投掷次数。
// 设期望为 E，第一次掷出 6 的概率为 1/6，掷出非 6（概率 5/6）后状态重置，
// 于是 E = 1 + (5/6)E，解得 E = 6。几何分布的期望为 1/p。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    // 几何分布期望 E = 1/p = 1/(1/6) = 6；结果填空直接用整数，避免浮点倒数与截断。
    long long answer = 6;
    cout << answer << "\n";  // 6
    return 0;
}
