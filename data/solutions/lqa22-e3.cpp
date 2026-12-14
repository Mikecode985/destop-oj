// 例 22-3 推导部分和（第 13 届（2022）蓝桥杯软件赛 C/C++ 大学 A 组 试题 J，25 分，真题）
// 前缀和势函数 P[i]=A1+...+Ai，约束 P[r]-P[l-1]=S；带权并查集维护 P[x]-P[根]。
// 数据保证没有矛盾；查询两端不在同一集合时区间和无法确定，输出 UNKNOWN。
#include <bits/stdc++.h>
using namespace std;

vector<int> parent;
vector<int> sz;
vector<long long> diff;  // diff[x] = P[x] - P[parent[x]]，find 后为 P[x] - P[根]

int findRoot(int x) {
    if (parent[x] == x) {
        return x;
    }
    int p = parent[x];
    int root = findRoot(p);
    diff[x] += diff[p];  // 旧 diff[x]=P[x]-P[p]，find(p) 后 diff[p]=P[p]-P[根]
    parent[x] = root;
    return root;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, q;
    cin >> n >> m >> q;
    parent.assign(n + 1, 0);
    sz.assign(n + 1, 1);
    diff.assign(n + 1, 0);
    for (int i = 0; i <= n; ++i) {
        parent[i] = i;  // 前缀下标为 0..n
    }

    for (int i = 0; i < m; ++i) {
        int l, r;
        long long s;
        cin >> l >> r >> s;
        int a = l - 1;
        int b = r;
        int ra = findRoot(a);
        int rb = findRoot(b);
        if (ra == rb) {
            continue;  // 数据保证无矛盾，同根只需跳过
        }
        if (sz[ra] < sz[rb]) {
            // 把 ra 挂到 rb 下：diff[ra] = P[ra] - P[rb]
            parent[ra] = rb;
            diff[ra] = diff[b] - diff[a] - s;
            sz[rb] += sz[ra];
        } else {
            // 把 rb 挂到 ra 下：diff[rb] = P[rb] - P[ra]
            parent[rb] = ra;
            diff[rb] = s - diff[b] + diff[a];
            sz[ra] += sz[rb];
        }
    }

    while (q--) {
        int l, r;
        cin >> l >> r;
        int a = l - 1;
        int b = r;
        int ra = findRoot(a);
        int rb = findRoot(b);
        if (ra != rb) {
            cout << "UNKNOWN\n";
        } else {
            cout << diff[b] - diff[a] << "\n";
        }
    }
    return 0;
}
