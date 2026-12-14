// 例 13-4 留言里的景点名（原创·仿真题，模拟赋分）
// 用 KMP 前缀函数求模式串 t 在文本串 s 中的全部出现（允许重叠）：
// 第一行输出出现次数，第二行按升序输出 0 起起始位置；次数为 0 时只输出 0。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，|s|、|t| 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    string s, t;
    cin >> s >> t;
    int m = static_cast<int>(t.size());
    vector<int> pi(m, 0);
    for (int i = 1; i < m; ++i) {
        int j = pi[i - 1];
        while (j > 0 && t[i] != t[j]) {
            j = pi[j - 1];  // 失配沿前缀函数回退，不回退主串指针
        }
        if (t[i] == t[j]) {
            ++j;
        }
        pi[i] = j;
    }
    vector<int> pos;
    int j = 0;
    for (int i = 0; i < static_cast<int>(s.size()); ++i) {
        while (j > 0 && s[i] != t[j]) {
            j = pi[j - 1];
        }
        if (s[i] == t[j]) {
            ++j;
        }
        if (j == m) {
            pos.push_back(i - m + 1);  // 本次匹配的 0 起起点
            j = pi[j - 1];  // 匹配成功后回退，继续寻找重叠出现
        }
    }
    cout << pos.size() << "\n";
    for (int k = 0; k < static_cast<int>(pos.size()); ++k) {
        if (k > 0) {
            cout << ' ';
        }
        cout << pos[k];
    }
    if (!pos.empty()) {
        cout << "\n";
    }
    return 0;
}
