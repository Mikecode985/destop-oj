#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  vector<int> a; int x; while(cin>>x) a.push_back(x);
  // 最长不上升子序列: 对 -a 求最长不下降? 直接用贪心 tails: 维护不升序列的 tails(递减), 找第一个 < x 的替换
  vector<int> t1;
  for(int v:a){ auto it=upper_bound(t1.begin(), t1.end(), v, greater<int>());
    if(it==t1.end()) t1.push_back(v); else *it=v; }
  // 最长严格上升子序列
  vector<int> t2;
  for(int v:a){ auto it=lower_bound(t2.begin(), t2.end(), v);
    if(it==t2.end()) t2.push_back(v); else *it=v; }
  cout<<t1.size()<<"\n"<<t2.size()<<"\n"; return 0; }
