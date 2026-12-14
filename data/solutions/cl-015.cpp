#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<pair<int,int>> a(n);
  for(auto&p:a) cin>>p.first>>p.second;
  sort(a.begin(), a.end(), [](const pair<int,int>&x, const pair<int,int>&y){
    if(x.second!=y.second) return x.second>y.second; return x.first<y.first; });
  int rank=m*3/2; int line=a[rank-1].second; int cnt=0;
  while(cnt<n && a[cnt].second>=line) cnt++;
  cout<<line<<" "<<cnt<<"\n";
  for(int i=0;i<cnt;i++) cout<<a[i].first<<" "<<a[i].second<<"\n";
  return 0; }
