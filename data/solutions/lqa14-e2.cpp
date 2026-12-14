// 例 14-2 进制（第 15 届 2024 省赛 C/C++ 大学 B 组第二场 A 题，洛谷 P12121，结果填空，5 分）
// 8100178706957568 在 x∈[11,36] 进制下仅含数字（每次余数都小于 10），求 x。
// 题面给的 2588 转十六进制是 a1c，含字母 a、c，正好用来说明“余数 >=10 就是字母”。
#include <bits/stdc++.h>
using namespace std;

// 判断 value 在 base 进制下的每一位是否都是 0..9
bool allDigits(long long value, int base) {
    while (value > 0) {
        if (value % base >= 10) {
            return false;  // 余数 10..35 对应字母 a..z
        }
        value /= base;
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    const long long TARGET = 8100178706957568LL;
    for (int x = 11; x <= 36; ++x) {
        if (allDigits(TARGET, x)) {
            cout << x << "\n";  // 唯一解为 32
        }
    }
    return 0;
}
