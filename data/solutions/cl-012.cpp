#include <bits/stdc++.h>
using namespace std;
int main(){ long long n; cin>>n; long long best=LLONG_MAX;
  for(int i=0;i<3;i++){ long long c,p; cin>>c>>p; long long packs=(n+c-1)/c; best=min(best, packs*p); }
  cout<<best<<"\n"; return 0; }
