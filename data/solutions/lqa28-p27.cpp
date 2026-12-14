// 练 28-3 装修报价（第 16 届（2025）蓝桥杯软件赛 C/C++ 大学 B 组 试题 H，真题；
// 洛谷 P12137 / dotcpp 3324）
// 相邻数之间插入 +、-、异或，异或优先级最高、加减同级左结合，求所有运算符组合结果之和 mod 1e9+7。
// 按异或把表达式分段：非首段的符号由其左边界 + / - 决定，两种选择一一配对、贡献抵消；
// 总和只来自从第一个数开始的异或段 [1,r]。该段恰为 [1,r] 的组合数：
//   r<n 时为 2*3^(n-1-r)（段内固定异或，右边界 + / - 两种，其余位置任意）；
//   r=n 时为 1（全部异或）。段值为前缀异或 prefixXor[r]。
#include <bits/stdc++.h>
using namespace std;

static const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    vector<long long> pow3(n + 1, 1);
    for (int i = 1; i <= n; ++i) {
        pow3[i] = pow3[i - 1] * 3 % MOD;
    }

    long long prefixXor = 0;
    long long answer = 0;
    for (int r = 1; r <= n; ++r) {
        prefixXor ^= a[r - 1];
        if (r < n) {
            long long ways = 2LL * pow3[n - 1 - r] % MOD;
            answer = (answer + (prefixXor % MOD) * ways) % MOD;
        } else {
            answer = (answer + prefixXor % MOD) % MOD;
        }
    }
    cout << answer << "\n";
    return 0;
}
