#include <bits/stdc++.h>
using namespace std;
int main(){ int k; cin>>k; double s=0; int n=0;
  while(s<=k){ n++; s+=1.0/n; }
  cout<<n<<"\n"; return 0; }
