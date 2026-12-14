// 练 4-2《夜市流水的差分表》（原创·仿真题）：一阶差分恒定，外推第 m 天流水。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int n;
    long long m;
    cin >> n >> m;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    long long diff = a[1] - a[0];  // 一阶差分，题面保证相邻两天差恒定
    long long answer = a[0] + (m - 1) * diff;  // 从第 1 天到第 m 天共跨 m-1 个差分
    cout << answer << "\n";
    return 0;
}
