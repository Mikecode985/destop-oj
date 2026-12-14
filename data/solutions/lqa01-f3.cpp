#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    vector<pair<int, int>> stalls = {{12, 3}, {8, 1}, {12, 7},
                                      {5, 2}, {8, 5}, {20, 4}};
    sort(stalls.begin(), stalls.end());  // pair 默认先按第一维、再按第二维升序
    cout << stalls[2].second << "\n";    // 排序后第 3 个（下标 2）的编号
    return 0;
}
