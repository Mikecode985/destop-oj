// 练 12-2 二分优化最长上升子序列（原创·仿真练习，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n 与 n 个整数，用 tails 加 lower_bound 求最长严格上升子序列长度，复杂度 O(n log n)。
// tails[k] 表示长度为 k+1 的上升子序列末尾元素的最小值；下标从 0 开始。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭流同步，n 可达 1e5，批量读入序列更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];

    vector<int> tails;            // 始终保持有序，末尾越小后面的数越容易接上
    for (int x : a) {
        auto it = lower_bound(tails.begin(), tails.end(), x);  // 第一个 >= x 的位置
        if (it == tails.end()) {
            tails.push_back(x);   // x 比所有末尾都大，最长长度加 1
        } else {
            *it = x;              // 替换成更小的末尾，给后续元素留空间
        }
    }

    if (n <= 20) {                // 教学打印只在小样例开启，避免大数据时打印上万个元素
        cout << "tails:";
        for (int x : tails) cout << " " << x;
        cout << "\n";
    }
    cout << tails.size() << "\n"; // tails 的长度就是 LIS 长度
    return 0;
}
