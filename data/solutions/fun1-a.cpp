#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        long long n, m, k;
        cin >> n >> m >> k;
        // 无论从哪条广告开始看，k 分钟内覆盖的播放次数都是 ceil(k/m)
        // 广告只有 n 种，取最小值即可
        cout << min(n, (k + m - 1) / m) << '\n';
    }
    return 0;
}
