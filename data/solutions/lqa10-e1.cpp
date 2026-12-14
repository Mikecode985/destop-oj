// 例 10-1 有序数组两数之和（原创）：升序数组上相向双指针，输出最小左下标对应的一对。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，输入最多 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, target;
    cin >> n >> target;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    int left = 0;
    int right = n - 1;
    while (left < right) {
        int sum = a[left] + a[right];
        if (sum == target) {
            cout << left << " " << right << "\n";  // 首次命中即左下标最小的一组
            return 0;
        }
        if (sum < target) {
            ++left;  // 和偏小，左指针右移增大和
        } else {
            --right;  // 和偏大，右指针左移减小和
        }
    }
    cout << "-1 -1\n";  // 不存在这样的两个不同位置
    return 0;
}
