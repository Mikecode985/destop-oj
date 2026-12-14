// 练 14-2 高精度加法（洛谷 P1601，外部模板题，非蓝桥真题）
// 两个非负整数（每个不超过 10^500）相加，字符串竖式，从低位逐位进位。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    string a, b;
    cin >> a >> b;

    reverse(a.begin(), a.end());  // 下标 0 存个位
    reverse(b.begin(), b.end());

    string ans;
    int carry = 0;
    for (size_t i = 0; i < max(a.size(), b.size()) || carry; ++i) {
        int x = (i < a.size() ? a[i] - '0' : 0);
        int y = (i < b.size() ? b[i] - '0' : 0);
        int sum = x + y + carry;
        ans.push_back(static_cast<char>('0' + sum % 10));
        carry = sum / 10;
    }

    reverse(ans.begin(), ans.end());  // 转回高位到低位
    size_t p = 0;  // 去掉前导零，保留单个 0
    while (p + 1 < ans.size() && ans[p] == '0') {
        ++p;
    }
    cout << ans.substr(p) << "\n";
    return 0;
}
