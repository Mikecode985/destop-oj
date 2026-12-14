// 例 13-1 回文数组（第 15 届 2024 省赛 C/C++ 大学 C 组 E 题）
// 先求每对镜像位置的差值 d[i]=a[i]-a[n-1-i]；相邻两个左侧位置同号时，
// 相邻两数同时加减的操作可以共享，把共享量从后一个差值里扣掉。
// 本章数组下标一律 0 起；题面按 1 起描述，读入后用 0 起访问。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    int n;
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    int h = n / 2;  // 左半部分的对数（奇数长度时中间元素无需配对）
    vector<long long> d(h);
    for (int i = 0; i < h; ++i) {
        d[i] = a[i] - a[n - 1 - i];
    }
    long long ans = 0;
    for (int i = 0; i < h; ++i) {
        ans += llabs(d[i]);
        if (i + 1 < h) {
            // 相邻两个左侧差值同号时，相邻两数同时加减可共享一部分操作
            if (d[i] < 0 && d[i + 1] < 0) {
                d[i + 1] -= max(d[i], d[i + 1]);
            } else if (d[i] > 0 && d[i + 1] > 0) {
                d[i + 1] -= min(d[i], d[i + 1]);
            }
        }
    }
    cout << ans << "\n";
    return 0;
}
