// 例 17-3 岛屿个数（第 14 届 2023 省赛 C/C++ 大学 B 组 试题 F，程序设计，15 分）
// 地图只含字符 0（海水）与 1（陆地）；岛屿由上下左右四方向相邻的 1 组成。
// 被某个岛屿的“环”完全围住的岛屿是子岛屿，统计时不计入，只数最外层岛屿。
// 做法：先用八方向 DFS 从边界海水向外扩散（海水八方向连通，才能穿过对角缝隙
// 判定“环”是否封闭）；扩散中第一次遇到未访问陆地，就用四方向 DFS 标记整座岛并计数。
// 被环围住的内部海水无法从边界到达，其中的子岛屿也就不会被外海扩散碰到。
#include <bits/stdc++.h>
using namespace std;

int m, n;
vector<string> grid;
vector<vector<char>> seaVis;
vector<vector<char>> landVis;
int answer;

const int DX8[8] = {-1, -1, -1, 0, 0, 1, 1, 1};
const int DY8[8] = {-1, 0, 1, -1, 1, -1, 0, 1};
const int DX4[4] = {-1, 0, 1, 0};
const int DY4[4] = {0, -1, 0, 1};

bool inside(int x, int y) {
    return 0 <= x && x < m && 0 <= y && y < n;
}

// 四方向标记一整座陆地岛屿。
void landDfs(int x, int y) {
    landVis[x][y] = 1;
    for (int d = 0; d < 4; ++d) {
        int nx = x + DX4[d];
        int ny = y + DY4[d];
        if (inside(nx, ny) && grid[nx][ny] == '1' && !landVis[nx][ny]) {
            landDfs(nx, ny);
        }
    }
}

// 八方向扩散外海；遇到未访问陆地说明发现一座最外层岛屿。
void seaDfs(int x, int y) {
    seaVis[x][y] = 1;
    for (int d = 0; d < 8; ++d) {
        int nx = x + DX8[d];
        int ny = y + DY8[d];
        if (!inside(nx, ny)) {
            continue;
        }
        if (grid[nx][ny] == '0' && !seaVis[nx][ny]) {
            seaDfs(nx, ny);
        } else if (grid[nx][ny] == '1' && !landVis[nx][ny]) {
            ++answer;
            landDfs(nx, ny);
        }
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    int T;
    cin >> T;
    while (T--) {
        cin >> m >> n;
        grid.resize(m);
        for (int i = 0; i < m; ++i) {
            cin >> grid[i];
        }
        seaVis.assign(m, vector<char>(n, 0));
        landVis.assign(m, vector<char>(n, 0));
        answer = 0;

        bool hasBorderSea = false;
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                bool onBorder = (i == 0 || i == m - 1 || j == 0 || j == n - 1);
                if (onBorder && grid[i][j] == '0' && !seaVis[i][j]) {
                    hasBorderSea = true;
                    seaDfs(i, j);
                }
            }
        }
        if (!hasBorderSea) {
            // 边界没有海水，整张图都是陆地，本身就是一座最外层岛屿。
            answer = 1;
        }
        cout << answer << "\n";
    }
    return 0;
}
