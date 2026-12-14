// lqexam1-19 两数和配对计数
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long S;
    cin >> n >> S;
    unordered_map<long long, long long> cnt;
    cnt.reserve(static_cast<size_t>(n) * 2 + 1);
    long long ans = 0;
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        auto it = cnt.find(S - x);
        if (it != cnt.end()) ans += it->second;
        ++cnt[x];
    }
    cout << ans << "\n";
    return 0;
}
