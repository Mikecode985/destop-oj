// 练 15-1 平方差（第 14 届 2023 省赛 C/C++ 大学 A 组 C 题，10 分，洛谷 P9231）
// 统计 [L,R] 中能写成 y^2-z^2 的整数个数。
// 结论：奇数与 4 的倍数可以，形如 4k+2 的偶数不可以。
// 前缀 F(x)=[1,x] 中奇数个数 + 4 的倍数个数，答案 F(R)-F(L-1)。
#include <bits/stdc++.h>
using namespace std;

long long prefixCount(long long x) {
    if (x <= 0) {
        return 0;
    }
    long long odd = (x + 1) / 2;  // 1..x 中奇数个数
    long long multipleOfFour = x / 4;
    return odd + multipleOfFour;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    long long L, R;
    cin >> L >> R;

    cout << prefixCount(R) - prefixCount(L - 1) << "\n";
    return 0;
}
