#include <bits/stdc++.h>
using namespace std;
// 练 6-3 P2114 起床困难综合症：从高位到低位贪心选择初始攻击力的每一位。
struct Gate { string op; long long t; };
int applyBit(int inputBit, int k, long long t, const string& op) {
    int tb = static_cast<int>((t >> k) & 1LL);
    if (op == "AND") return inputBit & tb;
    if (op == "OR") return inputBit | tb;
    return inputBit ^ tb;  // XOR
}
int main() {
    ios::sync_with_stdio(false);  // 关同步：n 可达 1e5
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    int n;
    long long m;
    cin >> n >> m;
    vector<Gate> gates(n);
    for (int i = 0; i < n; ++i) cin >> gates[i].op >> gates[i].t;
    long long chosen = 0, damage = 0;
    for (int bit = 30; bit >= 0; --bit) {
        int outZero = 0, outOne = 1;
        for (const Gate& g : gates) {
            outZero = applyBit(outZero, bit, g.t, g.op);
            outOne = applyBit(outOne, bit, g.t, g.op);
        }
        if (outZero == 1) damage += (1LL << bit);  // 选 0 也能打出 1，优先省预算
        else if (outOne == 1 && (chosen | (1LL << bit)) <= m) {
            chosen |= (1LL << bit);
            damage += (1LL << bit);
        }
    }
    cout << damage << "\n";
    return 0;
}
