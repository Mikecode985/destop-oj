// 练 28-1 宝石组合（第 15 届（2024）蓝桥杯软件赛 C/C++ 大学 B 组 试题 E，真题；
// 洛谷 P10426 / dotcpp 3211，试题字母经四源交叉核对为 E）
// 原题 S = Ha*Hb*Hc*LCM(Ha,Hb,Hc) / (LCM(Ha,Hb)*LCM(Ha,Hc)*LCM(Hb,Hc))，
// 由 LCM 与 GCD 的质因子指数关系化简得 S = gcd(Ha,Hb,Hc)。
// 因此最大化 S 等价于最大化三数的最大公约数；gcd 相同时取升序字典序最小的三元组。
// 倍数筛：freq[v] 记录值 v 出现次数；从大到小枚举候选 gcd d，若 d 的倍数能凑齐 3 枚，
// 取其中最小的三枚输出（从大到小首个可行 d 即最大 gcd，最小三枚即字典序最小方案）。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<int> h(n);
    int maxH = 0;
    for (int i = 0; i < n; ++i) {
        cin >> h[i];
        maxH = max(maxH, h[i]);
    }
    vector<int> freq(maxH + 1, 0);
    for (int x : h) {
        ++freq[x];
    }

    for (int d = maxH; d >= 1; --d) {
        vector<int> answer;
        for (int v = d; v <= maxH && (int)answer.size() < 3; v += d) {
            for (int t = 0; t < freq[v] && (int)answer.size() < 3; ++t) {
                answer.push_back(v);
            }
        }
        if ((int)answer.size() == 3) {
            cout << answer[0] << " " << answer[1] << " " << answer[2] << "\n";
            return 0;
        }
    }
    return 0;
}
