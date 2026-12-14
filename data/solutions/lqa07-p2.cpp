#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);   // 关闭 cin 与 stdio 同步，百万级输入必备
    cin.tie(nullptr);              // 解除 cin 与 cout 绑定

    int n;
    cin >> n;
    long long cnt[5] = {0, 0, 0, 0, 0};
    for (int i = 0; i < n; ++i) {
        int score;
        cin >> score;
        if (score < 60) ++cnt[0];
        else if (score < 70) ++cnt[1];
        else if (score < 80) ++cnt[2];
        else if (score < 90) ++cnt[3];
        else ++cnt[4];
    }
    for (int k = 0; k < 5; ++k) cout << cnt[k] << "\n";
    return 0;
}
