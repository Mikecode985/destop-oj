#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        string s;
        cin >> n >> s;
        // 固定方案：原样保留每一位，在相邻两位之间插入
        // 与两者都不同的最小数字（0/1/2 中总存在）
        string t;
        t += s[0];
        for (int i = 1; i < n; i++) {
            int x = s[i - 1] - '0', y = s[i] - '0';
            int z = 0;
            while (z == x || z == y) z++;
            t += char('0' + z);
            t += s[i];
        }
        cout << t << '\n';
    }
    return 0;
}
