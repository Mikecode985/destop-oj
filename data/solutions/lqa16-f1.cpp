// 填 16-1（原创结果填空，仿真）：8 个相同的球放入 3 个不同的盒子，
// 每个盒子至少 1 个，求方案数。
// 插板法：8 个球之间有 7 个空隙，选 2 个空隙各放一块板，分成 3 份，
// 方案数为 C(7,2) = 21。
#include <bits/stdc++.h>
using namespace std;

long long combination(int n, int k) {
    if (k < 0 || k > n) {
        return 0;
    }
    k = min(k, n - k);
    long long result = 1;
    for (int i = 1; i <= k; ++i) {
        result = result * (n - k + i) / i;  // 逐步约分，避免提前溢出
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cout << combination(7, 2) << "\n";  // 21
    return 0;
}
