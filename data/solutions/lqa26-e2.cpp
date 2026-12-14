// 例 26-2 翻转硬币（第 14 届（2023）蓝桥杯软件赛 C/C++ 大学 A 组 试题 J，真题）
// n 枚硬币初始仅第 1 枚朝下，其余朝上；操作 i 翻转所有编号为 i 的倍数的硬币，
// 求让全部硬币朝上所需的最少操作次数。
// 骗分分层：n<=BRUTE_LIMIT 时用硬币状态直接模拟（O(n log n)，覆盖小数据点）；
// 更大的 n 用容斥公式 ans = Σ mu(d) * floor(n / d^2)，线性筛 mu 到 sqrt(n)，
// 该分支对 n<=1e9 可跑；n=1e18 的满分做法为杜教筛加整除分块，本章不展开。
#include <bits/stdc++.h>
using namespace std;

const long long BRUTE_LIMIT = 200000;

long long solveBrute(long long n) {
    vector<unsigned char> coin(n + 1, 0);
    coin[1] = 1;  // 只有第 1 枚硬币朝下
    long long ans = 0;
    for (long long i = 1; i <= n; ++i) {
        if (!coin[i]) {
            continue;  // 当前朝上，无需操作
        }
        ++ans;
        for (long long j = i; j <= n; j += i) {
            coin[j] ^= 1;
        }
    }
    return ans;
}

long long solveRongchi(long long n) {
    long long limit = (long long)sqrt((long double)n);
    while ((limit + 1) * (limit + 1) <= n) {
        ++limit;
    }
    while (limit * limit > n) {
        --limit;
    }
    vector<int> mu(limit + 1, 0);
    vector<int> primes;
    vector<bool> isComposite(limit + 1, false);
    mu[1] = 1;
    for (int i = 2; i <= limit; ++i) {
        if (!isComposite[i]) {
            primes.push_back(i);
            mu[i] = -1;
        }
        for (int p : primes) {
            long long v = 1LL * i * p;
            if (v > limit) {
                break;
            }
            isComposite[v] = true;
            if (i % p == 0) {
                mu[v] = 0;
                break;
            } else {
                mu[v] = -mu[i];
            }
        }
    }
    long long ans = 0;
    for (long long d = 1; d <= limit; ++d) {
        ans += 1LL * mu[d] * (n / (d * d));
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    long long n;
    cin >> n;
    long long ans = (n <= BRUTE_LIMIT) ? solveBrute(n) : solveRongchi(n);
    cout << ans << "\n";
    return 0;
}
