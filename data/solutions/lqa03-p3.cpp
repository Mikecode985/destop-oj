// 练 3-3 P1219 八皇后：递归排列枚举 + 列/两条对角线剪枝，输出前 3 解与总数。
#include <bits/stdc++.h>
using namespace std;
int n;
vector<int> perm;
vector<bool> usedCol;
vector<bool> usedDiag1;  // 行号 + 列号相同的主对角线
vector<bool> usedDiag2;  // 行号 - 列号相同的副对角线
int total = 0;

void dfs(int row) {
    if (row == n) {
        ++total;
        if (total <= 3) {
            for (int col = 0; col < n; ++col) {
                if (col > 0) cout << " ";
                cout << perm[col] + 1;  // 内部 0 起，输出还原成题面的 1 起列号
            }
            cout << "\n";
        }
        return;
    }
    for (int col = 0; col < n; ++col) {
        int diag1 = row + col;
        int diag2 = row - col + n - 1;
        if (usedCol[col] || usedDiag1[diag1] || usedDiag2[diag2]) continue;  // 冲突分支直接剪掉
        usedCol[col] = true;
        usedDiag1[diag1] = true;
        usedDiag2[diag2] = true;
        perm[row] = col;
        dfs(row + 1);
        usedCol[col] = false;
        usedDiag1[diag1] = false;
        usedDiag2[diag2] = false;
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    cin >> n;
    perm.assign(n, 0);
    usedCol.assign(n, false);
    usedDiag1.assign(2 * n, false);
    usedDiag2.assign(2 * n, false);
    dfs(0);
    cout << total << "\n";
    return 0;
}
