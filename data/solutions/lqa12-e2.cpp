// 例 12-2 自底向上递推爬楼梯（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n（1 <= n <= 10^5），每次跨 1 级或 2 级，输出走法数对 10^9+7 取模的结果。
// n<=20 时额外打印 dp 表便于逐格对照；下标从 0 开始，dp[0]=dp[1]=1 为起点边界。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 stdio 同步，n 最大 1e5 时读入更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;

    const long long MOD = 1000000007LL;
    vector<long long> dp(n + 1, 0);  // dp[i]：走到第 i 阶的走法数，下标从 0 开始
    dp[0] = 1;                       // 边界：站在第 0 阶，算 1 种
    if (n >= 1) dp[1] = 1;          // 边界：第 1 阶只能跨 1 步；n=0 时用 if 保护防越界

    for (int i = 2; i <= n; ++i) {
        dp[i] = (dp[i - 1] + dp[i - 2]) % MOD;  // 两个模过的数相加后立刻取模
    }

    if (n <= 20) {                   // 教学打印只在小样例开启，避免打印十万个数
        cout << "dp:";
        for (int i = 0; i <= n; ++i) cout << " " << dp[i];
        cout << "\n";
    }
    cout << dp[n] << "\n";
    return 0;
}
