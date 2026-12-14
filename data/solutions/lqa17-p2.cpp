// 练 17-2 数字接龙（第 15 届 2024 省赛 C/C++ 大学 B 组 试题 F，程序设计，15 分）
// n×n 棋盘，每格数字在 0..k-1；从 (0,0) 出发到 (n-1,n-1)，每步可走八方向，
// 经过格子的数字必须按 0,1,...,k-1,0,1,... 循环；每个格子恰好经过一次；
// 路径不能交叉（同一 2×2 方格的两条对角线不能同时被使用）。
// 多解时输出字典序最小的方向串，无解输出 -1。方向编号：0 上、1 右上、2 右、3 右下、
// 4 下、5 左下、6 左、7 左上；按 0..7 顺序尝试，首次成功即字典序最小。
#include <bits/stdc++.h>
using namespace std;

int n, k;
int grid[12][12];
bool visited[12][12];
bool edgeUsed[100][100];  // 仅记录已使用的对角边，用于交叉判定
string path;

const int DX[8] = {-1, -1, 0, 1, 1, 1, 0, -1};
const int DY[8] = {0, 1, 1, 1, 0, -1, -1, -1};

bool dfs(int x, int y, int step) {
    if (step == n * n - 1) {
        return x == n - 1 && y == n - 1;  // 所有格子都经过且终点为右下角
    }
    for (int d = 0; d < 8; ++d) {
        int nx = x + DX[d];
        int ny = y + DY[d];
        if (nx < 0 || nx >= n || ny < 0 || ny >= n || visited[nx][ny]) {
            continue;
        }
        if (grid[nx][ny] != (step + 1) % k) {
            continue;  // 数字必须按 0,1,...,k-1 循环
        }

        bool diagonal = (DX[d] != 0 && DY[d] != 0);
        int p1 = x * n + y;
        int p2 = nx * n + ny;
        if (diagonal) {
            // 当前对角线的另一条对角线端点为 (x,ny) 与 (nx,y)，若已使用则线路交叉。
            int q1 = x * n + ny;
            int q2 = nx * n + y;
            if (edgeUsed[q1][q2]) {
                continue;
            }
            edgeUsed[p1][p2] = true;
            edgeUsed[p2][p1] = true;
        }

        visited[nx][ny] = true;
        path.push_back(char('0' + d));
        if (dfs(nx, ny, step + 1)) {
            return true;
        }
        path.pop_back();
        visited[nx][ny] = false;  // 状态恢复：撤销访问标记，供兄弟分支使用
        if (diagonal) {
            edgeUsed[p1][p2] = false;
            edgeUsed[p2][p1] = false;
        }
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cin >> n >> k;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            cin >> grid[i][j];
        }
    }

    if (n == 1) {
        cout << "\n";  // 起点即终点，没有移动
        return 0;
    }

    visited[0][0] = true;
    if (grid[0][0] != 0 || !dfs(0, 0, 0)) {
        cout << -1 << "\n";
    } else {
        cout << path << "\n";
    }
    return 0;
}
