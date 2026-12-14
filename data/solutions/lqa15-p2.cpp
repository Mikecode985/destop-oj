// 练 15-2 数的拆分（第 13 届 2022 省赛 C/C++ 大学 A 组 I 题，25 分，dotcpp 2670）
// 问 a_i 能否写成 x1^y1 * x2^y2，其中 y1,y2>=2。
// 判据：质因数分解后不存在指数为 1 的质因子（每个指数都 >=2）。
// 1e18 无法完整试除到 sqrt，先快速判完全平方/立方，再用 <=4000 的质数试除；
// 剩余因子均 >4000；非平方/立方最小形态 p^2q^3≈1.0268e18>1e18，故必为平方或立方。
#include <bits/stdc++.h>
using namespace std;

vector<int> primes;

void initPrimes(int limit) {
    vector<bool> composite(limit + 1, false);
    for (int i = 2; i <= limit; ++i) {
        if (!composite[i]) {
            primes.push_back(i);
            if (1LL * i * i <= limit) {
                for (int j = i * i; j <= limit; j += i) {
                    composite[j] = true;
                }
            }
        }
    }
}

bool isSquare(long long x) {
    long long r = static_cast<long long>(sqrtl(static_cast<long double>(x)));
    while ((r + 1) * (r + 1) <= x) {
        ++r;
    }
    while (r * r > x) {
        --r;
    }
    return r * r == x;
}

bool isCube(long long x) {
    long long r = static_cast<long long>(cbrtl(static_cast<long double>(x)));
    while ((r + 1) * (r + 1) * (r + 1) <= x) {
        ++r;
    }
    while (r * r * r > x) {
        --r;
    }
    return r * r * r == x;
}

bool canSplit(long long n) {
    if (n == 1) {
        return true;  // 1 = 1^2 * 1^2
    }
    if (isSquare(n) || isCube(n)) {
        return true;  // 完全平方或立方，一个因子即可，另一个取 1
    }

    long long current = n;
    for (size_t k = 0; k < primes.size(); ++k) {
        long long p = primes[k];
        if (p * p > current) {
            break;  // 剩余 current 已是质数，指数为 1
        }
        int exponent = 0;
        while (current % p == 0) {
            current /= p;
            ++exponent;
        }
        if (exponent == 1) {
            return false;  // 出现指数为 1 的质因子，无法拆成两个 >=2 的幂
        }
    }

    if (current == 1) {
        return true;
    }
    // 剩余因子均 >4000；非平方/立方最小 p^2q^3≈1.0268e18>1e18，故必为平方或立方
    return isSquare(current) || isCube(current);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    initPrimes(4000);

    int T;
    cin >> T;
    while (T--) {
        long long a;
        cin >> a;
        cout << (canSplit(a) ? "yes" : "no") << "\n";
    }
    return 0;
}
