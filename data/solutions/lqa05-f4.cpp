#include <bits/stdc++.h>
using namespace std;
int main() {
    long long bytes = 256LL * 1024 * 1024;  // 256MB 换算成字节
    cout << bytes / 4 << "\n";              // 每个 32 位整数占 4 字节
    return 0;
}
