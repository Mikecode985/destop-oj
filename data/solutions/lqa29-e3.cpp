// 例 29-3（原创·仿真题）：开考 10 分钟动作与交卷前 5 项检查演练。
// 第一行 5 个整数是开考五个动作各自用时（分钟），合计不超过 10 输出 OK，否则 OVER。
// 第二行 5 个整数是交卷五项检查各自已核对的字段数（每项满 3 个），合计为 15 输出 OK，否则 CHECK。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int openSum = 0;
    for (int i = 0; i < 5; ++i) {
        int minutes;
        cin >> minutes;
        openSum += minutes;
    }
    cout << openSum << " " << (openSum <= 10 ? "OK" : "OVER") << "\n";

    int closeSum = 0;
    for (int i = 0; i < 5; ++i) {
        int fields;
        cin >> fields;
        closeSum += fields;
    }
    cout << closeSum << " " << (closeSum == 15 ? "OK" : "CHECK") << "\n";
    return 0;
}
