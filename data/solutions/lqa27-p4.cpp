// 练 27-4 P1046 [NOIP2005 普及组] 陶陶摘苹果（外部洛谷模板题，非蓝桥杯真题）。
// 陶陶把手伸直可达 reach 厘米，踩 30 厘米板凳后可达 reach+30；
// 统计高度不超过 reach+30 的苹果个数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int height[10];
    for (int i = 0; i < 10; ++i) cin >> height[i];

    int reach;
    cin >> reach;

    int answer = 0;
    for (int i = 0; i < 10; ++i) {
        if (height[i] <= reach + 30) ++answer;
    }
    cout << answer << "\n";
    return 0;
}
