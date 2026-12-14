// 练 18-1 马的遍历（洛谷 P1443，外部模板题，非蓝桥杯真题；时限 1 s、内存 128 MB）
// n×m 棋盘上一匹马位于 (x,y)（输入为 1 基坐标），马按“日”字走八个方向，
// 求马到达每个格子的最少步数，不能到达输出 -1。
// 网格 BFS：把八个马走法写成方向数组，dist 初值 -1 表示未访问，起点置 0。
#include <bits/stdc++.h>
using namespace std;

const int DX8[8] = {-2, -1, 1, 2, 2, 1, -1, -2};
const int DY8[8] = {1, 2, 2, 1, -1, -2, -2, -1};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, x, y;
    cin >> n >> m >> x >> y;
    --x;  // 题面坐标 1 基，代码网格 0 基，读入后统一减 1
    --y;

    vector<vector<int>> dist(n, vector<int>(m, -1));
    queue<pair<int, int>> q;
    dist[x][y] = 0;
    q.push(make_pair(x, y));

    while (!q.empty()) {
        int cx = q.front().first;
        int cy = q.front().second;
        q.pop();
        for (int d = 0; d < 8; ++d) {
            int nx = cx + DX8[d];
            int ny = cy + DY8[d];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) {
                continue;
            }
            if (dist[nx][ny] != -1) {
                continue;
            }
            dist[nx][ny] = dist[cx][cy] + 1;
            q.push(make_pair(nx, ny));
        }
    }

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            cout << dist[i][j];
            cout << (j + 1 == m ? '\n' : ' ');
        }
    }
    return 0;
}
