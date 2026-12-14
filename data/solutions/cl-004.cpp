#include <bits/stdc++.h>
using namespace std;
int main(){ int n,x; cin>>n>>x; long long cnt=0;
  for(int i=1;i<=n;i++){ int t=i; while(t){ if(t%10==x) cnt++; t/=10; } }
  cout<<cnt<<"\n"; return 0; }
