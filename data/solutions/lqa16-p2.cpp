// 练 16-2 黑客（第 16 届 2025 省赛 C/C++ 大学 A 组 试题 E，程序设计，分值以当年试卷为准）
// 输入第一行 T = n*m+2，第二行 T 个整数（被打乱的 n、m 与 n*m 个矩阵元素）。
// 对每一种有序维度 (r,c)（r*c = T-2），从多重集里各去掉一个 r、c（r=c 时去两个），
// 剩余 r*c 个数排成 r 行 c 列矩阵的方案数是多重集排列数 (r*c)! / ∏cnt[v]!，
// 把所有合法维度的方案数相加，对 1000000007 取模。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;
const int MAX_VALUE = 500000;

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

    int T;
    cin >> T;
    vector<int> cnt(MAX_VALUE + 1, 0);
    vector<int> distinct;
    for (int i = 0; i < T; ++i) {
        int x;
        cin >> x;
        if (cnt[x] == 0) {
            distinct.push_back(x);
        }
        ++cnt[x];
    }

    int target = T - 2;  // n*m
    vector<long long> fact(T + 1), invFact(T + 1);
    fact[0] = 1;
    for (int i = 1; i <= T; ++i) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    invFact[T] = modPow(fact[T], MOD - 2);
    for (int i = T; i >= 1; --i) {
        invFact[i - 1] = invFact[i] * i % MOD;
    }

    long long answer = 0;
    for (int r = 1; 1LL * r * r <= target; ++r) {
        if (target % r != 0) {
            continue;
        }
        int c = target / r;
        vector<pair<int, int>> dimensions;
        dimensions.push_back(make_pair(r, c));
        if (r != c) {
            dimensions.push_back(make_pair(c, r));  // 行列有序，(1,4) 与 (4,1) 不同
        }

        for (size_t k = 0; k < dimensions.size(); ++k) {
            int rr = dimensions[k].first;
            int cc = dimensions[k].second;
            if (cnt[rr] < 1 || cnt[cc] < 1) {
                continue;
            }
            if (rr == cc && cnt[rr] < 2) {
                continue;  // 维度相同，需要两个相同的数充当 n 和 m
            }

            long long denominator = 1;
            bool valid = true;
            for (size_t i = 0; i < distinct.size(); ++i) {
                int v = distinct[i];
                int adjusted = cnt[v] - (v == rr ? 1 : 0) - (v == cc ? 1 : 0);
                if (adjusted < 0) {
                    valid = false;
                    break;
                }
                denominator = denominator * invFact[adjusted] % MOD;
            }
            if (!valid) {
                continue;
            }

            long long ways = fact[target] * denominator % MOD;
            answer = (answer + ways) % MOD;
        }
    }

    cout << answer << "\n";
    return 0;
}
