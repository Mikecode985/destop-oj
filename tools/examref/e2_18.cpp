// lqexam2-18 和不小于目标的最短连续子数组
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long S;
    cin >> n >> S;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    int best = INT_MAX, l = 0;
    long long sum = 0;
    for (int r = 0; r < n; ++r) {
        sum += a[r];
        while (sum - a[l] >= S) { sum -= a[l]; ++l; }  // 能缩就缩
        if (sum >= S) best = min(best, r - l + 1);
    }
    cout << (best == INT_MAX ? -1 : best) << "\n";
    return 0;
}
