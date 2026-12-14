#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    long long h = -1;
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        long long id, hi;
        string s;
        cin >> id >> hi >> s;
        if (hi != h) { h = hi; cnt = 0; }  // 新的一小时，计数清零
        const char *resp = "none";
        if (s == "laizhiniukeniang") {     // 完全相等才计数，区分大小写
            cnt++;
            if (cnt <= 3) resp = "photo";
            else if (cnt == 4) resp = "meiyoula";
        }
        cout << id << ' ' << resp << '\n';
    }
    return 0;
}
