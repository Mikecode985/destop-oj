#include <bits/stdc++.h>
using namespace std;
int n; vector<long long> bit;
void add(int i,long long v){ for(;i<=n;i+=i&-i) bit[i]+=v; }
long long pre(int i){ long long s=0; for(;i>0;i-=i&-i) s+=bit[i]; return s; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m; cin>>n>>m; bit.assign(n+1, 0);
  for(int i=1;i<=n;i++){ long long x; cin>>x; add(i, x); }
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x; long long k; cin>>x>>k; add(x, k); }
    else { int x,y; cin>>x>>y; cout<<pre(y)-pre(x-1)<<"\n"; } }
  return 0; }
