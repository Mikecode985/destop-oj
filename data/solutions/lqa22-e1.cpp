// 例 22-1 小区服务区合并：并查集模板（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 个小区、m 条操作：op=1 合并两个小区所在服务区，op=2 查询两个小区是否同属一个服务区。
// find 带路径压缩，union 按集合大小把小树挂到大树根下。
#include <bits/stdc++.h>
using namespace std;

vector<int> parent;
vector<int> sz;

int findRoot(int x) {
    if (parent[x] == x) {
        return x;
    }
    return parent[x] = findRoot(parent[x]);  // 路径压缩：直接挂到根
}

void unite(int a, int b) {
    int ra = findRoot(a);
    int rb = findRoot(b);
    if (ra == rb) {
        return;  // 已在同一集合，不重复合并
    }
    if (sz[ra] < sz[rb]) {
        swap(ra, rb);  // 保证 ra 是较大集合的根
    }
    parent[rb] = ra;
    sz[ra] += sz[rb];
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    parent.assign(n + 1, 0);
    sz.assign(n + 1, 1);
    for (int i = 1; i <= n; ++i) {
        parent[i] = i;
    }

    while (m--) {
        int op, a, b;
        cin >> op >> a >> b;
        if (op == 1) {
            unite(a, b);
        } else {
            cout << (findRoot(a) == findRoot(b) ? "YES" : "NO") << "\n";
        }
    }
    return 0;
}
