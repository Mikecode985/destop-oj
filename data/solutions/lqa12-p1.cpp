// 练 12-1 记忆化爬楼梯（原创·仿真练习，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n（1 <= n <= 40），每次跨 1 级或 2 级，输出走法总数；用 memo 缓存每个下标。
// 下标约定：台阶编号从 0 开始，memo[0] 是地面起点，-1 表示该状态尚未计算。
#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> memo;  // memo[x]：到第 x 阶的走法数，-1 表示还没算过

long long ways(int x) {
    if (memo[x] != -1) return memo[x];    // 先查缓存：算过就直接返回，绝不再递归第二遍
    if (x == 0) return memo[x] = 1;       // 第 0 阶：原地不动，1 种
    if (x == 1) return memo[x] = 1;       // 第 1 阶：只能跨 1 步，1 种
    memo[x] = ways(x - 1) + ways(x - 2);  // 收尾跨 1 级来自 x-1、跨 2 级来自 x-2
    return memo[x];
}

int main() {
    ios::sync_with_stdio(false);  // 关闭 C++ 流与 C 标准库的同步，读入一个 n 更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n;
    memo.assign(n + 1, -1);       // 开 n+1 个格子，全部初始化为「未计算」
    cout << ways(n) << "\n";      // 每个下标最多真正计算一次，n=40 输出 165580141
    return 0;
}

/*
// 教学存证段（不参与编译）：同时统计函数调用次数 invokes 与真正计算的状态数 misses。
// n=40 时 invokes=79、misses=41，其余调用都在缓存命中后直接返回。
long long invokes = 0;
long long misses = 0;

long long waysCount(int x) {
    ++invokes;                          // 每进一次函数就记一次，命中缓存也算调用
    if (memo[x] != -1) return memo[x];  // 算过：直接拿缓存，不再递归
    ++misses;                           // 走到这里说明这个状态第一次被计算
    if (x == 0 || x == 1) return memo[x] = 1;
    memo[x] = waysCount(x - 1) + waysCount(x - 2);
    return memo[x];
}
*/
