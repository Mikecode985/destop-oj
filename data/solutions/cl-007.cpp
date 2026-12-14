#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); for(auto&x:a) cin>>x;
  vector<bool> seen(n, false); bool ok=true;
  for(int i=1;i<n;i++){ long long d=llabs(a[i]-a[i-1]);
    if(d<1||d>n-1||seen[d]) ok=false; else seen[d]=true; }
  for(int d=1;d<=n-1;d++) if(!seen[d]) ok=false;
  cout<<(ok?"Jolly":"Not jolly")<<"\n"; return 0; }
