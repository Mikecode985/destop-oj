// 结果填空 10-2 定长客流窗口最大和：窗口长 3，进加出减，答案 17。
#include <bits/stdc++.h>
using namespace std;
int main() {
    int a[8] = {4, 2, 7, 1, 8, 3, 6, 5};
    int k = 3;
    int windowSum = 0;
    for (int i = 0; i < k; ++i) windowSum += a[i];
    int best = windowSum;
    for (int right = k; right < 8; ++right) {
        windowSum += a[right] - a[right - k];
        best = max(best, windowSum);
    }
    cout << best << "\n";  // 17
    return 0;
}
