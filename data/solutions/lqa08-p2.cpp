#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long c;
    cin >> n >> c;
    vector<long long> a(n);
    for (long long &x : a) cin >> x;
    sort(a.begin(), a.end());

    long long answer = 0;
    for (int i = 0; i < n; ++i) {
        long long target = a[i] + c;
        auto lo = lower_bound(a.begin(), a.end(), target);
        auto hi = upper_bound(a.begin(), a.end(), target);
        answer += hi - lo;
    }

    cout << answer << "\n";
    return 0;
}
