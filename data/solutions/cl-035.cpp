#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<pair<int,int>> a(n);
  for(auto&p:a) cin>>p.second>>p.first; // sort by end
  sort(a.begin(), a.end());
  int cnt=0, last=-1;
  for(auto&p:a){ if(p.second>=last){ cnt++; last=p.first; } }
  cout<<cnt<<"\n"; return 0; }
