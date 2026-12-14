// 练 4-1《求和》（洛谷 P8772，第 13 届省赛 A 组 C 题，C 组 D 同题）：两两乘积和。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 2e5，读入要快
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int n;
    cin >> n;
    long long sum = 0;     // 元素之和，最大约 2e5*1000=2e8
    long long sumSq = 0;   // 元素平方和，最大约 2e5*1000^2=2e11
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        sum += x;
        sumSq += x * x;
    }
    // (Σa)^2 = Σa_i^2 + 2·Σ_{i<j} a_i a_j，所以两两乘积和等于差的一半
    long long answer = (sum * sum - sumSq) / 2;
    cout << answer << "\n";
    return 0;
}
