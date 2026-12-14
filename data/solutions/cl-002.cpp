#include <bits/stdc++.h>
using namespace std;
int main(){ int best=0, day=0;
  for(int i=1;i<=7;i++){ int a,b; cin>>a>>b; int s=a+b;
    if(s>8 && s>best){ best=s; day=i; } }
  cout<<day<<"\n"; return 0; }
