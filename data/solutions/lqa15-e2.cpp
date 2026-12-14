// 例 15-2 快速幂（洛谷 P1226【模板】快速幂，外部模板题，非蓝桥真题）
// 输入三个整数 a b p，求 a^b mod p；输出格式固定为 "a^b mod p=s"。
// 指数按二进制拆分，底数每轮平方取模，时间 O(log b)。
#include <bits/stdc++.h>
using namespace std;

long long modPow(long long a, long long e, long long mod) {
    long long ans = 1 % mod;  // mod>=2，初始结果为 1
    long long base = a % mod;
    while (e > 0) {
        if (e & 1LL) {
            ans = ans * base % mod;  // 当前二进制位为 1，累乘底数
        }
        base = base * base % mod;    // 底数平方
        e >>= 1;
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    long long a, b, p;
    cin >> a >> b >> p;

    long long s = modPow(a, b, p);
    cout << a << "^" << b << " mod " << p << "=" << s << "\n";
    return 0;
}
