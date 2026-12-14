#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> a(n); long long lo=0, hi=0;
  for(auto&x:a){ cin>>x; lo=max(lo, x); hi+=x; }
  auto ok=[&](long long lim){ int seg=1; long long s=0;
    for(long long x:a){ if(s+x>lim){ seg++; s=x; } else s+=x; }
    return seg<=m; };
  while(lo<hi){ long long mid=(lo+hi)/2; if(ok(mid)) hi=mid; else lo=mid+1; }
  cout<<lo<<"\n"; return 0; }
