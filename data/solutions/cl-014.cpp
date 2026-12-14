#include <bits/stdc++.h>
using namespace std;
int main(){ int l,m; cin>>l>>m; vector<bool> gone(l+1,false);
  for(int i=0;i<m;i++){ int u,v; cin>>u>>v; for(int j=u;j<=v;j++) gone[j]=true; }
  int cnt=0; for(int j=0;j<=l;j++) if(!gone[j]) cnt++;
  cout<<cnt<<"\n"; return 0; }
