// 练 20-1 回文字串（洛谷 P1435 [IOI 2000]，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// 给定字符串（区分大小写），通过插入最少字符使其成为回文，求最少插入数。
// 区间 DP：f[i][j] 表示子串 s[i..j] 变成回文的最少插入数；
// 两端相等时可直接匹配 f[i+1][j-1]，否则在“左端插入”和“右端插入”两个前驱中取较小值再加 1。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string s;
    cin >> s;
    int n = static_cast<int>(s.size());

    vector<vector<int>> f(n, vector<int>(n, 0));
    for (int len = 2; len <= n; ++len) {
        for (int i = 0; i + len - 1 < n; ++i) {
            int j = i + len - 1;
            if (s[i] == s[j]) {
                f[i][j] = (len == 2 ? 0 : f[i + 1][j - 1]);
            } else {
                f[i][j] = min(f[i + 1][j], f[i][j - 1]) + 1;
            }
        }
    }

    cout << f[0][n - 1] << "\n";
    return 0;
}
