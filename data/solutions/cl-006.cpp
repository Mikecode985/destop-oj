#include <bits/stdc++.h>
using namespace std;
int main(){ long long n,k; cin>>n>>k; long long total=n, butts=n;
  while(butts>=k){ long long nw=butts/k; total+=nw; butts=butts%k+nw; }
  cout<<total<<"\n"; return 0; }
