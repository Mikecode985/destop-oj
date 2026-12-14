#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, x;
    cin >> n >> x;
    set<int> s{x};
    for (int i = 1; i < n; ++i) {
        cin >> x;
        auto it = s.lower_bound(x);
        int ans = INT_MAX;
        if (it != s.end()) ans = min(ans, *it - x);
        if (it != s.begin()) ans = min(ans, x - *prev(it));
        cout << ans << (i + 1 == n ? '\n' : ' ');
        s.insert(x); // 查询完成后才加入当前值
    }
}
