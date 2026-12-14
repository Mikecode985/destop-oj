#include <bits/stdc++.h>
using namespace std;
int main(){ string s; cin>>s; string d; for(char c:s) if(c!='-') d+=c;
  int sum=0; for(int i=0;i<9;i++) sum+=(i+1)*(d[i]-'0');
  int r=sum%11; char code=r==10?'X':'0'+r;
  if(s[12]==code) cout<<"Right\n";
  else { s[12]=code; cout<<s<<"\n"; }
  return 0; }
