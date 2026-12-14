// 练 17-1 排队合影（原创·仿真题，模拟赋分 10 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 位同学编号 1..n 排成一排合影，给定 m 对“不能相邻”的同学（禁忌对，无序）。
// 求满足所有禁忌的排列数。
// 全排列回溯：used[i] 标记同学 i 是否已入座；每填一个位置只检查他与上一位是否为禁忌对。
// 递归返回前必须把 used[i] 恢复为 false，否则兄弟分支会误以为该同学已被占用。
#include <bits/stdc++.h>
using namespace std;

int n, m;
bool forbidden[9][9];
bool used[9];
long long answer = 0;

// pos 为当前要填的位置（从 0 开始），prev 为上一位同学编号，首位置用 0 表示无人。
void dfs(int pos, int prev) {
    if (pos == n) {
        ++answer;  // 已得到一个合法排列
        return;
    }
    for (int person = 1; person <= n; ++person) {
        if (used[person]) {
            continue;
        }
        if (pos > 0 && forbidden[prev][person]) {
            continue;  // 与上一位是禁忌对，该分支不可行
        }
        used[person] = true;
        dfs(pos + 1, person);
        used[person] = false;  // 状态恢复：撤销入座，供下一位同学的兄弟分支使用
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cin >> n >> m;
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        forbidden[u][v] = true;
        forbidden[v][u] = true;  // 禁忌对无序
    }
    dfs(0, 0);
    cout << answer << "\n";
    return 0;
}
