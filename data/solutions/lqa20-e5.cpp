// 例 20-5 括号序列（第 12 届 2021 蓝桥杯软件赛 C/C++ 大学 A 组 试题 I，25 分，时限以当年试卷为准、内存以当年试卷为准）
// 给定只含左右括号的字符串，尽可能少地添加括号使其合法，求本质不同的添加结果数，模 1000000007。
// 关键性质：最少添加时，新增的左括号只服务原序列的右括号，新增的右括号只服务原序列的左括号，
// 两类添加相互独立，答案 = 只加左括号的方案数 × 翻转取反后只加左括号的方案数。
// cal(s) 用线性 DP 统计“只插入左括号”的方案：f[i][j] 表示处理前 i 个字符后净余 j 个左括号的方案数，
// 用 prev、cur 两行滚动，最终取最小可达净余对应的方案数。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

long long cal(const string& s) {
    int n = static_cast<int>(s.size());
    vector<long long> prev(n + 2, 0), cur(n + 2, 0);
    prev[0] = 1;  // 空串、净余 0 个左括号，恰有一种方案
    for (int i = 1; i <= n; ++i) {
        fill(cur.begin(), cur.end(), 0);
        if (s[i - 1] == '(') {
            for (int j = 1; j <= n; ++j) {
                cur[j] = prev[j - 1];  // 遇到原序列左括号，净余加 1
            }
        } else {
            cur[0] = (prev[0] + prev[1]) % MOD;  // 右括号转移是前缀和：j=0 取 prev[0]+prev[1]，j≥1 取 cur[j-1]+prev[j+1]，并非只由净余 0、1 承接
            for (int j = 1; j <= n; ++j) {
                cur[j] = (cur[j - 1] + prev[j + 1]) % MOD;
            }
        }
        prev.swap(cur);
    }
    for (int j = 0; j <= n; ++j) {
        if (prev[j] != 0) {
            return prev[j];  // 最小可达净余对应的方案数
        }
    }
    return 0;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string s;
    cin >> s;

    string flipped = s;
    reverse(flipped.begin(), flipped.end());
    for (size_t i = 0; i < flipped.size(); ++i) {
        flipped[i] = (flipped[i] == '(' ? ')' : '(');
    }

    long long answer = cal(s) * cal(flipped) % MOD;
    cout << answer << "\n";
    return 0;
}
