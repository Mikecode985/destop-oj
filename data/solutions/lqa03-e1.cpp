// 例 3-1《因数计数》（洛谷 P10390，第 15 届省 A 组 F 题）
// 主解法：sqrt 成对枚举约数 + 频率数组；答案可能超过 long long，用 __int128。
#include <bits/stdc++.h>
using namespace std;
using I128 = __int128_t;  // 赛场 g++/Dev-C++ 64 位支持 __int128

void printI128(I128 x) {
    if (x == 0) {
        cout << "0\n";
        return;
    }
    string s;
    while (x > 0) {
        s.push_back(char('0' + x % 10));
        x /= 10;
    }
    reverse(s.begin(), s.end());
    cout << s << "\n";
}

int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 1e5，读入更快
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int n;
    cin >> n;
    vector<int> a(n);
    int maxValue = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        maxValue = max(maxValue, a[i]);
    }
    int V = maxValue + 1;
    vector<int> cnt(V, 0), fac(V, 0), mul(V, 0);
    for (int x : a) ++cnt[x];
    // 对每个出现过的值 x，用 sqrt 成对枚举它的约数 d 与 x/d：
    // fac[x] 累计“值为 x 的下标”有多少个因数下标，mul[d] 累计“值为 d 的下标”有多少个倍数下标。
    for (int x = 1; x < V; ++x) {
        if (cnt[x] == 0) continue;
        for (int d = 1; 1LL * d * d <= x; ++d) {
            if (x % d != 0) continue;
            int e = x / d;
            fac[x] += cnt[d];
            mul[d] += cnt[x];
            if (e != d) {
                fac[x] += cnt[e];
                mul[e] += cnt[x];
            }
        }
    }
    // fac[x]、mul[x] 都把当前这个下标自身算进了同值计数，每个出现值减去 1。
    for (int x = 1; x < V; ++x) {
        if (cnt[x] > 0) {
            --fac[x];
            --mul[x];
        }
    }
    long long pairCount = 0;  // 下标不同且满足 a_i 整除 a_k 的有序对 (i,k) 数量
    for (int x = 1; x < V; ++x) {
        pairCount += 1LL * cnt[x] * mul[x];
    }
    // 频率汇总的宽松起算（+1 为汇总口径），再逐条扣除 i=j、k=l、i=l/j=k 等相等情形。
    I128 answer = (I128)pairCount * (pairCount + 1);
    for (int x = 1; x < V; ++x) {
        if (cnt[x] == 0) continue;
        answer -= (I128)cnt[x] * mul[x] * mul[x];       // i = j
        answer -= (I128)cnt[x] * fac[x] * fac[x];       // k = l
        answer -= (I128)cnt[x] * fac[x] * mul[x] * 2;   // i = l 与 j = k 两类
        answer += (I128)cnt[x] * (cnt[x] - 1);          // 同值下标重叠在频率汇总中被重复扣除，加回一次
    }
    printI128(answer);
    return 0;
}
