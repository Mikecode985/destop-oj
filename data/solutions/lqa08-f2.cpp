#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int len = 100000, cnt = 0;
    while (len > 1) {
        len = (len + 1) / 2;
        ++cnt;
    }
    cout << cnt << "\n";  // 17
    return 0;
}
