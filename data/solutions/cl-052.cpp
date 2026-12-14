#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  string s1,s2; cin>>s1>>s2; int n=s1.size(), m=s2.size();
  vector<int> pi(m, 0);
  for(int i=1;i<m;i++){ int j=pi[i-1];
    while(j>0 && s2[i]!=s2[j]) j=pi[j-1];
    if(s2[i]==s2[j]) j++;
    pi[i]=j; }
  int j=0;
  for(int i=0;i<n;i++){
    while(j>0 && s1[i]!=s2[j]) j=pi[j-1];
    if(s1[i]==s2[j]) j++;
    if(j==m){ cout<<i-m+2<<"\n"; j=pi[j-1]; }
  }
  for(int i=0;i<m;i++) cout<<pi[i]<<" \n"[i==m-1];
  return 0; }
