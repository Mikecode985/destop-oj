#include <bits/stdc++.h>
using namespace std;
int main(){ int n,A,B; cin>>n>>A>>B; vector<int> k(n+1);
  for(int i=1;i<=n;i++) cin>>k[i];
  vector<int> dist(n+1, -1); queue<int> q; dist[A]=0; q.push(A);
  while(!q.empty()){ int u=q.front(); q.pop();
    for(int d : {u+k[u], u-k[u]}) if(d>=1&&d<=n&&dist[d]<0){ dist[d]=dist[u]+1; q.push(d); } }
  cout<<dist[B]<<"\n"; return 0; }
