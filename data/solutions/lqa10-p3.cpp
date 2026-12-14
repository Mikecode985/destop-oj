// 练 10-3 A-B 数对（洛谷 P1102，外部练习，非蓝桥省赛真题）：排序后二分统计 A=B+C 的数对，答案 long long。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，N 可达 2e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    long long c;
    cin >> n >> c;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    sort(a.begin(), a.end());
    long long answer = 0;
    for (int i = 0; i < n; ) {
        int j = i;
        while (j < n && a[j] == a[i]) ++j;  // 同值 B 成组，频次为 j-i
        long long countB = j - i;
        long long target = a[i] + c;        // A = B + C
        auto low = lower_bound(a.begin(), a.end(), target);
        auto high = upper_bound(a.begin(), a.end(), target);
        long long countA = high - low;
        answer += countB * countA;           // 不同位置的同值数对分别计数
        i = j;
    }
    cout << answer << "\n";
    return 0;
}
