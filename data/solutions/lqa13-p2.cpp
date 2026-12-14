// 练 13-2 回文字符串·入门直观法（第 15 届 2024 省赛 C/C++ 大学 C 组 H 题）
// 只能在串首插入 l/q/b：枚举剩余前缀长度 r，要求后缀 s[r..] 全由 l/q/b 组成，
// 且前缀 s[0..r-1] 本身是回文；存在这样的 r 即输出 Yes。
// 时间 O(n^2)，适合教学小数据（单串不超过约 3000）；官方全量数据的 O(n)
// 前缀函数写法见同题进阶参考解 pr13_2_palindrome_string.cpp。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

bool isPalPrefix(const string& s, int r) {
    for (int i = 0; i < r / 2; ++i) {
        if (s[i] != s[r - 1 - i]) {
            return false;
        }
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    int T;
    cin >> T;
    while (T--) {
        string s;
        cin >> s;
        int n = static_cast<int>(s.size());
        int lastBad = -1;  // 最后一个不属于 {l,q,b} 的位置；全是允许字符时为 -1
        for (int i = 0; i < n; ++i) {
            if (s[i] != 'l' && s[i] != 'q' && s[i] != 'b') {
                lastBad = i;
            }
        }
        bool ok = false;
        for (int r = n; r >= lastBad + 1; --r) {
            if (isPalPrefix(s, r)) {  // 前缀回文且后缀可由允许字符前插补齐
                ok = true;
                break;
            }
        }
        cout << (ok ? "Yes" : "No") << "\n";
    }
    return 0;
}
