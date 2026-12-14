#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long k;
    cin >> n >> k;
    vector<long long> wood(n);
    long long maxLen = 0;
    for (long long &x : wood) {
        cin >> x;
        maxLen = max(maxLen, x);
    }

    auto check = [&](long long L) -> bool {
        long long cuts = 0;
        for (long long x : wood) {
            cuts += (x + L - 1) / L - 1;  // ceil(x/L) - 1
            if (cuts > k) return false;
        }
        return true;
    };

    long long left = 1, right = maxLen;
    while (left < right) {
        long long mid = left + (right - left) / 2;
        if (check(mid)) {
            right = mid;
        } else {
            left = mid + 1;
        }
    }

    cout << left << "\n";
    return 0;
}
