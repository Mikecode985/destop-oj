// 例 21-1 子树的大小（第 14 届（2023）蓝桥杯软件赛 C/C++ 大学 C 组 试题 J，真题）
// 完全 m 叉树按“从根到叶、从左到右”层序编号，T 组询问 (n,m,k)，求 k 号结点子树的结点数。
// 这棵树没有边输入，编号本身就隐含父子关系：当前相对层首结点为 start、满块有 cnt 个，
// 逐层把不超过 n 的结点数累加即可；n、m 可达 1e9，编号与计数都用 long long。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int T;
    cin >> T;
    while (T--) {
        long long n, m, k;
        cin >> n >> m >> k;

        long long ans = 0;
        long long start = k;  // 当前相对层的第一个结点编号
        long long cnt = 1;    // 当前相对层在满 m 叉树中的结点数 m^r
        while (start <= n) {
            ans += min(cnt, n - start + 1);
            start = m * (start - 1) + 2;  // 下一层首结点：当前层首结点的第一个孩子
            cnt *= m;
        }
        cout << ans << "\n";
    }
    return 0;
}
