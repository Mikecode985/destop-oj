// 结果填空 11-1 六段夜市时段最多选几个互不冲突：最早结束优先，答案 3。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    vector<pair<int, int>> seg = {
        {1, 3}, {2, 5}, {4, 7}, {6, 9}, {8, 10}, {9, 11}
    };
    sort(seg.begin(), seg.end(), [](const pair<int, int>& x,
                                   const pair<int, int>& y) {
        return x.second < y.second;  // 按结束时间升序
    });
    int count = 0;
    int lastEnd = -1;
    for (size_t i = 0; i < seg.size(); ++i) {
        int start = seg[i].first;
        int end = seg[i].second;
        if (start >= lastEnd) {  // 半开区间，端点相接不算冲突
            ++count;
            lastEnd = end;
        }
    }
    cout << count << "\n";  // 3
    return 0;
}
