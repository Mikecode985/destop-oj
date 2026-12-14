// lqexam3-18 顺序货物的最小载重上限
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    long long lo = 0, hi = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        lo = max(lo, a[i]);
        hi += a[i];
    }
    auto need = [&](long long cap) {
        long long used = 1, cur = 0;
        for (int i = 0; i < n; ++i) {
            if (cur + a[i] > cap) { ++used; cur = a[i]; }
            else cur += a[i];
        }
        return used;
    };
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (need(mid) <= k) hi = mid; else lo = mid + 1;
    }
    cout << lo << "\n";
    return 0;
}
