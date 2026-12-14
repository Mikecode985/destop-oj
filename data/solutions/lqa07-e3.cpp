#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);   // 关闭 cin 与 stdio 同步
    cin.tie(nullptr);              // 解除 cin 与 cout 绑定

    int T;
    cin >> T;
    const long long BASE = 100000000LL;
    while (T--) {
        long long n;
        int op;
        cin >> n >> op;
        long long ops = 0;
        if (op == 1) {
            ops = n;
        } else if (op == 2) {
            long long k = 0;
            for (long long x = n; x > 1; x >>= 1) ++k;  // floor(log2 n)
            if ((1LL << k) < n) ++k;                     // 非 2 的幂则上取整
            ops = n * k;
        } else {
            ops = n * n;
        }
        cout << ops << " " << (ops <= BASE ? "YES" : "NO") << "\n";
    }
    return 0;
}
