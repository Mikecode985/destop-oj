#include <bits/stdc++.h>
using namespace std;
// 例 6-3《异或和之差》：前缀异或 + 01 字典树，预处理前后缀最大/最小子段异或，枚举分割点。
const int MAX_BIT = 20;  // Ai ≤ 2^20，异或最高到第 20 位
struct Trie { int child[2]; Trie() { child[0] = child[1] = -1; } };
// 每个前缀内任意非空子段异或和的最大值与最小值
void prefixBest(const vector<long long>& a, vector<long long>& bestMax, vector<long long>& bestMin) {
    int n = static_cast<int>(a.size()) - 1;  // a 下标 1..n
    vector<Trie> trie;
    trie.emplace_back();
    long long prefix = 0;
    auto insert = [&](long long x) {
        int node = 0;
        for (int bit = MAX_BIT; bit >= 0; --bit) {
            int b = static_cast<int>((x >> bit) & 1LL);
            if (trie[node].child[b] == -1) {
                trie[node].child[b] = static_cast<int>(trie.size());
                trie.emplace_back();
            }
            node = trie[node].child[b];
        }
    };
    // maximize 为真求最大异或（优先相反位），否则求最小异或（优先相同位）
    auto query = [&](long long x, bool maximize) {
        int node = 0;
        long long result = 0;
        for (int bit = MAX_BIT; bit >= 0; --bit) {
            int b = static_cast<int>((x >> bit) & 1LL);
            int want = maximize ? (b ^ 1) : b;
            if (trie[node].child[want] != -1) {
                if (maximize) result |= (1LL << bit);
                node = trie[node].child[want];
            } else if (maximize) {
                node = trie[node].child[b];  // 相反位缺失，最大异或退走相同位
            } else {
                result |= (1LL << bit);  // 相同位缺失，最小异或被迫走相反位并置位
                node = trie[node].child[b ^ 1];
            }
        }
        return result;
    };
    insert(0);  // 前缀异或 p0 = 0
    bestMax.assign(n + 1, LLONG_MIN);
    bestMin.assign(n + 1, LLONG_MAX);
    for (int i = 1; i <= n; ++i) {
        prefix ^= a[i];
        bestMax[i] = max(bestMax[i - 1], query(prefix, true));
        bestMin[i] = min(bestMin[i - 1], query(prefix, false));
        insert(prefix);
    }
}
int main() {
    ios::sync_with_stdio(false);  // 关同步：n 可达 2e5
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    int n;
    cin >> n;
    vector<long long> a(n + 1);
    for (int i = 1; i <= n; ++i) cin >> a[i];
    vector<long long> leftMax, leftMin, rightMax, rightMin;
    prefixBest(a, leftMax, leftMin);
    vector<long long> reversed(n + 1);
    for (int i = 1; i <= n; ++i) reversed[i] = a[n - i + 1];
    prefixBest(reversed, rightMax, rightMin);
    auto suffixMax = [&](int i) { return rightMax[n - i + 1]; };
    auto suffixMin = [&](int i) { return rightMin[n - i + 1]; };
    long long answer = 0;
    for (int i = 1; i < n; ++i) {  // 分割点：左 [1..i]，右 [i+1..n]
        answer = max(answer, leftMax[i] - suffixMin(i + 1));
        answer = max(answer, suffixMax(i + 1) - leftMin[i]);
    }
    cout << answer << "\n";
    return 0;
}
