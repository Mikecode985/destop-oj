// 结果填空 10-1 有序数组中和为 16 的数对个数：相向双指针计数，答案 4。
#include <bits/stdc++.h>
using namespace std;
int main() {
    int a[8] = {1, 3, 5, 7, 9, 11, 13, 15};
    int left = 0, right = 7, answer = 0;
    while (left < right) {
        int sum = a[left] + a[right];
        if (sum == 16) {
            ++answer;
            ++left;
            --right;
        } else if (sum < 16) {
            ++left;
        } else {
            --right;
        }
    }
    cout << answer << "\n";  // 4
    return 0;
}
