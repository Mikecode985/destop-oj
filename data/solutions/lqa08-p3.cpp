#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long m;
    cin >> n >> m;
    vector<long long> height(n);
    long long maxHeight = 0;
    for (long long &x : height) {
        cin >> x;
        maxHeight = max(maxHeight, x);
    }

    auto wood = [&](long long h) -> long long {
        long long total = 0;
        for (long long x : height) {
            if (x > h) total += x - h;
        }
        return total;
    };

    long long left = 0, right = maxHeight;
    while (left < right) {
        long long mid = left + (right - left + 1) / 2;  // 上取整
        if (wood(mid) >= m) {
            left = mid;
        } else {
            right = mid - 1;
        }
    }

    cout << left << "\n";
    return 0;
}
