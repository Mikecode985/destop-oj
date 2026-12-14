// 例 12-5 网格最小路径和（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 R C 与 R 行 C 个非负代价，每步只能向右或向下，输出左上到右下的最小代价和。
// 下标从 0 开始；首行或首列缺失的前驱用 INF 占位，min 自动取到有效的另一侧来路（本题无障碍，所有格均可达）。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭流同步，读入 R*C 个代价整数时降低开销
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int R, C;
    cin >> R >> C;
    vector<vector<long long>> grid(R, vector<long long>(C));
    for (int r = 0; r < R; ++r)
        for (int c = 0; c < C; ++c)
            cin >> grid[r][c];           // grid[r][c] 是该格代价，转移时加到前驱最小值上

    const long long INF = (1LL << 62);    // 极大值：边界缺失前驱的占位，本题无真正不可达格
    vector<vector<long long>> dp(R, vector<long long>(C, INF));
    dp[0][0] = grid[0][0];                // 起点代价就是起点格子本身

    for (int r = 0; r < R; ++r) {
        for (int c = 0; c < C; ++c) {
            if (r == 0 && c == 0) continue;   // 起点已初始化，跳过
            long long fromUp = (r > 0 ? dp[r - 1][c] : INF);
            long long fromLeft = (c > 0 ? dp[r][c - 1] : INF);
            dp[r][c] = min(fromUp, fromLeft) + grid[r][c];  // 取较小来路再加本格代价
        }
    }

    cout << dp[R - 1][C - 1] << "\n";    // 终点格子的最小代价就是答案
    return 0;
}

/*
// 教学存证段（不参与编译）：一维滚动写法，更新前 dp[c] 是上方、更新后 dp[c-1] 是左方。
vector<long long> dpRoll(C, INF);
for (int r = 0; r < R; ++r) {
    for (int c = 0; c < C; ++c) {
        if (r == 0 && c == 0) {
            dpRoll[c] = grid[r][c];
            continue;
        }
        long long up = (r > 0 ? dpRoll[c] : INF);
        long long left = (c > 0 ? dpRoll[c - 1] : INF);
        dpRoll[c] = min(up, left) + grid[r][c];
    }
}
// 终点答案为 dpRoll[C - 1]，与二维版本一致。
*/
