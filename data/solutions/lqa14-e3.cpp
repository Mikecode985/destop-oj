// 例 14-3 A*B Problem（洛谷 P1303，外部模板题，非蓝桥真题）
// 两个非负整数（每个不超过 10^2000）相乘，用字符串模拟竖式，结果不丢精度。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    string a, b;
    cin >> a >> b;

    reverse(a.begin(), a.end());  // 反转后下标 0 存个位，便于从低位逐位相乘
    reverse(b.begin(), b.end());

    vector<int> c(a.size() + b.size(), 0);
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        for (int j = 0; j < static_cast<int>(b.size()); ++j) {
            c[i + j] += (a[i] - '0') * (b[j] - '0');
        }
    }

    for (int k = 0; k < static_cast<int>(c.size()); ++k) {
        if (c[k] >= 10) {
            if (k + 1 == static_cast<int>(c.size())) {
                c.push_back(0);  // 最高位进位时补一位
            }
            c[k + 1] += c[k] / 10;
            c[k] %= 10;
        }
    }

    while (c.size() > 1 && c.back() == 0) {
        c.pop_back();  // 去掉反转后的高位前导零，保留单个 0
    }

    for (int i = static_cast<int>(c.size()) - 1; i >= 0; --i) {
        cout << c[i];
    }
    cout << "\n";
    return 0;
}
