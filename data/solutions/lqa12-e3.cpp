// 例 12-3 最长上升子序列 O(n^2)（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n 与 n 个整数，求最长严格上升子序列长度；相等元素不能相邻选取。
// 下标从 0 开始，dp[i] 表示以 a[i] 结尾的最长上升子序列长度，初值 1。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 stdio 同步，读入 n 个整数时减少开销
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];

    vector<int> dp(n, 1);         // 只包含 a[i] 自己时长度至少为 1
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < i; ++j) {
            if (a[j] < a[i]) {    // 严格上升：a[i] 能接在 a[j] 后面
                dp[i] = max(dp[i], dp[j] + 1);
            }
        }
    }

    int ans = 0;                 // 子序列可在任意位置结尾，答案是整张 dp 表的最大值
    for (int i = 0; i < n; ++i) ans = max(ans, dp[i]);

    if (n <= 20) {               // 教学打印只在小样例开启，避免 n=1000 时打印上千个数
        cout << "dp:";
        for (int i = 0; i < n; ++i) cout << " " << dp[i];
        cout << "\n";
    }
    cout << ans << "\n";
    return 0;
}
