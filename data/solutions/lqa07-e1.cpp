#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);   // 关闭 cin 与 stdio 同步
    cin.tie(nullptr);              // 解除 cin 与 cout 绑定

    long long n, q;
    cin >> n >> q;
    long long ops = n * q;
    cout << ops << "\n";
    cout << (ops <= 100000000LL ? "YES" : "NO") << "\n";
    return 0;
}
