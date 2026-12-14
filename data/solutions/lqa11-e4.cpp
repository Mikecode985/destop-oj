// 例 11-4 训练士兵（第 15 届 2024 省赛 C/C++ 大学 A 组 C 题，10 分）
// 按训练次数分层：每多一次组团训练，替所有仍需训练的士兵各省一次单兵费用。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n;
    long long S;
    cin >> n >> S;
    vector<long long> p(n), c(n);
    long long maxC = 0;
    long long active = 0;  // 当前层仍需训练的士兵单兵费用之和
    for (int i = 0; i < n; ++i) {
        cin >> p[i] >> c[i];
        maxC = max(maxC, c[i]);
        active += p[i];
    }
    vector<long long> drop(maxC + 2, 0);  // drop[t]：训练次数恰为 t 的士兵费用和
    for (int i = 0; i < n; ++i) {
        drop[c[i]] += p[i];
    }
    long long group = 0;  // 购买的组团训练次数
    for (long long t = 1; t <= maxC; ++t) {
        if (active > S) {
            group = t;  // 这一层组团比单兵便宜，买下第 t 次组团训练
        }
        active -= drop[t];  // 训练次数为 t 的士兵本层后不再需要训练
    }
    long long answer = group * S;
    for (int i = 0; i < n; ++i) {
        answer += p[i] * max(0LL, c[i] - group);  // 组团覆盖后剩余的单兵训练
    }
    cout << answer << "\n";
    return 0;
}
