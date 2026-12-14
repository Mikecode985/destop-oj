// 结果填空 14-1（原创·仿真题，模拟赋分）
// 99999999999999999999 + 1：末位连续进位，结果为 100000000000000000000。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲

    string s(20, '9');  // 20 个 9
    int carry = 1;      // 加上的 1 先放在最低位
    for (int i = static_cast<int>(s.size()) - 1; i >= 0 && carry; --i) {
        int cur = (s[i] - '0') + carry;
        s[i] = static_cast<char>('0' + cur % 10);
        carry = cur / 10;
    }
    if (carry > 0) {
        s.insert(s.begin(), '1');  // 最高位也进位，前面补 1
    }

    cout << s << "\n";
    return 0;
}
