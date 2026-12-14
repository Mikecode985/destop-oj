// 卷三 T1（原创·仿真，模拟赋分 10 分）：n 名同学排成一列，给定 m 对“不能相邻”的同学，
// 求满足条件的排列数。n <= 8，DFS 逐位填数，填入 x 时检查它与前一位是否为禁止对。
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<vector<char>> forbidden;
vector<int> permutation;
vector<char> used;
long long answer = 0;

void dfs(int pos) {
    if (pos == n) {
        ++answer;
        return;
    }
    for (int x = 1; x <= n; ++x) {
        if (used[x]) {
            continue;
        }
        if (pos > 0 && forbidden[permutation[pos - 1]][x]) {
            continue;
        }
        used[x] = 1;
        permutation.push_back(x);
        dfs(pos + 1);
        permutation.pop_back();
        used[x] = 0;
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n >> m;
    forbidden.assign(n + 1, vector<char>(n + 1, 0));
    for (int i = 0; i < m; ++i) {
        int a, b;
        cin >> a >> b;
        forbidden[a][b] = 1;
        forbidden[b][a] = 1;
    }
    used.assign(n + 1, 0);
    dfs(0);
    cout << answer << "\n";
    return 0;
}
