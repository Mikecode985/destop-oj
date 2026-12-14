#include <bits/stdc++.h>
using namespace std;
int main(){ long long a,b,p; cin>>a>>b>>p; long long ob=b;
  long long res=1%p, base=a%p;
  while(b){ if(b&1) res=res*base%p; base=base*base%p; b>>=1; }
  cout<<a<<"^"<<ob<<" mod "<<p<<"="<<res<<"\n"; return 0; }
