// 例 12-4 含障碍的网格路径计数（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 R C 与 R 行 C 列网格（'.' 可走、'#' 障碍），每步只能向右或向下，
// 输出从左上角到右下角的合法路径数对 10^9+7 取模。下标从 0 开始。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 stdio 同步，逐行读入网格字符更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int R, C;
    cin >> R >> C;
    vector<string> grid(R);
    for (int r = 0; r < R; ++r) cin >> grid[r];  // '.' 可走，'#' 是障碍

    const long long MOD = 1000000007LL;
    vector<vector<long long>> dp(R, vector<long long>(C, 0));  // dp[r][c]：到 (r,c) 的路径数

    for (int r = 0; r < R; ++r) {
        for (int c = 0; c < C; ++c) {
            if (grid[r][c] == '#') {
                dp[r][c] = 0;     // 障碍格：没有路径能到达
                continue;
            }
            if (r == 0 && c == 0) {
                dp[r][c] = 1;     // 起点：只有「站着」这一种
                continue;
            }
            long long fromUp = (r > 0 ? dp[r - 1][c] : 0);
            long long fromLeft = (c > 0 ? dp[r][c - 1] : 0);
            dp[r][c] = (fromUp + fromLeft) % MOD;  // 上方、左方两类来路互不重叠，直接相加
        }
    }

    cout << dp[R - 1][C - 1] << "\n";  // 终点格子就是答案
    return 0;
}

/*
// 教学存证段（不参与编译）：一维滚动写法，空间从 R*C 降到 C。
// 更新前 dp[c] 是正上方旧值，更新后 dp[c-1] 是正左方新值。
vector<long long> dpRoll(C, 0);
for (int r = 0; r < R; ++r) {
    for (int c = 0; c < C; ++c) {
        if (grid[r][c] == '#') {
            dpRoll[c] = 0;
            continue;
        }
        if (r == 0 && c == 0) {
            dpRoll[c] = 1;
            continue;
        }
        long long up = dpRoll[c];
        long long left = (c > 0 ? dpRoll[c - 1] : 0);
        dpRoll[c] = (up + left) % MOD;
    }
}
// 终点答案为 dpRoll[C - 1]，与二维版本逐格一致。
*/
