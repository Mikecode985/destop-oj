// 练 27-2 P2249【深基13.例1】查找（外部洛谷模板题，非蓝桥杯真题）。
// 序列单调不减，每次询问输出该数第一次出现的 1 基编号，不存在输出 -1。
// 对拍时可用从头线性查找当暴力裁判，二分当待验正解。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];

    for (int j = 0; j < m; ++j) {
        if (j > 0) cout << " ";
        long long q;
        cin >> q;
        auto it = lower_bound(a.begin(), a.end(), q);
        if (it != a.end() && *it == q) {
            cout << (it - a.begin() + 1);
        } else {
            cout << -1;
        }
    }
    cout << "\n";
    return 0;
}
