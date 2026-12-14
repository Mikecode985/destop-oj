// 练 14-3 双阶乘（第 12 届 2021 省赛 C/C++ 大学 A 组第二场 试题 A，B/C 组同题；
// 结果填空，5 分；时限与内存以当年试卷为准）
// 求 2021!! 的最后 5 位（对 100000 取模）。2021!! = 2021*2019*...*3*1，奇数连乘。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    const int MOD = 100000;
    long long ans = 1;
    for (int n = 2021; n > 0; n -= 2) {
        ans = ans * n % MOD;  // 每步取模，乘积始终不超过 100000*2021
    }

    cout << setw(5) << setfill('0') << ans << "\n";  // 不足 5 位时补前导零
    return 0;
}
