#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> r(n+1);
  for(int i=1;i<=n;i++) cin>>r[i];
  vector<long long> d(m+1); vector<int> s(m+1), t(m+1);
  for(int i=1;i<=m;i++) cin>>d[i]>>s[i]>>t[i];
  auto ok=[&](int upto){
    vector<long long> diff(n+2, 0);
    for(int i=1;i<=upto;i++){ diff[s[i]]+=d[i]; diff[t[i]+1]-=d[i]; }
    long long cur=0;
    for(int i=1;i<=n;i++){ cur+=diff[i]; if(cur>r[i]) return false; }
    return true; };
  if(ok(m)){ cout<<0<<"\n"; return 0; }
  int lo=1, hi=m;
  while(lo<hi){ int mid=(lo+hi)/2; if(ok(mid)) lo=mid+1; else hi=mid; }
  cout<<-1<<"\n"<<lo<<"\n"; return 0; }
