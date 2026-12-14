// 例 4-3《日期统计》（洛谷 P9239 试题 A）：365 个日期逐个贪心子序列匹配。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，本题无输入，保持统一写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int a[100] = {
        5,6,8,6,9,1,6,1,2,4,9,1,9,8,2,3,6,4,7,7,5,9,5,0,3,8,7,5,8,1,
        5,8,6,1,8,3,0,3,7,9,2,7,0,5,8,8,5,7,0,9,9,1,9,4,4,6,8,6,3,3,8,
        5,1,6,3,4,6,7,0,7,8,2,7,6,8,9,5,6,5,6,1,4,0,1,0,0,9,4,8,0,9,1,
        2,8,5,0,2,5,3,3
    };
    int days[12] = {31,28,31,30,31,30,31,31,30,31,30,31};
    int answer = 0;
    for (int month = 1; month <= 12; ++month) {
        for (int day = 1; day <= days[month - 1]; ++day) {
            int key[8] = {2, 0, 2, 3, month / 10, month % 10, day / 10, day % 10};
            int k = 0;
            for (int i = 0; i < 100 && k < 8; ++i) {
                if (a[i] == key[k]) ++k;
            }
            if (k == 8) ++answer;
        }
    }
    cout << answer << "\n";
    return 0;
}
