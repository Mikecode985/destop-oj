// 例 17-2 集市摊位（原创·仿真题，模拟赋分 10 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 集市有 n 个摊位，编号 1..n，第 i 个摊位租金为 price[i]。
// 主办方要恰好选出 k 个摊位组成展区，要求所选摊位租金之和不超过预算 budget。
// 求合法选法数（摊位编号不同视为不同选法，不考虑选出的先后顺序）。
// 用“按编号递增选择”的组合回溯：start 保证只选编号更大的摊位，天然避免重复组合；
// 已选租金超过预算、或剩余摊位不足以凑满 k 个时，直接可行性剪枝。
#include <bits/stdc++.h>
using namespace std;

int n, k, budget;
vector<int> price;
long long answer = 0;

// start 为下一个可选摊位的最小下标，chosen 为已选个数，sum 为已选租金之和。
void dfs(int start, int chosen, int sum) {
    if (sum > budget) {
        return;  // 租金已超预算，继续选只会更大，可行性剪枝
    }
    if (chosen == k) {
        ++answer;  // 恰好选出 k 个且租金合法
        return;
    }
    if (n - start < k - chosen) {
        return;  // 剩余摊位不够凑满 k 个，可行性剪枝
    }
    for (int i = start; i < n; ++i) {
        dfs(i + 1, chosen + 1, sum + price[i]);
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cin >> n >> k >> budget;
    price.resize(n);
    for (int i = 0; i < n; ++i) {
        cin >> price[i];
    }
    dfs(0, 0, 0);
    cout << answer << "\n";
    return 0;
}
