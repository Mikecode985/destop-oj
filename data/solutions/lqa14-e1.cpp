// 例 14-1 R格式（第 15 届 2024 省赛 C/C++ 大学 B 组 试题 D，洛谷 P10425）
// 把小数 d 乘 2^n 后四舍五入到整数。d 最长 1024 位、n<=1000，不能用 double。
// 去掉小数点得到整数 num（等于 d*10^k），先把 num 连乘 2 共 n 次，
// 再按分母 10^k 切出整数部分与第一位小数；第一位小数 >=5 就给整数部分加 1。
#include <bits/stdc++.h>
using namespace std;

// 十进制大整数串乘一个一位数 x（x 取 0..9），返回新串
string mulSmall(const string& s, int x) {
    string a = s;
    int carry = 0;
    for (int i = static_cast<int>(a.size()) - 1; i >= 0; --i) {
        int cur = (a[i] - '0') * x + carry;
        a[i] = static_cast<char>('0' + cur % 10);
        carry = cur / 10;
    }
    while (carry > 0) {
        a.insert(a.begin(), static_cast<char>('0' + carry % 10));
        carry /= 10;
    }
    int p = 0;  // 去掉前导零，但保留单个 0
    while (p + 1 < static_cast<int>(a.size()) && a[p] == '0') {
        ++p;
    }
    return a.substr(p);
}

// 大整数串加 1，用于四舍五入时的进位
string addOne(string s) {
    int carry = 1;
    for (int i = static_cast<int>(s.size()) - 1; i >= 0 && carry; --i) {
        int cur = (s[i] - '0') + carry;
        s[i] = static_cast<char>('0' + cur % 10);
        carry = cur / 10;
    }
    if (carry > 0) {
        s.insert(s.begin(), '1');
    }
    return s;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，输入只有一行
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲

    int n;
    string d;
    cin >> n >> d;

    size_t dot = d.find('.');
    string intPart = (dot == string::npos ? d : d.substr(0, dot));
    string fracPart = (dot == string::npos ? "" : d.substr(dot + 1));
    int k = static_cast<int>(fracPart.size());

    string num = intPart + fracPart;  // 去掉小数点后的整数，等于 d*10^k
    if (num.empty()) {
        num = "0";
    }
    for (int i = 0; i < n; ++i) {
        num = mulSmall(num, 2);
    }

    // num = d*2^n*10^k；除以 10^k 后，第一位小数决定四舍五入
    string whole;
    char firstFrac = '0';
    int len = static_cast<int>(num.size());
    if (k == 0) {
        whole = num;  // 题面保证含小数点，这里仅作健壮性兜底
    } else if (len <= k) {
        whole = "0";
        string frac = string(k - len, '0') + num;  // 左侧补零到 k 位小数
        firstFrac = frac[0];
    } else {
        whole = num.substr(0, len - k);
        firstFrac = num[len - k];
    }

    if (firstFrac >= '5') {
        whole = addOne(whole);
    }
    cout << whole << "\n";
    return 0;
}
