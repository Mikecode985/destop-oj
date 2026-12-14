// 结果填空 13-2（原创·仿真题，模拟赋分）
// 模式串 p="ababa"，手算 KMP 的 next 数组（0 起下标），求 next[4]。
// next[i] 表示前缀 p[0..i] 的最长相等真前缀/后缀长度。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    string p = "ababa";
    int m = static_cast<int>(p.size());
    vector<int> nxt(m, 0);
    for (int i = 1; i < m; ++i) {
        int j = nxt[i - 1];
        while (j > 0 && p[i] != p[j]) {
            j = nxt[j - 1];
        }
        if (p[i] == p[j]) {
            ++j;
        }
        nxt[i] = j;
    }
    cout << nxt[m - 1] << "\n";  // next[4]
    return 0;
}
