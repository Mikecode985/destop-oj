#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> vals=a; sort(vals.begin(), vals.end()); vals.erase(unique(vals.begin(), vals.end()), vals.end());
  int m=vals.size(); vector<long long> bit(m+1, 0);
  auto add=[&](int i){ for(;i<=m;i+=i&-i) bit[i]++; };
  auto pre=[&](int i){ long long s=0; for(;i>0;i-=i&-i) s+=bit[i]; return s; };
  long long ans=0;
  for(int i=0;i<n;i++){ int r=lower_bound(vals.begin(), vals.end(), a[i])-vals.begin()+1;
    ans+= i - pre(r); add(r); }
  cout<<ans<<"\n"; return 0; }
