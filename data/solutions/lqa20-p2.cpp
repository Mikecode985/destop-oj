// 练 20-2 分果果（第 12 届 2021 蓝桥杯软件赛 C/C++ 大学 A 组 试题 J，25 分，时限以当年试卷为准、内存以当年试卷为准）
// n 包糖果、m 个小朋友，每人分一段编号连续的糖果，每包至多有两份（即至多被两个小朋友分到），
// 所有糖果都要分出去；求小朋友所得重量的最大差的最小值。
// 本章只要求“二分答案 + 判定”的部分分写法：二分候选差值 D，用 DFS 枚举 m 个连续区间做可行性判定，
// 小规模可精确求解；满分的判定 DP 与四边形不等式、单调队列等优化超出本章，本书不展开。
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<long long> preSum;
vector<pair<int, int> > segments;  // 所有非空连续区间 [l,r]（1-based）
vector<int> coverCount;
long long limitDiff;

bool dfs(int child, long long curMin, long long curMax) {
    if (child == m) {
        for (int i = 1; i <= n; ++i) {
            if (coverCount[i] == 0) {
                return false;  // 有糖果没有分出去
            }
        }
        return curMax - curMin <= limitDiff;
    }
    for (size_t s = 0; s < segments.size(); ++s) {
        int l = segments[s].first;
        int r = segments[s].second;
        bool canUse = true;
        for (int i = l; i <= r; ++i) {
            if (coverCount[i] >= 2) {
                canUse = false;  // 每包至多两份
                break;
            }
        }
        if (!canUse) {
            continue;
        }
        long long sum = preSum[r] - preSum[l - 1];
        long long nextMin = (child == 0 ? sum : min(curMin, sum));
        long long nextMax = (child == 0 ? sum : max(curMax, sum));
        if (nextMax - nextMin > limitDiff) {
            continue;  // 极差只会扩大，提前剪枝
        }
        for (int i = l; i <= r; ++i) {
            ++coverCount[i];
        }
        if (dfs(child + 1, nextMin, nextMax)) {
            for (int i = l; i <= r; ++i) {
                --coverCount[i];
            }
            return true;
        }
        for (int i = l; i <= r; ++i) {
            --coverCount[i];
        }
    }
    return false;
}

bool feasible(long long diffLimit) {
    limitDiff = diffLimit;
    fill(coverCount.begin(), coverCount.end(), 0);
    return dfs(0, 0, 0);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n >> m;
    // 题面规模只写 n≤100、m≤50，未明文保证 m≤2n；但每个小朋友至少分一包、每包至多两份，
    // 可行分配必有 m≤2n。若读到 m>2n 的越界输入则不存在合法分配，这里以 -1 标记无解；
    // 官方评测数据均在可行范围内，该分支仅为防御，不会在真题用例触发。
    if (m > 2 * n) {
        cout << -1 << "\n";
        return 0;
    }
    preSum.assign(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long w;
        cin >> w;
        preSum[i] = preSum[i - 1] + w;
    }

    for (int l = 1; l <= n; ++l) {
        for (int r = l; r <= n; ++r) {
            segments.push_back(make_pair(l, r));
        }
    }
    coverCount.assign(n + 1, 0);

    long long low = 0;
    long long high = preSum[n];  // 任意合法分配的极差都不超过总重量
    while (low < high) {
        long long mid = (low + high) / 2;
        if (feasible(mid)) {
            high = mid;
        } else {
            low = mid + 1;
        }
    }

    cout << low << "\n";
    return 0;
}
