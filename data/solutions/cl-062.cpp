#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int N,M; cin>>N>>M;
  vector<vector<pair<int,int>>> ch(N+1);
  for(int i=1;i<=N-M;i++){ int K; cin>>K;
    for(int j=0;j<K;j++){ int A,C; cin>>A>>C; ch[i].push_back({A,C}); } }
  vector<int> pay(N+1, 0);
  for(int i=N-M+1;i<=N;i++) cin>>pay[i];
  const int NEG=-1000000000;
  vector<vector<int>> dp(N+1);
  vector<int> cnt(N+1, 0);
  // 后序
  vector<int> order; vector<int> stk{1};
  while(!stk.empty()){ int u=stk.back(); stk.pop_back(); order.push_back(u);
    for(auto [v,c]:ch[u]) stk.push_back(v); }
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    if(ch[u].empty()){ dp[u]=vector<int>{0, pay[u]}; cnt[u]=1; continue; }
    dp[u]=vector<int>{0}; cnt[u]=0;
    for(auto [v,c]:ch[u]){
      vector<int> nd(cnt[u]+cnt[v]+1, NEG);
      for(int a=0;a<=cnt[u];a++) if(dp[u][a]>NEG/2)
        for(int b=0;b<=cnt[v];b++) if(dp[v][b]>NEG/2)
          nd[a+b]=max(nd[a+b], dp[u][a]+dp[v][b]-(b>0?c:0));
      cnt[u]+=cnt[v]; dp[u]=nd;
    }
  }
  int ans=0; for(int k=cnt[1];k>=0;k--) if(dp[1][k]>=0){ ans=k; break; }
  cout<<ans<<"\n"; return 0; }
