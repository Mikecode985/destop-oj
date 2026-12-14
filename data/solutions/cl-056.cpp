#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; long long p; cin>>n>>p;
  vector<long long> inv(n+1); inv[1]=1;
  for(int i=2;i<=n;i++) inv[i]=(p - p/i)*inv[p%i]%p;
  string out; out.reserve(n*9);
  for(int i=1;i<=n;i++){ out+=to_string(inv[i]); out+='\n'; }
  cout<<out; return 0; }
