#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);   // 关闭 cin 与 stdio 同步
    cin.tie(nullptr);              // 解除 cin 与 cout 绑定

    int n;
    cin >> n;
    priority_queue<int> leftHeap;
    priority_queue<int, vector<int>, greater<int>> rightHeap;
    for (int i = 1; i <= n; ++i) {
        int x;
        cin >> x;
        if (leftHeap.empty() || x <= leftHeap.top()) leftHeap.push(x);
        else rightHeap.push(x);
        if (leftHeap.size() > rightHeap.size() + 1) {
            rightHeap.push(leftHeap.top()); leftHeap.pop();
        } else if (rightHeap.size() > leftHeap.size()) {
            leftHeap.push(rightHeap.top()); rightHeap.pop();
        }
        if (i % 2 == 1) cout << leftHeap.top() << "\n";
    }
    return 0;
}
