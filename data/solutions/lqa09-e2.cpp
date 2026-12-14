// 例 9-2 统计子矩阵（P8783，第 13 届 B 组 F）：固定上下行，列和上双指针。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，矩阵最多 500×500
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    long long k;
    cin >> n >> m >> k;
    vector<vector<long long>> a(n + 1, vector<long long>(m + 1, 0));
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) cin >> a[i][j];
    }
    long long answer = 0;
    for (int top = 1; top <= n; ++top) {
        vector<long long> col(m + 1, 0);  // 固定 top 后，逐行累加得到每列和
        for (int bottom = top; bottom <= n; ++bottom) {
            for (int j = 1; j <= m; ++j) col[j] += a[bottom][j];
            long long windowSum = 0;
            int left = 1;
            for (int right = 1; right <= m; ++right) {
                windowSum += col[right];
                while (windowSum > k) {  // 元素非负，左指针右移直到窗口和不超过 K
                    windowSum -= col[left];
                    ++left;
                }
                answer += right - left + 1;  // 以 right 为右端点的合法连续列区间数
            }
        }
    }
    cout << answer << "\n";
    return 0;
}
