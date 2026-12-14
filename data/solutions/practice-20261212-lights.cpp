#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        vector<string> original(5);
        for (auto &s : original) cin >> s;
        int ans = 7;
        for (int mask = 0; mask < 32; ++mask) {
            auto g = original; // 每个首行方案都从原图开始
            int steps = 0;
            auto press = [&](int r, int c) {
                const int dr[] = {0, 1, -1, 0, 0}, dc[] = {0, 0, 0, 1, -1};
                for (int d = 0; d < 5; ++d) {
                    int x = r + dr[d], y = c + dc[d];
                    if (x >= 0 && x < 5 && y >= 0 && y < 5)
                        g[x][y] = (g[x][y] == '0' ? '1' : '0');
                }
                ++steps;
            };
            for (int j = 0; j < 5; ++j)
                if ((mask >> j) & 1) press(0, j);
            for (int i = 0; i < 4; ++i)
                for (int j = 0; j < 5; ++j)
                    if (g[i][j] == '0') press(i + 1, j);
            if (g[4] == "11111") ans = min(ans, steps);
        }
        cout << (ans <= 6 ? ans : -1) << '\n';
    }
}
