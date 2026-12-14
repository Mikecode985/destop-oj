#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    map<string, int> mp1{
        {"C", 0}, {"C#", 1}, {"D", 2}, {"D#", 3},
        {"E", 4}, {"F", 5}, {"F#", 6}, {"G", 7},
        {"G#", 8}, {"A", 9}, {"A#", 10}, {"B", 11}};
    string mp2[12] = {"I", "#I", "II", "#II", "III", "IV",
                      "#IV", "V", "#V", "VI", "#VI", "VII"};
    int n;
    string x;
    cin >> n >> x;
    for (int i = 0; i < n; i++) {
        string y;
        cin >> y;
        // 模 12 作差即得音级编号；先加 12 保证非负
        cout << mp2[(mp1[y] - mp1[x] + 12) % 12] << " \n"[i == n - 1];
    }
    return 0;
}
