#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long penalty, gain;
    cin >> n >> penalty >> gain;
    long long skip = 0, take = gain;
    for (int i = 1; i < n; ++i) {
        cin >> gain;
        long long nextSkip = max(skip, take);
        long long nextTake = gain + max(skip, take - penalty);
        skip = nextSkip;
        take = nextTake;
    }
    cout << max(skip, take) << '\n';
    return 0;
}
