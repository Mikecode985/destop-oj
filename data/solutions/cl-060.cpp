#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int N,M; cin>>N>>M; vector<vector<int>> a(N, vector<int>(M));
  for(auto&row:a) for(auto&x:row) cin>>x;
  // b[i][j] = a[i][j] ^ ((i+j)&1): 相间子棋盘 => b 中同值子矩形
  vector<vector<int>> b(N, vector<int>(M));
  for(int i=0;i<N;i++) for(int j=0;j<M;j++) b[i][j]=a[i][j]^((i+j)&1);
  long long bestSq=0, bestRect=0;
  vector<vector<int>> sq(N, vector<int>(M, 0));
  for(int val=0;val<2;val++){
    vector<int> h(M, 0);
    for(int i=0;i<N;i++){
      for(int j=0;j<M;j++) h[j] = (b[i][j]==val)? h[j]+1 : 0;
      // 单调栈求最大矩形
      vector<int> stk; vector<int> left(M), right(M);
      for(int j=0;j<M;j++){ while(!stk.empty() && h[stk.back()]>=h[j]) stk.pop_back();
        left[j]= stk.empty()? -1 : stk.back(); stk.push_back(j); }
      stk.clear();
      for(int j=M-1;j>=0;j--){ while(!stk.empty() && h[stk.back()]>=h[j]) stk.pop_back();
        right[j]= stk.empty()? M : stk.back(); stk.push_back(j); }
      for(int j=0;j<M;j++){ long long area=1LL*h[j]*(right[j]-left[j]-1);
        bestRect=max(bestRect, area);
        long long side=min((long long)h[j], (long long)(right[j]-left[j]-1));
        bestSq=max(bestSq, side*side); }
    }
  }
  cout<<bestSq<<"\n"<<bestRect<<"\n"; return 0; }
