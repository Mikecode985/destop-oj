// 练 14-1 X进制减法（第 13 届 2022 省赛 C/C++ 大学 B 组 E 题，洛谷 P8782，15 分）
// 每一数位的进制不固定：第 i 位（从低位起）的合法进制至少为 max(a_i,b_i)+1，
// 且不超过 N+1。要让 A-B 最小，每一位取最小合法进制 r_i=max(2,max(a_i,b_i)+1)。
// 从低位到高位用权值 weight 累加差值，全程对 10^9+7 取模。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    int n;
    cin >> n;

    int ma;
    cin >> ma;
    vector<int> a(ma);
    for (int i = 0; i < ma; ++i) {
        cin >> a[i];  // 输入按高位到低位
    }

    int mb;
    cin >> mb;
    vector<int> b(mb);
    for (int i = 0; i < mb; ++i) {
        cin >> b[i];
    }

    reverse(a.begin(), a.end());  // 转成低位到高位
    reverse(b.begin(), b.end());

    int len = max(ma, mb);
    long long weight = 1;  // 当前位的位权，最低位为 1
    long long ans = 0;
    for (int i = 0; i < len; ++i) {
        int ai = (i < ma ? a[i] : 0);
        int bi = (i < mb ? b[i] : 0);

        ans = (ans + static_cast<long long>(ai - bi) * weight) % MOD;
        if (ans < 0) {
            ans += MOD;  // C++ 取模对负数会留负余数，这里修正到 [0,MOD)
        }

        int base = max(2, max(ai, bi) + 1);  // 该位最小合法进制
        weight = weight * base % MOD;        // 下一位的位权
    }

    cout << ans << "\n";
    return 0;
}
