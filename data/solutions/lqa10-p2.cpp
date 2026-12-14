// 练 10-2 逛画展（洛谷 P1638，USACO 外部题，非蓝桥真题）：变长窗口 + 频次计数，最短覆盖，并列取 x 最小。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 1e6
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    cin >> n >> m;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    vector<int> cnt(m + 1, 0);
    int formed = 0;
    int left = 0;
    int bestLen = n + 1;
    int bestLeft = 0;
    for (int right = 0; right < n; ++right) {
        if (cnt[a[right]] == 0) ++formed;
        ++cnt[a[right]];
        while (formed == m) {
            int len = right - left + 1;
            if (len < bestLen || (len == bestLen && left < bestLeft)) {
                bestLen = len;
                bestLeft = left;
            }
            --cnt[a[left]];
            if (cnt[a[left]] == 0) --formed;
            ++left;
        }
    }
    cout << bestLeft + 1 << " " << bestLeft + bestLen << "\n";  // 题面 x,y 从 1 开始
    return 0;
}
