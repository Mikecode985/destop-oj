// 练 15-3 公因数匹配（第 14 届 2023 省赛 C/C++ 大学 C 组 I 题，洛谷 P13896）
// 找字典序最小的下标对 (i,j)，i<j，使 gcd(Ai,Aj)>1。
// 对每个质因子记录它第一次出现的下标；扫描到当前下标 j 时，若某质因子
// 曾在 first[p] 出现，就得到候选 (first[p], j)，全程取字典序最小。
#include <bits/stdc++.h>
using namespace std;

const int MAX_A = 1000000;
vector<int> spf(MAX_A + 1);

void initSmallestPrimeFactor() {
    for (int i = 0; i <= MAX_A; ++i) {
        spf[i] = i;
    }
    for (int i = 2; 1LL * i * i <= MAX_A; ++i) {
        if (spf[i] == i) {
            for (int j = i * i; j <= MAX_A; j += i) {
                if (spf[j] == j) {
                    spf[j] = i;
                }
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    initSmallestPrimeFactor();

    int n;
    cin >> n;

    vector<int> first(MAX_A + 1, 0);  // 每个质因子第一次出现的下标
    int bestI = -1;
    int bestJ = -1;

    for (int index = 1; index <= n; ++index) {
        int value;
        cin >> value;

        vector<int> factors;
        int x = value;
        while (x > 1) {
            int p = spf[x];
            factors.push_back(p);
            while (x % p == 0) {
                x /= p;
            }
        }

        for (size_t k = 0; k < factors.size(); ++k) {
            int p = factors[k];
            if (first[p] != 0) {
                int i = first[p];
                int j = index;
                if (bestI == -1 || i < bestI || (i == bestI && j < bestJ)) {
                    bestI = i;
                    bestJ = j;
                }
            } else {
                first[p] = index;
            }
        }
    }

    cout << bestI << " " << bestJ << "\n";
    return 0;
}
