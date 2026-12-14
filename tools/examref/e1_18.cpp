// lqexam1-18 最长连续相同字符段
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    if (!(cin >> s)) return 0;
    int best = 1, bestPos = 0, cur = 1;
    for (size_t i = 1; i < s.size(); ++i) {
        if (s[i] == s[i - 1]) ++cur;
        else cur = 1;
        if (cur > best) { best = cur; bestPos = static_cast<int>(i) - best + 1; }
    }
    cout << best << "\n" << s[bestPos] << "\n";
    return 0;
}
