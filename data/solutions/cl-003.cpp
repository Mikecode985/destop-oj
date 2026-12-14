#include <bits/stdc++.h>
using namespace std;
int main(){ int h[10], reach; for(int i=0;i<10;i++) cin>>h[i]; cin>>reach;
  int cnt=0; for(int i=0;i<10;i++) if(h[i]<=reach+30) cnt++;
  cout<<cnt<<"\n"; return 0; }
