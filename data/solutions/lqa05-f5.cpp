#include <bits/stdc++.h>
using namespace std;

// 结果填空 5-5 回文日期枚举：枚举 2020 年合法日期，判断八位串正读反读是否相同。
int main() {
    int days[13] = {0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int answer = 0;
    for (int month = 1; month <= 12; ++month) {
        for (int day = 1; day <= days[month]; ++day) {
            char text[32];
            sprintf(text, "2020%02d%02d", month, day);
            string reversed(text);
            reverse(reversed.begin(), reversed.end());
            if (reversed == text) ++answer;
        }
    }
    cout << answer << "\n";
    return 0;
}
