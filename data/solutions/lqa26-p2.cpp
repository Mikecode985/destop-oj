// 练 26-2 整数删除（第 14 届（2023）蓝桥杯软件赛 C/C++ 大学 B 组 试题 H，真题）
// 重复 K 次：删除当前最小整数（并列取最靠前），把被删值加到左右相邻存活整数上，输出剩余序列。
// 骗分分层：n<=NAIVE_LIMIT 用 vector 线性扫描加 erase 的朴素模拟（O(kn)）；
// 更大的 n 用小根堆加双向链表懒删除（O((n+k)log n)），堆顶 (值, 初始下标) 保证并列取最前。
#include <bits/stdc++.h>
using namespace std;

const int NAIVE_LIMIT = 2000;

vector<long long> solveNaive(vector<long long> a, int k) {
    for (int step = 0; step < k; ++step) {
        int idx = 0;
        for (int i = 1; i < (int)a.size(); ++i) {
            if (a[i] < a[idx]) {
                idx = i;  // 并列时保留更靠前的下标
            }
        }
        long long value = a[idx];
        if (idx > 0) {
            a[idx - 1] += value;
        }
        if (idx + 1 < (int)a.size()) {
            a[idx + 1] += value;
        }
        a.erase(a.begin() + idx);
    }
    return a;
}

vector<long long> solveHeap(const vector<long long>& input, int k) {
    int n = (int)input.size();
    vector<long long> value = input;
    vector<int> prevNode(n), nextNode(n);
    vector<char> alive(n, 1);
    for (int i = 0; i < n; ++i) {
        prevNode[i] = i - 1;
        nextNode[i] = i + 1;
    }
    nextNode[n - 1] = -1;
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int> >,
                   greater<pair<long long, int> > > pq;
    for (int i = 0; i < n; ++i) {
        pq.push({value[i], i});
    }
    for (int step = 0; step < k; ++step) {
        int id = -1;
        while (!pq.empty()) {
            pair<long long, int> top = pq.top();
            if (alive[top.second] && top.first == value[top.second]) {
                id = top.second;
                break;
            }
            pq.pop();
        }
        pq.pop();
        alive[id] = 0;
        int left = prevNode[id];
        int right = nextNode[id];
        if (left != -1) {
            value[left] += value[id];
            pq.push({value[left], left});
        }
        if (right != -1) {
            value[right] += value[id];
            pq.push({value[right], right});
        }
        if (left != -1) {
            nextNode[left] = right;
        }
        if (right != -1) {
            prevNode[right] = left;
        }
    }
    vector<long long> answer;
    for (int i = 0; i < n; ++i) {
        if (alive[i]) {
            answer.push_back(value[i]);
        }
    }
    return answer;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    vector<long long> answer = (n <= NAIVE_LIMIT) ? solveNaive(a, k) : solveHeap(a, k);
    for (int i = 0; i < (int)answer.size(); ++i) {
        if (i > 0) {
            cout << " ";
        }
        cout << answer[i];
    }
    cout << "\n";
    return 0;
}
