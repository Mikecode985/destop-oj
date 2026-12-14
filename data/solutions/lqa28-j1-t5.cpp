// 卷一 T5（原创·仿真，模拟赋分 20 分）：给定 n 个整数（可正可负），求连续非空子段的最大和。
// Kadane 扫描：cur 表示以当前位置结尾的最大子段和，ans 记录全局最大值；子段至少选一个元素。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    long long cur = 0;
    long long ans = LLONG_MIN;
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        if (i == 0) {
            cur = x;
        } else {
            cur = max(x, cur + x);
        }
        ans = max(ans, cur);
    }
    cout << ans << "\n";
    return 0;
}
