#include <bits/stdc++.h>
using namespace std;
int main(){ int x; cin>>x; double fee;
  if(x<=150) fee=x*0.4463;
  else if(x<=400) fee=150*0.4463+(x-150)*0.4663;
  else fee=150*0.4463+250*0.4663+(x-400)*0.5663;
  cout<<fixed<<setprecision(1)<<fee<<"\n"; return 0; }
