// 例 13-3 拼好数（第 16 届 2025 省赛 C/C++ 大学 C 组 G 题）
// 只关心每个数里数字 6 的个数：>=6 单独成组；1..5 分桶，按优先级贪心凑组。
// 本章字符串下标一律 0 起；输入按字符串读入，逐字符统计 '6'。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 1000
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    int n;
    cin >> n;
    long long cnt[7] = {0};  // cnt[t]：含 t 个 6 的数的个数，t=0..5
    long long ans = 0;
    for (int i = 0; i < n; ++i) {
        string x;
        cin >> x;
        int six = 0;
        for (char ch : x) {
            if (ch == '6') {
                ++six;
            }
        }
        if (six >= 6) {
            ++ans;  // 一个数本身就含不少于 6 个 6，单独成组最优
        } else {
            ++cnt[six];
        }
    }
    // 含 5 个 6：优先配 1、2、3、4，最后 5+5
    if (cnt[5] > 0) {
        for (int i = 1; i <= 4 && cnt[5] > 0; ++i) {
            long long take = min(cnt[i], cnt[5]);
            ans += take;
            cnt[i] -= take;
            cnt[5] -= take;
        }
        ans += cnt[5] / 2;
    }
    // 含 4 个 6：先 4+1+1，再 4+2、4+3，最后 4+4
    if (cnt[4] > 0) {
        if (2 * cnt[4] <= cnt[1]) {
            ans += cnt[4];
            cnt[1] -= 2 * cnt[4];
            cnt[4] = 0;
        } else {
            long long g = cnt[1] / 2;
            ans += g;
            cnt[4] -= g;
            cnt[1] %= 2;
        }
        for (int i = 2; i <= 3 && cnt[4] > 0; ++i) {
            long long take = min(cnt[i], cnt[4]);
            ans += take;
            cnt[i] -= take;
            cnt[4] -= take;
        }
        ans += cnt[4] / 2;
    }
    // 含 3 个 6：先 3+1+2，再 3+3；剩余单个 3 并入 2 桶，按 3+2+2 处理
    if (cnt[3] > 0) {
        if (cnt[1] > 0 && cnt[2] > 0) {
            long long t = min({cnt[1], cnt[2], cnt[3]});
            ans += t;
            cnt[1] -= t;
            cnt[2] -= t;
            cnt[3] -= t;
        }
        ans += cnt[3] / 2;
        cnt[3] %= 2;
        cnt[2] += cnt[3];
    }
    ans += cnt[2] / 3;  // 2+2+2（或剩余 3 与两个 2）凑成一组
    cout << ans << "\n";
    return 0;
}
