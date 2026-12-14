// 例 15-3 完全平方数（第 12 届 2021 省赛 C/C++ 大学 A 组 G 题，20 分，洛谷 P8754）
// 给定正整数 n，求最小正整数 x，使 n*x 是完全平方数。
// 质因数分解后，指数为奇数的质因子各补一个，乘积即最小 x。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    long long n;
    cin >> n;

    long long x = 1;
    for (long long p = 2; p * p <= n; ++p) {
        if (n % p == 0) {
            int exponent = 0;
            while (n % p == 0) {
                n /= p;
                ++exponent;
            }
            if (exponent % 2 == 1) {
                x *= p;  // 奇指数质因子补一个，使该指数变为偶数
            }
        }
    }
    if (n > 1) {
        x *= n;  // 循环结束后剩余的 n 是指数为 1 的大质因子
    }

    cout << x << "\n";
    return 0;
}
