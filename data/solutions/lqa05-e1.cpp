#include <bits/stdc++.h>
using namespace std;

// 判断闰年：四年一闰、百年不闰、四百年再闰
bool isLeap(int y) {
    return y % 400 == 0 || (y % 4 == 0 && y % 100 != 0);
}

// 把日期换算成从公元 1 年 1 月 1 日起经过的天数，便于直接相减
long long toDays(int y, int m, int d) {
    long long days = 0;
    for (int i = 1; i < y; ++i) {
        days += isLeap(i) ? 366 : 365;
    }
    int monthDays[13] = {0, 31, 28, 31, 30, 31, 30,
                         31, 31, 30, 31, 30, 31};
    if (isLeap(y)) monthDays[2] = 29;
    for (int i = 1; i < m; ++i) {
        days += monthDays[i];
    }
    return days + d - 1;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 stdio 的同步，加快输入
    cin.tie(nullptr);             // 解除 cin 与 cout 绑定，省去每次输出前刷新

    int y1, m1, d1, y2, m2, d2, w1;
    cin >> y1 >> m1 >> d1;
    cin >> y2 >> m2 >> d2;
    cin >> w1;

    long long diff = toDays(y2, m2, d2) - toDays(y1, m1, d1);
    int w2 = (w1 + static_cast<int>(diff % 7) + 7) % 7;  // 统一写成非负取模形式，兼容将来允许日期颠倒

    cout << diff << "\n";
    cout << w2 << "\n";
    return 0;
}
