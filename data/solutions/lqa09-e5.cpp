// 例 9-5 求和（P8772，第 13 届 A 组 C）：两两乘积和 = ((总和)^2 - 平方和) / 2。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 2e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    cin >> n;
    long long sum = 0;
    long long squareSum = 0;
    for (int i = 1; i <= n; ++i) {
        long long x;
        cin >> x;
        sum += x;
        squareSum += x * x;
    }
    long long answer = (sum * sum - squareSum) / 2;
    cout << answer << "\n";
    return 0;
}
