// 练 17-3 校园迷宫（原创·仿真题，模拟赋分 10 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n×m 网格中 0 表示可走、1 表示障碍；从起点 (sx,sy) 出发，每次上下左右移动到相邻可走格，
// 不能重复经过同一格子，求到达终点 (tx,ty) 的简单路径条数。
// 路径枚举型回溯：进入格子时标记 visited，递归返回后必须撤销标记；
// 与“连通块染色”不同，这里要回退到兄弟分支，标记若不撤销，整棵搜索树都会被污染。
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<string> grid;
vector<vector<bool>> visited;
int sx, sy, tx, ty;
long long answer = 0;

const int DX4[4] = {-1, 0, 1, 0};
const int DY4[4] = {0, -1, 0, 1};

void dfs(int x, int y) {
    if (x == tx && y == ty) {
        ++answer;  // 到达终点，得到一条合法简单路径
        return;
    }
    for (int d = 0; d < 4; ++d) {
        int nx = x + DX4[d];
        int ny = y + DY4[d];
        if (nx < 0 || nx >= n || ny < 0 || ny >= m) {
            continue;
        }
        if (grid[nx][ny] == '1' || visited[nx][ny]) {
            continue;
        }
        visited[nx][ny] = true;
        dfs(nx, ny);
        visited[nx][ny] = false;  // 状态恢复：离开该格，让其他路径可以再次经过
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cin >> n >> m;
    grid.resize(n);
    for (int i = 0; i < n; ++i) {
        cin >> grid[i];
    }
    cin >> sx >> sy >> tx >> ty;  // 输入坐标为 1 基
    --sx;
    --sy;
    --tx;
    --ty;

    visited.assign(n, vector<bool>(m, false));
    visited[sx][sy] = true;
    dfs(sx, sy);
    cout << answer << "\n";
    return 0;
}
