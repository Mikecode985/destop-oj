// 卷四 T1（原创·仿真，模拟赋分 10 分）：统计区间 [L,R] 中十进制表示不含数字 4 的整数个数。
// 数位 DP：countNo4(x) 统计 0..x 中不含 4 的数，答案为 countNo4(R)-countNo4(L-1)。
#include <bits/stdc++.h>
using namespace std;

long long countNo4(long long x) {
    if (x < 0) {
        return 0;
    }
    string digits = to_string(x);
    int len = (int)digits.size();
    vector<vector<long long>> memo(len, vector<long long>(2, -1));
    function<long long(int, bool)> dfs = [&](int pos, bool tight) -> long long {
        if (pos == len) {
            return 1;
        }
        long long &cached = memo[pos][tight ? 1 : 0];
        if (cached != -1) {
            return cached;
        }
        cached = 0;
        int limit = tight ? (digits[pos] - '0') : 9;
        for (int d = 0; d <= limit; ++d) {
            if (d == 4) {
                continue;
            }
            cached += dfs(pos + 1, tight && d == limit);
        }
        return cached;
    };
    return dfs(0, true);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    long long L, R;
    cin >> L >> R;
    cout << countNo4(R) - countNo4(L - 1) << "\n";
    return 0;
}
