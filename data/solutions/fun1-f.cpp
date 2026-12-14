#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<ll, 3>> v(n);  // a, b, c
    for (auto &x : v) cin >> x[0] >> x[1] >> x[2];
    // Johnson 排序：令 A=a+c, B=b+c
    // A<=B 的订单放前组按 A 升序；A>B 的放后组按 B 降序
    vector<int> front, back;
    for (int i = 0; i < n; i++)
        (v[i][0] <= v[i][1] ? front : back).push_back(i);
    sort(front.begin(), front.end(), [&](int i, int j) {
        return v[i][0] + v[i][2] < v[j][0] + v[j][2];
    });
    sort(back.begin(), back.end(), [&](int i, int j) {
        return v[i][1] + v[i][2] > v[j][1] + v[j][2];
    });
    ll ta = 0, tb = 0;
    auto go = [&](int i) {
        ta += v[i][0];
        tb = max(tb, ta + v[i][2]) + v[i][1];
    };
    for (int i : front) go(i);
    for (int i : back) go(i);
    cout << tb << '\n';
    return 0;
}
