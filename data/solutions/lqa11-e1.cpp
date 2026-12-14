// 例 11-1 最少砝码（第 12 届 2021 省赛 B 组 J 题，25 分）
// 砝码可放天平两侧；每增加一个砝码，可连续称出的最大重量按 r <- 3r+1 扩展。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，输入最多一个整数
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    long long n;
    cin >> n;
    long long reach = 0;  // 现有砝码能连续称出的最大重量
    int k = 0;
    while (reach < n) {
        reach = reach * 3 + 1;  // 新增一个砝码后，覆盖区间最远扩展到 3*reach+1
        ++k;
    }
    cout << k << "\n";
    return 0;
}
