// 例 20-3 留言修改最少次数（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 把留言 a 改成 b，允许插入、删除、替换一个字符，求最少操作次数（编辑距离）。
// f[i][j] 表示 a 的前 i 个字符变成 b 的前 j 个字符的最少次数；
// 末字符相等时可直接匹配 f[i-1][j-1]，否则在删除、插入、替换三个前驱中取最小再加 1。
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
    for (int i = 0; i <= n; ++i) {
        f[i][0] = i;  // a 的前 i 个字符变成空串，只能逐个删除
    }
    for (int j = 0; j <= m; ++j) {
        f[0][j] = j;  // 空串变成 b 的前 j 个字符，只能逐个插入
    }

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            if (a[i - 1] == b[j - 1]) {
                f[i][j] = f[i - 1][j - 1];  // 末字符相同，无需操作
            } else {
                f[i][j] = min(f[i - 1][j] + 1,       // 删除 a 的第 i 个字符
                              min(f[i][j - 1] + 1,    // 插入 b 的第 j 个字符
                                  f[i - 1][j - 1] + 1));  // 把末字符替换
            }
        }
    }

    cout << f[n][m] << "\n";
    return 0;
}
