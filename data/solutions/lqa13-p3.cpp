// 练 13-3 前缀总分（第 15 届 2024 省赛第二场 B 组 D 题）
// V=Σ_{i<j} LCP(s_i,s_j)；选一个串改一个字符，求修改后最大总分。
// 预处理任意两串各后缀的最长公共前缀 same[i][j][p]，再对每个被改位置 p
// 用“基础贡献 + 按新字符累加增量”的方式 O(n^2 L) 枚举 26 个字符。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n、|s| 均不超过 200
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    int n;
    cin >> n;
    vector<string> s(n);
    vector<int> len(n);
    int maxLen = 0;
    for (int i = 0; i < n; ++i) {
        cin >> s[i];
        len[i] = static_cast<int>(s[i].size());
        maxLen = max(maxLen, len[i]);
    }
    // same[i][j][p]：s_i[p..] 与 s_j[p..] 的最长公共前缀长度
    vector<int> same(static_cast<size_t>(n) * n * (maxLen + 1), 0);
    auto at = [&](int i, int j, int p) -> int& {
        return same[static_cast<size_t>((i * n + j) * (maxLen + 1) + p)];
    };
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int lim = min(len[i], len[j]);
            for (int p = lim - 1; p >= 0; --p) {
                if (s[i][p] == s[j][p]) {
                    at(i, j, p) = 1 + at(i, j, p + 1);
                }
            }
        }
    }
    long long total = 0;
    vector<long long> sumI(n, 0);
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) {
            long long l = at(i, j, 0);
            total += l;
            sumI[i] += l;
            sumI[j] += l;
        }
    }
    long long best = total;
    for (int i = 0; i < n; ++i) {
        long long others = total - sumI[i];  // 不含 i 的配对得分，修改后不变
        for (int p = 0; p < len[i]; ++p) {
            vector<long long> delta(26, 0);
            long long base = 0;
            for (int j = 0; j < n; ++j) {
                if (j == i) {
                    continue;  // 自身与自身不计入 Σ_{i<j}
                }
                long long l = at(i, j, 0);
                if (p > l) {
                    base += l;  // 首个失配在 p 之前，改 p 不影响 LCP
                } else if (p < l) {
                    // p 原本相等：改成与 s_j[p] 相同则 LCP 仍为 l，否则退到 p
                    base += p;
                    delta[s[j][p] - 'a'] += (l - p);
                } else {  // p == l，首个失配恰在 p（或较短串到此结束）
                    if (p < len[j]) {
                        // 默认改成与 s_j[p] 不同：LCP 停在 p，贡献 base=p；
                        // 改成 s_j[p] 后，p 之前的 p 个字符本就相同，再加本字符 1
                        // 与 p+1 起的后缀公共长度，故相对默认的增量为 1+at(i,j,p+1)。
                        base += p;
                        delta[s[j][p] - 'a'] += 1 + at(i, j, p + 1);
                    } else {
                        base += l;  // j 更短，p 已超出 j 的长度，无法延长
                    }
                }
            }
            long long bestC = 0;
            for (int c = 0; c < 26; ++c) {
                bestC = max(bestC, delta[c]);
            }
            best = max(best, others + base + bestC);
        }
    }
    cout << best << "\n";
    return 0;
}
