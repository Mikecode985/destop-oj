#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long k, prefix = 0, ans = 0;
    cin >> n >> k;
    unordered_map<long long, long long> freq;
    freq.reserve(2 * n + 1);
    freq[0] = 1; // 第 1 天之前的空前缀
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        prefix += x;
        auto it = freq.find(prefix - k);
        if (it != freq.end()) ans += it->second;
        ++freq[prefix];
    }
    cout << ans << '\n';
}
