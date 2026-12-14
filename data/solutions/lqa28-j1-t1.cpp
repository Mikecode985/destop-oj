// 卷一 T1（原创·仿真，模拟赋分 10 分）：公交沿 n 个站点行驶，第 i 站先下 down_i 人再上 up_i 人，
// 求全程车上人数的峰值。到站先下后上；首站 down 为 0，末站 up 为 0。
// 参考解一次扫描 O(n)，人数用 long long 防止累计溢出。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    long long cur = 0;
    long long peak = 0;
    for (int i = 0; i < n; ++i) {
        long long down, up;
        cin >> down >> up;
        cur -= down;
        cur += up;
        if (cur > peak) {
            peak = cur;
        }
    }
    cout << peak << "\n";
    return 0;
}
