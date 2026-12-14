#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, m, k;
        cin >> n >> m >> k;
        string s, x;
        cin >> s >> x;
        string t = s;
        // 每 30 个字符一组，传递消息中的两个字母 a,b（0..25）
        for (int g = 0; g < m / 2; g++) {
            int a = x[2 * g] - 'a', b = x[2 * g + 1] - 'a';
            int base = 30 * g;
            if (b > 0)
                t[base + a] = char('a' + (s[base + a] - 'a' + b) % 26);
            else if (a > 0)
                t[base + 26] = char('a' + (s[base + 26] - 'a' + a) % 26);
            // a=b=0 时不修改
        }
        cout << t << '\n';
    }
    return 0;
}
