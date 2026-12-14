// 例 18-1 山门到山顶（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n×m 网格中 S 为山门起点、T 为山顶终点、. 为可走步道、# 为台阶障碍；
// 每次只能向上、下、左、右移动一格，求从 S 到 T 的最少步数，不可达输出 -1。
// 普通队列 BFS：起点 dist=0 入队，队首出队时把未访问邻居的 dist 置为当前格 +1 并入队；
// 队列按距离非递减出队，首次到达终点时的 dist 就是最短步数。
#include <bits/stdc++.h>
using namespace std;

const int DX4[4] = {-1, 0, 1, 0};
const int DY4[4] = {0, -1, 0, 1};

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
    queue<pair<int, int>> q;
    dist[sx][sy] = 0;
    q.push(make_pair(sx, sy));

    while (!q.empty()) {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();
        if (x == tx && y == ty) {
            break;  // 终点首次出队，其 dist 已是最短距离，可提前结束
        }
        for (int d = 0; d < 4; ++d) {
            int nx = x + DX4[d];
            int ny = y + DY4[d];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) {
                continue;  // 先判越界，再访问网格
            }
            if (grid[nx][ny] == '#' || dist[nx][ny] != -1) {
                continue;  // 障碍或已访问：入队即标记，避免同一格重复入队
            }
            dist[nx][ny] = dist[x][y] + 1;
            q.push(make_pair(nx, ny));
        }
    }

    cout << dist[tx][ty] << "\n";
    return 0;
}
