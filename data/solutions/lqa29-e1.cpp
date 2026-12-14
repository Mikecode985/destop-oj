// 例 29-1（原创·仿真题）：七天默写计划核算。
// 读入天数 n 与每天默写模板数 t_i，输出累计默写次数，以及达到“每天至少 3 个”的达标天数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    long long total = 0;
    int goodDays = 0;
    for (int i = 0; i < n; ++i) {
        int t;
        cin >> t;
        total += t;
        if (t >= 3) {
            ++goodDays;
        }
    }
    cout << total << "\n";
    cout << goodDays << "\n";
    return 0;
}
