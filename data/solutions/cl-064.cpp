#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> p(n), pos(n+1);
  for(auto&x:p) cin>>x;
  for(int i=0;i<n;i++){ int v; cin>>v; pos[v]=i; }
  vector<int> tails;
  for(int x:p){ int v=pos[x];
    auto it=lower_bound(tails.begin(), tails.end(), v);
    if(it==tails.end()) tails.push_back(v); else *it=v; }
  cout<<tails.size()<<"\n"; return 0; }
