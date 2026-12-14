// 例 12-1 数台阶的朴素递归（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n（1 <= n <= 40），每次跨 1 级或 2 级，输出从地面走到第 n 级的走法数。
// 本题故意用最直接的朴素递归，不做记忆化，用来观察同一个子问题被重复计算。
// 下标约定：台阶编号从 0 开始，第 0 级是地面起点，ways(0)=1。
#include <bits/stdc++.h>
using namespace std;

// ways(x)：走到第 x 级台阶的走法数；收尾一步跨 1 级来自 x-1，跨 2 级来自 x-2
long long ways(int x) {
    if (x == 0) return 1;   // 第 0 级：原地不动，1 种
    if (x == 1) return 1;   // 第 1 级：只能跨 1 步，1 种
    return ways(x - 1) + ways(x - 2);  // 两类收尾走法互不重叠，直接相加
}

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，读单个 n 也更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;                    // 输入台阶总数，例如 6
    cout << ways(n) << "\n";     // 朴素递归直接算到底，n=6 时输出 13
    return 0;
}

/*
// 教学存证段（不参与编译）：给递归加全局计数器，量出重复调用的规模。
// 把下面的 waysCount 与 main 中的调用替换即可复现；n=40 时 calls=331160281。
long long callCnt = 0;

long long waysCount(int x) {
    ++callCnt;                          // 本次调用本身也算一次，包括边界调用
    if (x <= 1) return 1;
    return waysCount(x - 1) + waysCount(x - 2);
}

// main 中：long long ans = waysCount(n);
//          cout << ans << "\n" << callCnt << "\n";
// 调用次数满足 T(n)=T(n-1)+T(n-2)+1，边界 T(0)=T(1)=1，解得 T(n)=2*ways(n)-1。
*/
