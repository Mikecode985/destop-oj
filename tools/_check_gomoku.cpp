#include <bits/stdc++.h>
using namespace std;
int main(){
    // 5x5，13 白 12 黑，无人五连
    int idx[25]; for(int i=0;i<25;i++) idx[i]=i;
    long long cnt=0;
    // 组合枚举：C(25,13)
    vector<int> comb(13);
    function<void(int,int)> rec = [&](int start,int k){
        if(k==13){
            int b[5][5]={0};
            for(int p: comb) b[p/5][p%5]=1;
            // 检查任意五连（白或黑）
            bool five=false;
            // 行、列
            for(int i=0;i<5 && !five;i++){
                int s=0; for(int j=0;j<5;j++) s+=b[i][j];
                if(s==0||s==5) five=true;
            }
            for(int j=0;j<5 && !five;j++){
                int s=0; for(int i=0;i<5;i++) s+=b[i][j];
                if(s==0||s==5) five=true;
            }
            if(!five){
                int d1=0,d2=0;
                for(int i=0;i<5;i++){ d1+=b[i][i]; d2+=b[i][4-i]; }
                if(d1==0||d1==5||d2==0||d2==5) five=true;
            }
            if(!five) cnt++;
            return;
        }
        for(int i=start;i<=25-(13-k);i++){ comb[k]=idx[i]; rec(i+1,k+1); }
    };
    rec(0,0);
    printf("draw boards %lld\n", cnt);
    return 0;
}
