#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; set<int> s; for(int i=0;i<n;i++){ int x; cin>>x; s.insert(x); }
  cout<<s.size()<<"\n"; bool first=true;
  for(int x:s){ if(!first) cout<<' '; first=false; cout<<x; }
  cout<<"\n"; return 0; }
