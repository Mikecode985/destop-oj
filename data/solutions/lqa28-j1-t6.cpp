// 卷一 T6（原创·仿真，模拟赋分 20 分）：n 件商品价格均为正整数，统计满足 i<j 且两件总价
// 不超过预算 S 的无序数对个数。排序后双指针：a[l]+a[r]<=S 时，固定 l，l+1..r 都可行，
// 贡献 r-l 个，再右移 l；否则右移 r 缩小和。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    long long S;
    cin >> n >> S;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    sort(a.begin(), a.end());
    long long answer = 0;
    int left = 0;
    int right = n - 1;
    while (left < right) {
        if (a[left] + a[right] <= S) {
            answer += (right - left);
            ++left;
        } else {
            --right;
        }
    }
    cout << answer << "\n";
    return 0;
}
