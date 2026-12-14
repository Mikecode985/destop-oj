// 练 9-1 读取指令（dotcpp 3359，第 17 届 A 组 E）：答案只可能是 0、1、2 或 -1。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，T 组最多 10 组
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int T;
    cin >> T;
    while (T--) {
        long long n, c, w;
        cin >> n >> c >> w;
        if (w % c != 0) {  // 每个扇区数据量都是 c 的倍数，凑不出非 c 倍数
            cout << -1 << "\n";
            continue;
        }
        long long k = w / c;  // 剥离常数 c，等价于在 1..n 中选不相交连续段求和为 k
        if (k == 0) {
            cout << 0 << "\n";
            continue;
        }
        if (k > n * (n + 1) / 2) {  // 超过整块硬盘总量
            cout << -1 << "\n";
            continue;
        }
        vector<long long> pre(n + 1, 0);
        for (long long i = 1; i <= n; ++i) pre[i] = pre[i - 1] + i;
        bool oneInstruction = false;
        for (long long l = 1; l <= n && !oneInstruction; ++l) {
            long long target = k + pre[l - 1];
            if (binary_search(pre.begin(), pre.end(), target)) oneInstruction = true;
        }
        cout << (oneInstruction ? 1 : 2) << "\n";  // 不能一段凑出时，至多两段必能凑出
    }
    return 0;
}
