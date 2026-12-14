// 例 18-3 多个入口同时扩散（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n×m 网格中 S 表示景区入口（可能有多个），. 为可走步道，# 为障碍；
// 游客从任意入口出发，求每个可走格到最近入口的步数，输出所有可走格中的最大最近距离；
// 若存在无法从任何入口到达的可走格，输出 -1。
// 多源 BFS：开始时把所有 S 同时入队并置 dist=0，之后与单源 BFS 完全相同；
// 同一格第一次被某个入口扩散到时的距离，就是到最近入口的距离。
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
    vector<vector<int>> dist(n, vector<int>(m, -1));
    queue<pair<int, int>> q;

    for (int i = 0; i < n; ++i) {
        cin >> grid[i];
        for (int j = 0; j < m; ++j) {
            if (grid[i][j] == 'S') {
                dist[i][j] = 0;  // 所有入口同层、距离 0，必须在开始时一起入队
                q.push(make_pair(i, j));
            }
        }
    }

    while (!q.empty()) {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();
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
            q.push(make_pair(nx, ny));
        }
    }

    int answer = 0;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            if (grid[i][j] == '#') {
                continue;
            }
            if (dist[i][j] == -1) {
                cout << -1 << "\n";  // 有可走格到不了任何入口
                return 0;
            }
            answer = max(answer, dist[i][j]);
        }
    }
    cout << answer << "\n";
    return 0;
}
