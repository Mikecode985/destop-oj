#include <bits/stdc++.h>
using namespace std;
vector<int> f;
int find(int x){ return f[x]==x?x:f[x]=find(f[x]); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<array<int,3>> e(m);
  for(auto&t:e) cin>>t[1]>>t[2]>>t[0];
  sort(e.begin(), e.end());
  f.resize(n+1); iota(f.begin(), f.end(), 0);
  long long sum=0; int used=0;
  for(auto&t:e){ int a=find(t[1]), b=find(t[2]);
    if(a!=b){ f[a]=b; sum+=t[0]; used++; } }
  if(used==n-1) cout<<sum<<"\n"; else cout<<"orz\n";
  return 0; }
