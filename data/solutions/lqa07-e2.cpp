#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);   // 关闭 cin 与 stdio 同步
    cin.tie(nullptr);              // 解除 cin 与 cout 绑定

    int n;
    cin >> n;
    vector<int> cnt(n, 0);
    for (int i = 0; i < n; ++i) {
        int id;
        cin >> id;
        ++cnt[id];
    }
    for (int id = 0; id < n; ++id) {
        if (cnt[id] > 0) cout << id << " " << cnt[id] << "\n";
    }
    return 0;
}
