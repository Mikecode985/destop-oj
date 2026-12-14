#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, sr, sc;
    cin >> n >> m >> sr >> sc;
    vector<string> g(n);
    for (auto &row : g) cin >> row;
    --sr; --sc;
    vector<vector<bool>> seen(n, vector<bool>(m));
    queue<pair<int, int>> q;
    q.push({sr, sc});
    seen[sr][sc] = true;
    int area = 0, perimeter = 0;
    const int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        ++area;
        for (int d = 0; d < 4; ++d) {
            int x = r + dr[d], y = c + dc[d];
            if (x < 0 || x >= n || y < 0 || y >= m || g[x][y] == '0') {
                ++perimeter;
            } else if (!seen[x][y]) {
                seen[x][y] = true; // 入队就标记，避免两条路径重复加入同一格
                q.push({x, y});
            }
        }
    }
    cout << area << ' ' << perimeter << '\n';
}
