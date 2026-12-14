#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> r(n+1); for(int i=1;i<=n;i++) cin>>r[i];
  vector<vector<int>> ch(n+1); vector<bool> hasParent(n+1, false);
  for(int i=0;i<n-1;i++){ int l,k; cin>>l>>k; ch[k].push_back(l); hasParent[l]=true; }
  int root=1; while(hasParent[root]) root++;
  // 迭代后序
  vector<int> order; order.reserve(n);
  vector<int> stk{root};
  while(!stk.empty()){ int u=stk.back(); stk.pop_back(); order.push_back(u);
    for(int v:ch[u]) stk.push_back(v); }
  vector<long long> take(n+1, 0), skip(n+1, 0);
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    take[u]=r[u]; skip[u]=0;
    for(int v:ch[u]){ take[u]+=skip[v]; skip[u]+=max(take[v], skip[v]); } }
  cout<<max(take[root], skip[root])<<"\n"; return 0; }
