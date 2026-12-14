#include <bits/stdc++.h>
using namespace std;
const long long MOD=1000000007;
typedef array<array<long long,3>,3> Mat;
Mat mul(const Mat&A,const Mat&B){ Mat C{};
  for(int i=0;i<3;i++) for(int k=0;k<3;k++) if(A[i][k])
    for(int j=0;j<3;j++) C[i][j]=(C[i][j]+A[i][k]*B[k][j])%MOD;
  return C; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int T; cin>>T;
  Mat base{}; base[0][0]=1; base[0][2]=1; base[1][0]=1; base[2][1]=1;
  while(T--){ long long n; cin>>n;
    if(n<=3){ cout<<1<<"\n"; continue; }
    Mat R{}; for(int i=0;i<3;i++) R[i][i]=1;
    long long e=n-3; Mat B=base;
    while(e){ if(e&1) R=mul(R,B); B=mul(B,B); e>>=1; }
    // 状态向量 (a3,a2,a1)=(1,1,1)
    long long ans=(R[0][0]+R[0][1]+R[0][2])%MOD;
    cout<<ans<<"\n"; }
  return 0; }
