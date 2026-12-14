#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭同步，本题输入只有一行，保持统一写法
    cin.tie(nullptr);             // 解除 cin 与 cout 的绑定，省去每次输出前的刷新

    long long n;
    int base;
    cin >> n >> base;

    if (n == 0) {  // 0 用除基取余会得到空串，单独输出
        cout << "0\n";
        return 0;
    }

    const char digit[16] = {'0', '1', '2', '3', '4', '5', '6', '7',
                            '8', '9', 'A', 'B', 'C', 'D', 'E', 'F'};
    string answer;
    while (n > 0) {
        answer.push_back(digit[n % base]);  // 余数是当前最低位
        n /= base;                          // 去掉最低位，继续除基
    }
    reverse(answer.begin(), answer.end());  // 余数自上而下产生，输出要逆序
    cout << answer << "\n";
    return 0;
}
