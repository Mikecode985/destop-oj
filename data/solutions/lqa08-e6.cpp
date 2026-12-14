#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long x;
    cin >> n >> x;
    vector<long long> h(n + 1, 0);  // h[1..n-1] 为石头高度，h[n]=0 为右岸
    for (int i = 1; i < n; ++i) cin >> h[i];

    long long need = 2 * x;

    auto ok = [&](int y) -> bool {
        long long sum = 0;
        for (int j = 1; j <= y; ++j) sum += h[j];  // 初始窗口 H[1..y]
        for (int i = 1; i <= n - y; ++i) {
            if (sum < need) return false;
            if (i + y <= n - 1) {
                sum -= h[i];        // 滑出左端
                sum += h[i + y];    // 滑入右端
            }
        }
        return true;
    };

    int left = 1, right = n;
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (ok(mid)) {
            right = mid;
        } else {
            left = mid + 1;
        }
    }

    cout << left << "\n";
    return 0;
}
