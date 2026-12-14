// 练 20-3 能量项链（洛谷 P1063 [NOIP 2006 提高组]，外部模板题，非蓝桥杯真题；时限 1 s、内存 128 MB）
// N 颗珠子围成环，第 i 颗头标记为 a[i]、尾标记等于下一颗的头标记；相邻两颗聚合释放 m*r*n，
// 求最优聚合顺序下的最大总能量。环形区间 DP：把数组复制一倍，枚举长度为 N 的窗口。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> a(2 * n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        cin >> a[i];
        a[i + n] = a[i];  // 复制一倍，把环拆成线性窗口
    }

    vector<vector<long long>> f(2 * n + 2, vector<long long>(2 * n + 2, 0));
    for (int len = 2; len <= n; ++len) {
        // j+1 是窗口尾珠的下一颗头标记，要求 i+len <= 2n，保证 a[j+1] 不越界
        for (int i = 1; i + len <= 2 * n; ++i) {
            int j = i + len - 1;
            for (int k = i; k < j; ++k) {
                long long energy = f[i][k] + f[k + 1][j] + a[i] * a[k + 1] * a[j + 1];
                f[i][j] = max(f[i][j], energy);
            }
        }
    }

    long long answer = 0;
    for (int i = 1; i <= n; ++i) {
        answer = max(answer, f[i][i + n - 1]);  // 起点不同的 N 颗窗口取最大
    }
    cout << answer << "\n";
    return 0;
}
