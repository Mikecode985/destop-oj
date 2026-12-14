// 例 29-2（原创·仿真题）：30 分钟限时小题组合的节奏核算。
// 读入限时 L（分钟）、完成题数 k 与 k 道题各自用时，输出总用时、剩余时间与是否在限时内完成。
// 剩余时间允许为负，负数表示超时的分钟数；总用时不超过 L 输出 OK，否则 OVER。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int limit, k;
    cin >> limit >> k;
    int used = 0;
    for (int i = 0; i < k; ++i) {
        int cost;
        cin >> cost;
        used += cost;
    }
    int remain = limit - used;
    cout << used << " " << remain << " " << (used <= limit ? "OK" : "OVER") << "\n";
    return 0;
}
