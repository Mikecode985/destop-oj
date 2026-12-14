#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> f(n,1), g(n,1);
  for(int i=0;i<n;i++) for(int j=0;j<i;j++) if(a[j]<a[i]) f[i]=max(f[i], f[j]+1);
  for(int i=n-1;i>=0;i--) for(int j=n-1;j>i;j--) if(a[j]<a[i]) g[i]=max(g[i], g[j]+1);
  int best=0; for(int i=0;i<n;i++) best=max(best, f[i]+g[i]-1);
  cout<<n-best<<"\n"; return 0; }
