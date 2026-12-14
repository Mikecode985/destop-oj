// 例 20-1 好串的数目（第 16 届 2025 蓝桥杯软件赛 C/C++ 大学 A 组 试题 F，程序设计，分值以当年试卷为准）
// 数字串 s（0~9），统计所有“好串”子串：长度为 1 总是好串；长度大于 1 可拆成两个连续非递减子串。
// 连续非递减要求相邻数字相等或加 1，因此一条“坏边”（既不相等也不加 1）就是两段之间唯一的分界。
// 子串好当且仅当内部坏边数不超过 1：0 条时整段是一个非递减段，1 条时在该坏边处拆成两段。
// 按右端点 r 扫描，bad[i] 为前缀坏边数；用单调左边界 left 找满足 bad[l] >= bad[r]-1 的最小 l，
// 则以 r 结尾、长度大于 1 的好串有 r-left 个，再加上长度为 1 的那 1 个。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string s;
    cin >> s;
    int n = static_cast<int>(s.size());

    vector<int> bad(n, 0);  // bad[i]：边 1..i（s[i-1] 到 s[i]）中的坏边数
    for (int i = 1; i < n; ++i) {
        int diff = s[i] - s[i - 1];
        int isBad = (diff != 0 && diff != 1) ? 1 : 0;
        bad[i] = bad[i - 1] + isBad;
    }

    long long answer = n;  // 每个长度为 1 的子串都是好串
    int left = 0;
    for (int r = 1; r < n; ++r) {
        int need = bad[r] - 1;  // 子串 [l,r] 的坏边数为 bad[r]-bad[l]，要求不超过 1
        while (left < r && bad[left] < need) {
            ++left;
        }
        answer += r - left;  // l 可取 left..r-1，共 r-left 个长度大于 1 的好串
    }

    cout << answer << "\n";
    return 0;
}
