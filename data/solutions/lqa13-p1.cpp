// 练 13-1 留言墙字母榜（原创·仿真题，模拟赋分）
// 统计小写字母出现次数，输出次数最多的字母；并列时取字典序最小者，再输出其次数。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    string s;
    cin >> s;
    int cnt[26] = {0};
    for (char ch : s) {
        ++cnt[ch - 'a'];
    }
    int best = 0;  // 先假定字母 a 最多，之后只在严格更大时更新，并列保留更小字母
    for (int c = 1; c < 26; ++c) {
        if (cnt[c] > cnt[best]) {
            best = c;
        }
    }
    cout << static_cast<char>('a' + best) << "\n";
    cout << cnt[best] << "\n";
    return 0;
}
