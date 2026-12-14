// 例 26-1 填充（第 14 届（2023）蓝桥杯软件赛 C/C++ 大学 C 组 试题 D，真题）
// 长度 n 的 01 串，? 可填 0 或 1，求填充后互不重叠的 00、11 子串最大个数。
// 骗分分层：n<=20 时枚举所有 ? 的填法（2^k），每种填法从左到右贪心数不重叠相等对；
// n 更大时走 O(n) 的两状态 DP：f[i][c] 表示第 i 位为 c 且尚未与前一位配对，
// g[i][c] 表示第 i 位为 c 且已与前一位配对；选边 (i-1,i) 要求两位同色且前一位未配对。
#include <bits/stdc++.h>
using namespace std;

const int BRUTE_LIMIT = 20;

int countPairs(const string& s) {
    int ans = 0;
    int i = 0;
    while (i + 1 < (int)s.size()) {
        if (s[i] == s[i + 1]) {
            ++ans;
            i += 2;
        } else {
            ++i;
        }
    }
    return ans;
}

int solveBrute(const string& raw) {
    vector<int> qpos;
    for (int i = 0; i < (int)raw.size(); ++i) {
        if (raw[i] == '?') {
            qpos.push_back(i);
        }
    }
    int k = (int)qpos.size();
    int best = 0;
    for (int mask = 0; mask < (1 << k); ++mask) {
        string cur = raw;
        for (int j = 0; j < k; ++j) {
            cur[qpos[j]] = ((mask >> j) & 1) ? '1' : '0';
        }
        best = max(best, countPairs(cur));
    }
    return best;
}

int solveDp(const string& raw) {
    int n = (int)raw.size();
    const int NEG = -1000000000;
    vector<array<int, 2> > f(n + 1), g(n + 1);
    for (int i = 0; i <= n; ++i) {
        f[i] = {NEG, NEG};
        g[i] = {NEG, NEG};
    }
    for (int c = 0; c < 2; ++c) {
        if (raw[0] == '?' || raw[0] - '0' == c) {
            f[1][c] = 0;
        }
    }
    for (int i = 2; i <= n; ++i) {
        for (int c = 0; c < 2; ++c) {
            if (raw[i - 1] != '?' && raw[i - 1] - '0' != c) {
                continue;
            }
            int bestPrev = max(f[i - 1][0], f[i - 1][1]);
            bestPrev = max(bestPrev, max(g[i - 1][0], g[i - 1][1]));
            f[i][c] = bestPrev;  // 不选边 (i-1,i)，第 i 位保持未配对
            if (f[i - 1][c] != NEG) {
                g[i][c] = f[i - 1][c] + 1;  // 选边，前一位必须未配对且同为 c
            }
        }
    }
    int ans = 0;
    for (int c = 0; c < 2; ++c) {
        ans = max(ans, max(f[n][c], g[n][c]));
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string s;
    cin >> s;
    int ans = ((int)s.size() <= BRUTE_LIMIT) ? solveBrute(s) : solveDp(s);
    cout << ans << "\n";
    return 0;
}
