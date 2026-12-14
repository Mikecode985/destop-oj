// 例 18-4 网格最短路径与路径还原（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n×m 网格中 S 为起点、T 为终点、. 可走、# 为障碍，每次上下左右移动一格；
// 先求 S 到 T 的最少步数，再输出一条最短路径的移动序列（U/D/L/R），不可达只输出 -1。
// BFS 首次到达某格时用 parent 记录来源格；终点沿 parent 回溯到起点，再把方向序列反转。
// 方向按 U、R、D、L 的固定顺序扩展，因此多条最短路径时得到唯一确定的一条。
#include <bits/stdc++.h>
using namespace std;

const int DX4[4] = {-1, 0, 1, 0};
const int DY4[4] = {0, 1, 0, -1};
const char DIR_CHAR[4] = {'U', 'R', 'D', 'L'};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<string> grid(n);
    int sx = -1, sy = -1, tx = -1, ty = -1;
    for (int i = 0; i < n; ++i) {
        cin >> grid[i];
        for (int j = 0; j < m; ++j) {
            if (grid[i][j] == 'S') {
                sx = i;
                sy = j;
            } else if (grid[i][j] == 'T') {
                tx = i;
                ty = j;
            }
        }
    }

    vector<vector<int>> dist(n, vector<int>(m, -1));
    vector<vector<int>> parentX(n, vector<int>(m, -1));
    vector<vector<int>> parentY(n, vector<int>(m, -1));
    queue<pair<int, int>> q;
    dist[sx][sy] = 0;
    q.push(make_pair(sx, sy));

    while (!q.empty()) {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();
        if (x == tx && y == ty) {
            break;
        }
        for (int d = 0; d < 4; ++d) {
            int nx = x + DX4[d];
            int ny = y + DY4[d];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) {
                continue;
            }
            if (grid[nx][ny] == '#' || dist[nx][ny] != -1) {
                continue;
            }
            dist[nx][ny] = dist[x][y] + 1;
            parentX[nx][ny] = x;  // 首次到达时记录前驱，之后不再覆盖
            parentY[nx][ny] = y;
            q.push(make_pair(nx, ny));
        }
    }

    if (dist[tx][ty] == -1) {
        cout << -1 << "\n";
        return 0;
    }

    vector<char> moves;
    int x = tx, y = ty;
    while (x != sx || y != sy) {
        int px = parentX[x][y];
        int py = parentY[x][y];
        if (x == px - 1) {
            moves.push_back('U');  // 从父格向上走到当前格
        } else if (x == px + 1) {
            moves.push_back('D');
        } else if (y == py - 1) {
            moves.push_back('L');
        } else {
            moves.push_back('R');
        }
        x = px;
        y = py;
    }
    reverse(moves.begin(), moves.end());  // 回溯得到的是从终点到起点，反转后才是正向移动序列

    cout << dist[tx][ty] << "\n";
    for (char c : moves) {
        cout << c;
    }
    cout << "\n";
    return 0;
}
