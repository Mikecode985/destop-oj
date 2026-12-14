#include <bits/stdc++.h>
using namespace std;
long long gcd(long long a,long long b){ return b?gcd(b,a%b):a; }
int main(){ long long x,y; cin>>x>>y;
  if(y%x){ cout<<0<<"\n"; return 0; }
  long long k=y/x; int cnt=0;
  for(long long d=1;d*d<=k;d++){
    if(k%d==0){ long long e=k/d; if(gcd(d,e)==1) cnt+= (d==e?1:2); }
  }
  cout<<cnt<<"\n"; return 0; }
