// 例 21-4 左孩子右兄弟（第 12 届（2021）蓝桥杯软件赛 C/C++ 大学 A 组 试题 H，20 分，真题）
// 多叉树用“左孩子右兄弟”转成二叉树：每个节点可选任意孩子作左孩子，其余孩子按任意顺序串成右兄弟链。
// 孩子无序，可把“子树最高”的孩子放到兄弟链最后以吃到最多右兄弟边，故 dp[u]=孩子数+max(dp[孩子])。
// 题目保证父节点编号小于子节点，直接从 n 倒序递推即可，不必再写 DFS。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; ++i) {
        int parent;
        cin >> parent;
        children[parent].push_back(i);
    }

    vector<int> dp(n + 1, 0);
    for (int u = n; u >= 1; --u) {
        int bestChild = 0;
        for (int v : children[u]) {
            bestChild = max(bestChild, dp[v]);
        }
        if (!children[u].empty()) {
            dp[u] = static_cast<int>(children[u].size()) + bestChild;
        }
    }

    cout << dp[1] << "\n";
    return 0;
}
