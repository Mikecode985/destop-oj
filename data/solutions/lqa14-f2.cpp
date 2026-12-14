// 结果填空 14-2（原创·仿真题，模拟赋分）
// 99999999999999999999 × 9：逐位相乘并处理进位，结果为 899999999999999999991。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    string s(20, '9');  // 20 个 9
    int carry = 0;
    for (int i = static_cast<int>(s.size()) - 1; i >= 0; --i) {
        int cur = (s[i] - '0') * 9 + carry;
        s[i] = static_cast<char>('0' + cur % 10);
        carry = cur / 10;
    }
    while (carry > 0) {
        s.insert(s.begin(), static_cast<char>('0' + carry % 10));
        carry /= 10;
    }

    cout << s << "\n";
    return 0;
}
