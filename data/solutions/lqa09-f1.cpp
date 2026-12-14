// 结果填空 9-1 摊位营业额区间求和：8 个摊位，求第 3 到第 7 个之和。
#include <bits/stdc++.h>
using namespace std;
int main() {
    int a[9] = {0, 12, 8, 15, 6, 20, 9, 14, 11};
    long long pre[9] = {0};
    for (int i = 1; i <= 8; ++i) pre[i] = pre[i - 1] + a[i];
    cout << pre[7] - pre[2] << "\n";  // 64
    return 0;
}
