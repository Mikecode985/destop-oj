// 练 29-1：洛谷 P3367【模板】并查集（外部洛谷模板题，非蓝桥杯真题）。
// op=1 合并 x、y 所在集合；op=2 查询 x、y 是否同集合，输出 Y 或 N。
// 与附录 A.3 同一套按秩（按集合大小 sz）合并与路径压缩写法。
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 10005;
int parentNode[MAXN];
int setSize[MAXN];

int findRoot(int x) {
    if (parentNode[x] == x) {
        return x;
    }
    return parentNode[x] = findRoot(parentNode[x]);
}

void unite(int a, int b) {
    a = findRoot(a);
    b = findRoot(b);
    if (a == b) {
        return;
    }
    if (setSize[a] < setSize[b]) {
        swap(a, b);
    }
    parentNode[b] = a;
    setSize[a] += setSize[b];
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; ++i) {
        parentNode[i] = i;
        setSize[i] = 1;
    }
    while (m--) {
        int op, x, y;
        cin >> op >> x >> y;
        if (op == 1) {
            unite(x, y);
        } else {
            cout << (findRoot(x) == findRoot(y) ? "Y" : "N") << "\n";
        }
    }
    return 0;
}
