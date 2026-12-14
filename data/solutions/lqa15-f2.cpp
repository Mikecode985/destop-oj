// 填 15-2（原创结果填空，仿真）：统计 1..100 中质数的个数。
// 埃氏筛标记后逐个计数，结果为 25。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    const int LIMIT = 100;
    vector<bool> isPrime(LIMIT + 1, true);
    isPrime[0] = isPrime[1] = false;
    for (int i = 2; i * i <= LIMIT; ++i) {
        if (isPrime[i]) {
            for (int j = i * i; j <= LIMIT; j += i) {
                isPrime[j] = false;
            }
        }
    }

    int count = 0;
    for (int x = 2; x <= LIMIT; ++x) {
        if (isPrime[x]) {
            ++count;
        }
    }
    cout << count << "\n";  // 25
    return 0;
}
