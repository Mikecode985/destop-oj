#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关同步：避免 cin/cout 与 C 的 stdio 抢锁
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 缓冲
    int n;
    cin >> n;
    int t[1005], id[1005];  // 接水时间与原始编号，n<=1000
    for (int i = 0; i < n; ++i) {
        cin >> t[i];
        id[i] = i + 1;
    }
    // 选择排序：接水时间升序，相同按编号升序；n<=1000，O(n^2) 足够
    for (int i = 0; i < n - 1; ++i) {
        int best = i;
        for (int j = i + 1; j < n; ++j)
            if (t[j] < t[best] || (t[j] == t[best] && id[j] < id[best])) best = j;
        if (best != i) {
            int tmpT = t[i]; t[i] = t[best]; t[best] = tmpT;
            int tmpId = id[i]; id[i] = id[best]; id[best] = tmpId;
        }
    }
    for (int i = 0; i < n; ++i) {
        if (i > 0) cout << ' ';
        cout << id[i];
    }
    cout << "\n";
    long long waitSum = 0, previous = 0;
    for (int i = 0; i < n; ++i) {
        waitSum += previous;  // 第 i 个人等待前面所有人的接水时间之和
        previous += t[i];
    }
    cout << fixed << setprecision(2) << static_cast<double>(waitSum) / n << "\n";
    return 0;
}
