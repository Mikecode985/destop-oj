#include <bits/stdc++.h>
using namespace std;
int main(){ int N,M; cin>>N>>M; vector<int> terrain(N, 0);
  for(int i=0;i<N;i++){ string s; cin>>s;
    for(int j=0;j<M;j++) if(s[j]=='H') terrain[i]|=1<<j; }
  vector<int> states, pc;
  for(int s=0;s<(1<<M);s++){
    if((s&(s<<1))||(s&(s<<2))) continue;
    states.push_back(s); pc.push_back(__builtin_popcount(s)); }
  int S=states.size();
  vector<vector<int>> compat(S);
  for(int i=0;i<S;i++) for(int j=0;j<S;j++) if(!(states[i]&states[j])) compat[i].push_back(j);
  const int NEG=-1000000;
  // dp[i][a][b]: 第 i 行状态 a, 第 i-1 行状态 b
  vector<vector<int>> dp(S, vector<int>(S, NEG)), nd;
  for(int a=0;a<S;a++){ if(states[a]&terrain[0]) continue;
    dp[a][0]=pc[a]; } // b=0 表示虚拟行(状态0在 states 中索引?) 用索引0? states[0]==0 保证
  // states[0] == 0 因为 s=0 合法且第一个
  for(int i=1;i<N;i++){
    nd.assign(S, vector<int>(S, NEG));
    for(int a=0;a<S;a++){ if(states[a]&terrain[i]) continue;
      for(int b:compat[a]){
        int best=NEG;
        for(int c:compat[b]) if(dp[b][c]>NEG/2 && !(states[a]&states[c])) best=max(best, dp[b][c]);
        if(best>NEG/2) nd[a][b]=best+pc[a];
      } }
    dp=nd;
  }
  int ans=0; for(int a=0;a<S;a++) for(int b=0;b<S;b++) ans=max(ans, dp[a][b]);
  cout<<ans<<"\n"; return 0; }
