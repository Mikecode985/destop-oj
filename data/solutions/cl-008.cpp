#include <bits/stdc++.h>
using namespace std;
int val(const string&s){ long long p=1; for(char c:s) p*=c-'A'+1; return (int)(p%47); }
int main(){ string a,b; cin>>a>>b; cout<<(val(a)==val(b)?"GO":"STAY")<<"\n"; return 0; }
