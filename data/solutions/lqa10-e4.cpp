// 例 10-4 三数之和与去重（原创）：排序后固定一个数，相向双指针，相同值组合只计一次。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 至多 4000
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    long long target;
    cin >> n >> target;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    sort(a.begin(), a.end());
    long long answer = 0;
    for (int i = 0; i + 2 < n; ++i) {
        if (i > 0 && a[i] == a[i - 1]) continue;  // 固定值重复，跳过避免重复三元组
        int left = i + 1;
        int right = n - 1;
        while (left < right) {
            long long sum = a[i] + a[left] + a[right];
            if (sum == target) {
                ++answer;
                while (left < right && a[left] == a[left + 1]) ++left;   // 跳过左侧重复值
                while (left < right && a[right] == a[right - 1]) --right; // 跳过右侧重复值
                ++left;
                --right;
            } else if (sum < target) {
                ++left;
            } else {
                --right;
            }
        }
    }
    cout << answer << "\n";
    return 0;
}
