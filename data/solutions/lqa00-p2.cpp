#include <bits/stdc++.h>
using namespace std;
int digitSum(int x) {
    int s = 0;
    while (x > 0) {
        s += x % 10;
        x /= 10;
    }
    return s;
}
int main() {
    ios::sync_with_stdio(false);  // 关同步：避免 cin/cout 与 C 的 stdio 抢锁
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 缓冲
    int n, m;
    cin >> n >> m;
    int cnt[56] = {0};  // 1..1e6 的数位和最大为 54（999999），开 56 足够
    for (int x = 1; x <= n; ++x) ++cnt[digitSum(x)];
    int remain = m, target = -1;
    for (int s = 1; s <= 54; ++s) {
        if (remain > cnt[s]) {
            remain -= cnt[s];
        } else {
            target = s;  // 第 m 个落在数位和为 s 的桶里
            break;
        }
    }
    int rank = remain;
    for (int x = 1; x <= n; ++x) {  // 从小到大枚举，同数位和天然按数值升序
        if (digitSum(x) == target) {
            --rank;
            if (rank == 0) {
                cout << x << "\n";
                break;
            }
        }
    }
    return 0;
}
