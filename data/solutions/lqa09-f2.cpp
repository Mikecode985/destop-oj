// 结果填空 9-2 网格街区矩形营业额：3×4 网格，求行 2..3、列 2..3 的矩形和。
#include <bits/stdc++.h>
using namespace std;
int main() {
    int g[4][5] = {{0}};
    int raw[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    for (int i = 1; i <= 3; ++i)
        for (int j = 1; j <= 4; ++j) g[i][j] = raw[i - 1][j - 1];
    long long s[4][5] = {{0}};
    for (int i = 1; i <= 3; ++i)
        for (int j = 1; j <= 4; ++j)
            s[i][j] = g[i][j] + s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1];
    cout << s[3][3] - s[1][3] - s[3][1] + s[1][1] << "\n";  // 34
    return 0;
}
