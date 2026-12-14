#include <bits/stdc++.h>
using namespace std;

int stroke[10] = {13, 1, 2, 3, 5, 4, 4, 2, 2, 2};
int monthDays[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};

bool leap(int y) { return y % 400 == 0 || (y % 4 == 0 && y % 100 != 0); }

int main() {
    int y = 2000, m = 1, d = 1, ans = 0;
    while (!(y == 2024 && m == 4 && d == 14)) {  // 处理到 2024-04-13；自增到 04-14 时条件为假退出，04-14 是哨兵、不处理
        int x = y * 10000 + m * 100 + d, sum = 0;
        for (int i = 0; i < 8; ++i) { sum += stroke[x % 10]; x /= 10; }
        if (sum > 50) ++ans;
        ++d;
        int lim = monthDays[m] + (m == 2 && leap(y) ? 1 : 0);
        if (d > lim) { d = 1; ++m; if (m > 12) { m = 1; ++y; } }
    }
    cout << ans << "\n";
    return 0;
}
