#include <bits/stdc++.h>
using namespace std;
int main(){ string s; int k; cin>>s>>k;
  string st;
  for(char c:s){ while(!st.empty() && k>0 && st.back()>c){ st.pop_back(); k--; } st+=c; }
  while(k>0 && !st.empty()){ st.pop_back(); k--; }
  int i=0; while(i+1<(int)st.size() && st[i]=='0') i++;
  cout<<st.substr(i)<<"\n"; return 0; }
