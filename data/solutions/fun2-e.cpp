#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
vector<ll> A, B;

ll fdiv(ll u, ll v) {  // 向下取整除法，v > 0
    ll q = u / v;
    if (u % v && u < 0) q--;
    return q;
}

bool check(ll X) {
    vector<ll> pre, suf;
    for (int i = 0; i < n; i++) {
        ll a = A[i], b = B[i];
        if (b > 0) {
            ll r = fdiv(X - a, b);      // j <= floor((X-a)/b)
            if (r < 1) return false;
            pre.push_back(min<ll>(r, n));
        } else if (b < 0) {
            ll l = -fdiv(X - a, -b);    // j >= ceil((a-X)/(-b))
            if (l > n) return false;
            suf.push_back(max<ll>(l, 1));
        } else {
            if (a > X) return false;
            pre.push_back(n);
        }
    }
    // 前缀任务按截止日升序放最前面的天；后缀任务按最早日降序放最后面的天
    sort(pre.begin(), pre.end());
    for (int i = 0; i < (int)pre.size(); i++)
        if (pre[i] < i + 1) return false;
    sort(suf.rbegin(), suf.rend());
    for (int i = 0; i < (int)suf.size(); i++)
        if (suf[i] > n - i) return false;
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    A.resize(n);
    B.resize(n);
    for (int i = 0; i < n; i++) cin >> A[i] >> B[i];
    // |a + j*b| <= 1e9 + 2e5*1e9 ≈ 2.00001e14，±3e14 足够
    ll lo = -300000000000000LL, hi = 300000000000000LL;
    while (lo < hi) {
        ll mid = lo + (hi - lo) / 2;
        if (check(mid)) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << '\n';
    return 0;
}
