// 练 4-3《排班周期与打表》（原创·仿真题）：周期取模定位，统计前 m 天某班次出现次数。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，m 可达 1e9，不能逐天枚举
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int k, target;
    long long m;
    cin >> k >> target >> m;
    vector<int> pattern(k);
    int inCycle = 0;  // 一个完整周期内目标班次的次数
    for (int i = 0; i < k; ++i) {
        cin >> pattern[i];
        if (pattern[i] == target) ++inCycle;
    }
    long long full = m / k;       // 完整周期数
    long long rem = m % k;        // 余下的天数
    long long answer = full * inCycle;
    for (long long i = 0; i < rem; ++i) {
        if (pattern[static_cast<int>(i)] == target) ++answer;
    }
    cout << answer << "\n";
    return 0;
}
