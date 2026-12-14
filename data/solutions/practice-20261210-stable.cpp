#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long k;
    cin >> n >> k;
    vector<int> a(n);
    multiset<int> window;
    int l = 0, ans = 0;
    for (int r = 0; r < n; ++r) {
        cin >> a[r];
        window.insert(a[r]);
        while (1LL * *window.rbegin() - *window.begin() > k) {
            // 只删一个副本。
            window.erase(window.find(a[l]));
            ++l;
        }
        ans = max(ans, r - l + 1);
    }
    cout << ans << '\n';
}
