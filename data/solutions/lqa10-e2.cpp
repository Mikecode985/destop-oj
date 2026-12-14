// 例 10-2 定长客流窗口最大和（原创）：窗口长度固定 k，进加出减，全程 O(n)。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    long long windowSum = 0;
    for (int i = 0; i < k; ++i) windowSum += a[i];  // 第一个长度为 k 的窗口
    long long best = windowSum;
    for (int right = k; right < n; ++right) {
        windowSum += a[right];        // 加入新右格
        windowSum -= a[right - k];    // 减去离开的旧左格
        best = max(best, windowSum);
    }
    cout << best << "\n";
    return 0;
}
