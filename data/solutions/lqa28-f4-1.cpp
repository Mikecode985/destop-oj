// 卷四填空 28-4-1（原创·仿真，5 分）：有根树的叶子节点个数。7 个节点，父到子关系为
// 2、3 的父亲是 1；4、5 的父亲是 2；6、7 的父亲是 3。没有孩子的节点即叶子。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int n = 7;
    vector<vector<int>> children(n + 1);
    int parent[8] = {0, 0, 1, 1, 2, 2, 3, 3};
    for (int i = 2; i <= n; ++i) {
        children[parent[i]].push_back(i);
    }
    int leaves = 0;
    for (int u = 1; u <= n; ++u) {
        if (children[u].empty()) {
            ++leaves;
        }
    }
    cout << leaves << "\n";
    return 0;
}
