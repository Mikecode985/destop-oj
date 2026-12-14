// 例 20-2 两条留言的最长公共部分（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 两条由小写字母组成的留言 a、b，求最长公共子序列长度（字符不必连续，但相对顺序必须一致）。
// f[i][j] 表示 a 的前 i 个字符与 b 的前 j 个字符的最长公共子序列长度；
// 末字符相等时 f[i][j]=f[i-1][j-1]+1，否则取 f[i-1][j] 与 f[i][j-1] 的较大值。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string a, b;
    cin >> a >> b;
    int n = static_cast<int>(a.size());
    int m = static_cast<int>(b.size());

    vector<vector<int>> f(n + 1, vector<int>(m + 1, 0));
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            if (a[i - 1] == b[j - 1]) {
                f[i][j] = f[i - 1][j - 1] + 1;
            } else {
                f[i][j] = max(f[i - 1][j], f[i][j - 1]);
            }
        }
    }

    cout << f[n][m] << "\n";
    return 0;
}
