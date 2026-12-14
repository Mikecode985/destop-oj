// 例 16-5 模意义下的组合数（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n m（0 <= m <= n <= 1000000），输出 C(n,m) 对 1000000007 取模。
// 模意义下没有“除法”，除以 m! 要乘它的逆元；模数为质数，用费马小定理
// inv(x) = x^(MOD-2) mod MOD。先预处理阶乘与逆阶乘，再套组合数公式。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

long long modPow(long long base, long long exponent) {
    long long result = 1;
    while (exponent > 0) {
        if (exponent & 1LL) {
            result = result * base % MOD;
        }
        base = base * base % MOD;
        exponent >>= 1;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    int n, m;
    cin >> n >> m;
    if (m < 0 || m > n) {
        cout << 0 << "\n";
        return 0;
    }

    vector<long long> fact(n + 1), invFact(n + 1);
    fact[0] = 1;
    for (int i = 1; i <= n; ++i) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    invFact[n] = modPow(fact[n], MOD - 2);
    for (int i = n; i >= 1; --i) {
        invFact[i - 1] = invFact[i] * i % MOD;
    }

    long long answer = fact[n] * invFact[m] % MOD * invFact[n - m] % MOD;
    cout << answer << "\n";
    return 0;
}
