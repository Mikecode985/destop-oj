// 例 20-4 夜市糖果合并（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 堆糖果排成一条直线，第 i 堆重量 w[i]；每次合并相邻两堆，代价为两堆重量之和，
// 合并后新堆重量为两者之和。求把所有堆合成一堆的最小总代价。
// 区间 DP：f[i][j] 表示合并第 i 到第 j 堆的最小代价；
// 枚举最后一次合并的断点 k，f[i][j]=min(f[i][k]+f[k+1][j])+区间重量和。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> pre(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long w;
        cin >> w;
        pre[i] = pre[i - 1] + w;  // 前缀和，区间重量和 = pre[j]-pre[i-1]
    }

    const long long INF = (1LL << 60);
    vector<vector<long long>> f(n + 1, vector<long long>(n + 1, 0));
    for (int len = 2; len <= n; ++len) {
        for (int i = 1; i + len - 1 <= n; ++i) {
            int j = i + len - 1;
            f[i][j] = INF;
            for (int k = i; k < j; ++k) {
                long long cost = f[i][k] + f[k + 1][j] + (pre[j] - pre[i - 1]);
                f[i][j] = min(f[i][j], cost);
            }
        }
    }

    cout << f[1][n] << "\n";
    return 0;
}
