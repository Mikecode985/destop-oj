// 例 27-3 运行期排错演示：数组越界（故意写错，仅本地 sanitizer 演示，不提交）。
// 编译：g++ -std=c++17 -fsanitize=address,undefined -g ex27_3_oob.cpp -o oob
// 运行后 AddressSanitizer 会直接指出越界读的下标与调用位置。
#include <bits/stdc++.h>
using namespace std;

int main() {
    int a[5] = {1, 2, 3, 4, 5};
    int sum = 0;
    for (int i = 0; i <= 5; ++i) {
        sum += a[i];   // i=5 时读到 a[5]，越过长度为 5 的数组上界
    }
    cout << sum << "\n";
    return 0;
}
