#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long BASE = 100000000LL;
    long long n = 0;
    while ((n + 1) * (n + 1) <= BASE) ++n;
    cout << n << "\n";  // 10000：10000^2=1e8，10001^2=100020001 已超
    return 0;
}
