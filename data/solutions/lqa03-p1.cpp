// 练 3-1《格点整除计数》（原创·仿真题）：固定 x，统计 y 中 x 的倍数个数 floor(m/x)。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    long long n, m;
    cin >> n >> m;
    long long answer = 0;
    for (long long x = 1; x <= n; ++x) {
        answer += m / x;  // 1..m 中 x 的倍数有 floor(m/x) 个
    }
    cout << answer << "\n";
    return 0;
}
