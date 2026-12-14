// 练 9-2 选数异或（P8773，第 13 届 A 组 D）：最近配对位置 + 前缀最大值。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n、m 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m, x;
    cin >> n >> m >> x;
    vector<int> last(1 << 20, 0);  // 数值与 x 均小于 2^20
    vector<int> prefixMax(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        int a;
        cin >> a;
        int partner = a ^ x;
        int pos = last[partner];  // 与 a 异或为 x 的最近位置
        prefixMax[i] = max(prefixMax[i - 1], pos);
        last[a] = i;
    }
    while (m--) {
        int l, r;
        cin >> l >> r;
        cout << (prefixMax[r] >= l ? "yes" : "no") << "\n";
    }
    return 0;
}
