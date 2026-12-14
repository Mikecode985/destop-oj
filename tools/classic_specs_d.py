# -*- coding: utf-8 -*-
"""经典题数据 D：难度 5-7（16 题）。来源见 src。"""

SPECS = []

def S(**kw):
    SPECS.append(kw)

def _budget_input(r, m):
    mains = []
    att_cnt = {}
    rows = []
    for i in range(1, m + 1):
        v = r.randint(0, 1000) * 10
        w = r.randint(1, 5)
        q = 0
        if mains and r.random() < 0.6:
            cand = [x for x in mains if att_cnt.get(x, 0) < 2]
            if cand:
                q = r.choice(cand)
                att_cnt[q] = att_cnt.get(q, 0) + 1
        if q == 0:
            mains.append(i)
        rows.append((v, w, q))
    return '%d %d\n' % (r.randint(0, 3200) * 10, m) + '\n'.join('%d %d %d' % row for row in rows)


def _cable_input(r, N, M):
    ch = [[] for _ in range(N + 1)]
    for i in range(2, N - M + 1):
        ch[r.randint(1, i - 1)].append(i)
    for i in range(N - M + 1, N + 1):
        ch[r.randint(1, N - M)].append(i)
    lines = ['%d %d' % (N, M)]
    for i in range(1, N - M + 1):
        lines.append('%d' % len(ch[i]) + ''.join(' %d %d' % (c, r.randint(0, 10)) for c in ch[i]))
    lines.append(' '.join(str(r.randint(0, 10)) for _ in range(M)))
    return '\n'.join(lines)


S(id='cl-058', src='洛谷 P1064 [NOIP2006 提高组] 金明的预算方案', title='金明的预算方案', diff=5, tags=['动态规划', '分组背包'],
  st='n 元预算买 m 件物品，分主件与附件：买附件必须先买其主件，每个主件至多 2 个附件。每件有价格 v（10 的倍数）与重要度 w（1-5）。不超过 n 元使 sum(v×w) 最大。',
  inp='第一行 n, m（n≤32000, m≤60）；接下来 m 行每行 v, w, q：q=0 表示主件，否则表示所属主件编号。',
  outp='一行一个整数，最大值（不超过 2×10^5）。',
  con='1 ≤ n ≤ 32000，1 ≤ m ≤ 60，0 ≤ v ≤ 10^4（10 的倍数），1 ≤ w ≤ 5，0 ≤ q ≤ m。',
  samples=[('1000 5\n800 2 0\n400 5 1\n300 5 1\n400 3 0\n500 2 0', '2200')],
  gen=lambda r: ['100 1\n100 1 0', '100 2\n50 1 0\n50 1 1', '0 1\n0 1 0'] +
                [_budget_input(r, r.randint(1, 60)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m;
  vector<int> v(m+1), w(m+1), q(m+1);
  for(int i=1;i<=m;i++) cin>>v[i]>>w[i]>>q[i];
  vector<vector<int>> att(m+1);
  for(int i=1;i<=m;i++) if(q[i]) att[q[i]].push_back(i);
  vector<long long> dp(n+1, 0);
  for(int i=1;i<=m;i++){
    if(q[i]) continue;
    vector<pair<int,long long>> choices;
    choices.push_back({v[i], 1LL*v[i]*w[i]});
    if(att[i].size()>=1) choices.push_back({v[i]+v[att[i][0]], 1LL*v[i]*w[i]+1LL*v[att[i][0]]*w[att[i][0]]});
    if(att[i].size()>=2){
      choices.push_back({v[i]+v[att[i][1]], 1LL*v[i]*w[i]+1LL*v[att[i][1]]*w[att[i][1]]});
      choices.push_back({v[i]+v[att[i][0]]+v[att[i][1]], 1LL*v[i]*w[i]+1LL*v[att[i][0]]*w[att[i][0]]+1LL*v[att[i][1]]*w[att[i][1]]});
    }
    for(int j=n;j>=0;j--){
      for(auto [cost,val]:choices) if(j>=cost) dp[j]=max(dp[j], dp[j-cost]+val);
    }
  }
  cout<<dp[n]<<"\n"; return 0; }''')

S(id='cl-059', src='洛谷 P1080 [NOIP2012 提高组] 国王游戏', title='国王游戏', diff=5, tags=['贪心', '高精度'],
  st='国王站队首，n 位大臣排队。每位大臣获得金币 = 排在他前面所有人左手数的乘积 ÷ 他自己右手数（下取整）。重新排列大臣使获奖最多者的金币尽可能少，输出该最小值。',
  inp='第一行 n；第二行国王左右手 a, b；接下来 n 行每行大臣左右手 a, b。',
  outp='一行一个整数（可能非常大）。',
  con='1 ≤ n ≤ 1000，0 < a, b < 10000。',
  samples=[('3\n1 1\n2 3\n7 4\n4 6', '2')],
  gen=lambda r: ['1\n1 1\n1 1', '2\n1 1\n9999 1\n1 9999'] +
                [ (lambda n: '%d\n' % n + '%d %d\n' % (r.randint(1, 9999), r.randint(1, 9999)) +
                    '\n'.join('%d %d' % (r.randint(1, 9999), r.randint(1, 9999)) for _ in range(n)))(r.randint(1, 1000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Big; // base 1e9, little endian
Big fromInt(long long x){ Big b; if(x==0) b.push_back(0); while(x){ b.push_back(x%1000000000); x/=1000000000; } return b; }
void trim(Big&b){ while(b.size()>1 && b.back()==0) b.pop_back(); }
Big mulSmall(const Big&a, int m){ Big c; long long carry=0;
  for(int d:a){ long long cur=1LL*d*m+carry; c.push_back(cur%1000000000); carry=cur/1000000000; }
  while(carry){ c.push_back(carry%1000000000); carry/=1000000000; } trim(c); return c; }
Big divSmall(const Big&a, int m){ Big c(a.size()); long long rem=0;
  for(int i=(int)a.size()-1;i>=0;i--){ long long cur=rem*1000000000+a[i]; c[i]=cur/m; rem=cur%m; }
  trim(c); return c; }
int cmp(const Big&a,const Big&b){ if(a.size()!=b.size()) return a.size()<b.size()?-1:1;
  for(int i=(int)a.size()-1;i>=0;i--) if(a[i]!=b[i]) return a[i]<b[i]?-1:1; return 0; }
string str(const Big&b){ string s=to_string(b.back());
  for(int i=(int)b.size()-2;i>=0;i--){ string t=to_string(b[i]); s+=string(9-t.size(),'0')+t; } return s; }
int main(){ int n; cin>>n; int ka,kb; cin>>ka>>kb;
  vector<pair<int,int>> a(n); for(auto&p:a) cin>>p.first>>p.second;
  sort(a.begin(), a.end(), [](const pair<int,int>&x,const pair<int,int>&y){
    return 1LL*x.first*x.second < 1LL*y.first*y.second; });
  Big prefix=fromInt(ka), best=fromInt(0);
  for(auto [x,y]:a){ Big cur=divSmall(prefix, y); if(cmp(cur,best)>0) best=cur; prefix=mulSmall(prefix, x); }
  cout<<str(best)<<"\n"; return 0; }''')

S(id='cl-060', src='洛谷 P1169 [ZJOI2007] 棋盘制作', title='棋盘制作', diff=5, tags=['动态规划', '单调栈'],
  st='N×M 的 01 矩阵，裁剪一个黑白相间（相邻格不同色）的子棋盘：分别求最大正方形面积与最大矩形面积。',
  inp='第一行 N, M；接下来 N 行每行 M 个 0/1（空格隔开）。',
  outp='两行：最大正方形面积；最大矩形面积。',
  con='1 ≤ N, M ≤ 2000（本地测试最大 600）。',
  samples=[('3 3\n1 0 1\n0 1 0\n1 0 0', '4\n6')],
  gen=lambda r: ['1 1\n0', '2 2\n0 1\n1 0', '2 2\n0 0\n0 0'] +
                [ (lambda N, M: '%d %d\n' % (N, M) + '\n'.join(' '.join(str(r.randint(0, 1)) for _ in range(M)) for _ in range(N)))(r.randint(1, 600), r.randint(1, 600)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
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
  cout<<bestSq<<"\n"<<bestRect<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int N,M; cin>>N>>M; vector<vector<int>> a(N, vector<int>(M));
  for(auto&row:a) for(auto&x:row) cin>>x;
  long long bs=0, br=0;
  for(int i=0;i<N;i++) for(int j=0;j<M;j++)
    for(int i2=i;i2<N;i2++) for(int j2=j;j2<M;j2++){
      bool ok=true;
      for(int x=i;x<=i2&&ok;x++) for(int y=j;y<=j2&&ok;y++){
        if(x>i && a[x][y]==a[x-1][y]) ok=false;
        if(y>j && a[x][y]==a[x][y-1]) ok=false; }
      if(ok){ long long area=1LL*(i2-i+1)*(j2-j+1); br=max(br, area);
        if(i2-i==j2-j) bs=max(bs, area); } }
  cout<<bs<<"\n"<<br<<"\n"; return 0; }''')

S(id='cl-061', src='洛谷 P1220 关路灯', title='关路灯', diff=5, tags=['区间DP'],
  st='一条路上 n 盏灯，位置递增，各有功率。老张在第 c 盏灯旁，速度 1m/s，关灯时间忽略。先关自己这盏，之后可左右走并随时调头。求关完所有灯消耗的最少电量（J）。',
  inp='第一行 n, c；接下来 n 行每行位置与功率（位置单调递增）。',
  outp='一行一个整数，最少功耗。',
  con='1 ≤ n ≤ 50，1 ≤ c ≤ n，1 ≤ Wi ≤ 100，1 ≤ 位置 ≤ 100。',
  samples=[('5 3\n2 10\n3 20\n5 20\n6 30\n8 10', '270')],
  gen=lambda r: ['1 1\n1 1', '2 1\n1 1\n2 1', '2 2\n1 5\n3 1'] +
                [ (lambda n: '%d %d\n' % (n, r.randint(1, n)) + '\n'.join('%d %d' % (i+1, r.randint(1, 100)) for i in range(n)))(r.randint(1, 50)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,c; cin>>n>>c; vector<int> pos(n+1), w(n+1);
  for(int i=1;i<=n;i++) cin>>pos[i]>>w[i];
  vector<int> pre(n+1, 0); for(int i=1;i<=n;i++) pre[i]=pre[i-1]+w[i];
  const long long INF=LLONG_MAX/4;
  vector<vector<array<long long,2>>> dp(n+1, vector<array<long long,2>>(n+1, {INF, INF}));
  dp[c][c][0]=dp[c][c][1]=0;
  auto remain=[&](int l,int r){ return pre[n]-(pre[r]-pre[l-1]); };
  for(int len=2;len<=n;len++)
    for(int l=1;l+len-1<=n;l++){ int r=l+len-1;
      // 站在 l：上一步区间 [l+1,r]，人在 l+1(0) 或 r(1)
      if(l+1<=r){
        dp[l][r][0]=min(dp[l+1][r][0]+1LL*(pos[l+1]-pos[l])*remain(l+1,r),
                        dp[l+1][r][1]+1LL*(pos[r]-pos[l])*remain(l+1,r));
        dp[l][r][1]=min(dp[l][r-1][0]+1LL*(pos[r]-pos[l])*remain(l,r-1),
                        dp[l][r-1][1]+1LL*(pos[r]-pos[r-1])*remain(l,r-1));
      }
    }
  cout<<min(dp[1][n][0], dp[1][n][1])<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int n,c; vector<int> pos, w; long long best=LLONG_MAX;
void dfs(int l,int r,int at,long long cost){
  if(l==1&&r==n){ best=min(best, cost); return; }
  int remain=0; for(int i=1;i<l;i++) remain+=w[i]; for(int i=r+1;i<=n;i++) remain+=w[i];
  if(l>1) dfs(l-1, r, l-1, cost+1LL*abs(pos[at]-pos[l-1])*remain);
  if(r<n) dfs(l, r+1, r+1, cost+1LL*abs(pos[at]-pos[r+1])*remain); }
int main(){ cin>>n>>c; pos.resize(n+1); w.resize(n+1);
  for(int i=1;i<=n;i++) cin>>pos[i]>>w[i];
  dfs(c,c,c,0); cout<<best<<"\n"; return 0; }''')

S(id='cl-062', src='洛谷 P1273 有线电视网', title='有线电视网', diff=5, tags=['树形DP', '背包'],
  st='转播网是树：根 1 为现场，叶子为用户（编号 N-M+1..N），内部为转播站。每条边有传输费用，每个用户愿付一笔钱。选择给哪些用户供信号，使不亏本前提下观看用户最多，输出最大用户数。',
  inp='第一行 N, M（2≤N≤3000, 1≤M≤N-1）；接下来 N-M 行：第 i 行 K 后接 K 对 (A, C) 表示转播站 i 下接结点 A 费用 C；最后一行 M 个整数为各用户愿付钱数。',
  outp='一行一个整数，最大用户数。',
  con='2 ≤ N ≤ 3000，单次费用与用户付费均不超过 10。',
  samples=[('5 3\n2 2 2 5 3\n2 3 2 4 3\n3 4 2', '2'),
           ('5 3\n2 2 2 5 3\n2 3 2 4 3\n4 4 2', '3'),
           ('9 6\n3 2 2 3 2 9 3\n2 4 2 5 2\n3 6 2 7 2 8 2\n4 3 3 3 1 1', '5')],
  gen=lambda r: [(lambda N: _cable_input(r, N, r.randint(1, N - 1)))(r.randint(2, 300)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int N,M; cin>>N>>M;
  vector<vector<pair<int,int>>> ch(N+1);
  for(int i=1;i<=N-M;i++){ int K; cin>>K;
    for(int j=0;j<K;j++){ int A,C; cin>>A>>C; ch[i].push_back({A,C}); } }
  vector<int> pay(N+1, 0);
  for(int i=N-M+1;i<=N;i++) cin>>pay[i];
  const int NEG=-1000000000;
  vector<vector<int>> dp(N+1);
  vector<int> cnt(N+1, 0);
  // 后序
  vector<int> order; vector<int> stk{1};
  while(!stk.empty()){ int u=stk.back(); stk.pop_back(); order.push_back(u);
    for(auto [v,c]:ch[u]) stk.push_back(v); }
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    if(ch[u].empty()){ dp[u]=vector<int>{0, pay[u]}; cnt[u]=1; continue; }
    dp[u]=vector<int>{0}; cnt[u]=0;
    for(auto [v,c]:ch[u]){
      vector<int> nd(cnt[u]+cnt[v]+1, NEG);
      for(int a=0;a<=cnt[u];a++) if(dp[u][a]>NEG/2)
        for(int b=0;b<=cnt[v];b++) if(dp[v][b]>NEG/2)
          nd[a+b]=max(nd[a+b], dp[u][a]+dp[v][b]-(b>0?c:0));
      cnt[u]+=cnt[v]; dp[u]=nd;
    }
  }
  int ans=0; for(int k=cnt[1];k>=0;k--) if(dp[1][k]>=0){ ans=k; break; }
  cout<<ans<<"\n"; return 0; }''')

S(id='cl-063', src='洛谷 P1433 吃奶酪', title='吃奶酪', diff=5, tags=['状压DP', '几何'],
  st='房间 n 块奶酪坐标已知，老鼠从 (0,0) 出发吃完所有奶酪，求最少跑动距离，保留 2 位小数。',
  inp='第一行 n（1≤n≤15）；接下来 n 行每行两个实数 xi, yi（小数点后最多 3 位，绝对值≤200）。',
  outp='一行一个实数，保留 2 位小数。',
  con='1 ≤ n ≤ 15，|xi|, |yi| ≤ 200。',
  samples=[('4\n1 1\n1 -1\n-1 1\n-1 -1', '7.41')],
  gen=lambda r: ['1\n0 0', '2\n1 0\n2 0', '3\n0.5 0.5\n-0.5 0.5\n0 -1'] +
                [ (lambda n: '%d\n' % n + '\n'.join('%.3f %.3f' % (r.uniform(-200, 200), r.uniform(-200, 200)) for _ in range(n)))(r.randint(1, 15)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<double> x(n), y(n);
  for(int i=0;i<n;i++) cin>>x[i]>>y[i];
  vector<vector<double>> d(n, vector<double>(n));
  vector<double> d0(n);
  for(int i=0;i<n;i++){ d0[i]=hypot(x[i], y[i]);
    for(int j=0;j<n;j++) d[i][j]=hypot(x[i]-x[j], y[i]-y[j]); }
  int full=1<<n; const double INF=1e18;
  vector<vector<double>> dp(full, vector<double>(n, INF));
  for(int i=0;i<n;i++) dp[1<<i][i]=d0[i];
  for(int mask=1;mask<full;mask++)
    for(int i=0;i<n;i++) if(mask>>i&1 && dp[mask][i]<INF/2)
      for(int j=0;j<n;j++) if(!(mask>>j&1))
        dp[mask|1<<j][j]=min(dp[mask|1<<j][j], dp[mask][i]+d[i][j]);
  double best=INF; for(int i=0;i<n;i++) best=min(best, dp[full-1][i]);
  cout<<fixed<<setprecision(2)<<best<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int n; vector<double> x, y; double best=1e18;
void dfs(int mask,int last,double cost){
  if(mask==(1<<n)-1){ best=min(best, cost); return; }
  for(int j=0;j<n;j++) if(!(mask>>j&1)){
    double d = last<0 ? hypot(x[j], y[j]) : hypot(x[j]-x[last], y[j]-y[last]);
    dfs(mask|1<<j, j, cost+d); } }
int main(){ cin>>n; x.resize(n); y.resize(n);
  for(int i=0;i<n;i++) cin>>x[i]>>y[i];
  dfs(0,-1,0); cout<<fixed<<setprecision(2)<<best<<"\n"; return 0; }''')

S(id='cl-064', src='洛谷 P1439 两个排列的最长公共子序列', title='排列的最长公共子序列', diff=5, tags=['LIS', '映射'],
  st='给出 1..n 的两个排列 P1, P2，求最长公共子序列长度。',
  inp='第一行 n；接下来两行各 n 个数，为 1..n 的排列。',
  outp='一行一个整数。',
  con='1 ≤ n ≤ 10^5（本地测试最大 10^5；对拍用 n≤2000）。',
  samples=[('5\n3 2 1 4 5\n1 2 3 4 5', '3')],
  gen=lambda r: ['1\n1\n1', '3\n1 2 3\n3 2 1'] +
                [ (lambda n: '%d\n' % n + ' '.join(map(str, r.sample(range(1, n+1), n))) + '\n' + ' '.join(map(str, r.sample(range(1, n+1), n))))(r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> p(n), pos(n+1);
  for(auto&x:p) cin>>x;
  for(int i=0;i<n;i++){ int v; cin>>v; pos[v]=i; }
  vector<int> tails;
  for(int x:p){ int v=pos[x];
    auto it=lower_bound(tails.begin(), tails.end(), v);
    if(it==tails.end()) tails.push_back(v); else *it=v; }
  cout<<tails.size()<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> a(n), b(n);
  for(auto&x:a) cin>>x; for(auto&x:b) cin>>x;
  vector<int> dp(n+1, 0);
  for(int i=0;i<n;i++){ int prev=0;
    for(int j=0;j<n;j++){ int tmp=dp[j+1];
      dp[j+1]= a[i]==b[j] ? prev+1 : max(dp[j+1], dp[j]);
      prev=tmp; } }
  cout<<dp[n]<<"\n"; return 0; }''')

S(id='cl-065', src='洛谷 P3379 【模板】最近公共祖先（LCA）', title='LCA 模板', diff=5, tags=['树', '倍增', '模板'],
  st='有根多叉树，M 个询问求两点最近公共祖先（a 可能等于 b）。',
  inp='第一行 N, M, S（根）；接下来 N-1 行每行 x, y 表示边；再 M 行每行 a, b 询问。',
  outp='M 行，每行一个正整数。',
  con='1 ≤ N, M ≤ 5×10^5（本地测试最大 10^5）。',
  samples=[('5 5 4\n3 1\n2 4\n5 1\n1 4\n2 4\n3 2\n3 5\n1 2\n4 5', '4\n4\n1\n4\n4')],
  gen=lambda r: ['1 1 1\n1 1', '2 2 1\n1 2\n1 2\n2 2'] +
                [ (lambda n, m: '%d %d %d\n' % (n, m, r.randint(1, n)) +
                    '\n'.join('%d %d' % (i+1, r.randint(1, i)) for i in range(1, n)) + '\n' +
                    '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, n)) for _ in range(m)))(r.randint(1, 100000), r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s; cin>>n>>m>>s;
  vector<vector<int>> g(n+1);
  for(int i=0;i<n-1;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  const int LOG=18;
  vector<vector<int>> up(LOG, vector<int>(n+1, 0));
  vector<int> dep(n+1, 0), order; order.reserve(n);
  vector<char> vis(n+1, 0);
  queue<int> q; q.push(s); vis[s]=1; up[0][s]=s;
  while(!q.empty()){ int u=q.front(); q.pop(); order.push_back(u);
    for(int v:g[u]) if(!vis[v]){ vis[v]=1; up[0][v]=u; dep[v]=dep[u]+1; q.push(v); } }
  for(int k=1;k<LOG;k++) for(int u=1;u<=n;u++) up[k][u]=up[k-1][up[k-1][u]];
  auto lca=[&](int a,int b){
    if(dep[a]<dep[b]) swap(a,b);
    int diff=dep[a]-dep[b];
    for(int k=0;k<LOG;k++) if(diff>>k&1) a=up[k][a];
    if(a==b) return a;
    for(int k=LOG-1;k>=0;k--) if(up[k][a]!=up[k][b]){ a=up[k][a]; b=up[k][b]; }
    return up[0][a]; };
  while(m--){ int a,b; cin>>a>>b; cout<<lca(a,b)<<"\n"; }
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s; cin>>n>>m>>s; vector<vector<int>> g(n+1);
  for(int i=0;i<n-1;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  vector<int> par(n+1, 0), dep(n+1, 0); vector<char> vis(n+1, 0);
  queue<int> q; q.push(s); vis[s]=1;
  while(!q.empty()){ int u=q.front(); q.pop();
    for(int v:g[u]) if(!vis[v]){ vis[v]=1; par[v]=u; dep[v]=dep[u]+1; q.push(v); } }
  while(m--){ int a,b; cin>>a>>b;
    while(dep[a]>dep[b]) a=par[a];
    while(dep[b]>dep[a]) b=par[b];
    while(a!=b){ a=par[a]; b=par[b]; }
    cout<<a<<"\n"; }
  return 0; }''')

S(id='cl-066', src='洛谷 P3386 【模板】二分图最大匹配', title='二分图最大匹配模板', diff=5, tags=['二分图', '匈牙利', '模板'],
  st='左部 n 点右部 m 点 e 条边（可能有重边），求最大匹配边数。',
  inp='第一行 n, m, e；接下来 e 行每行 u, v（左 u 右 v）。',
  outp='一行一个整数。',
  con='1 ≤ n, m ≤ 500，1 ≤ e ≤ 5×10^4。',
  samples=[('1 1 1\n1 1', '1'), ('4 2 7\n3 1\n1 2\n3 2\n1 1\n4 2\n4 1\n1 1', '2')],
  gen=lambda r: ['1 1 0', '2 2 2\n1 1\n2 1', '3 3 3\n1 1\n2 2\n3 3'] +
                [ (lambda n, m, e: '%d %d %d\n' % (n, m, e) + '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, m)) for _ in range(e)))(r.randint(1, 500), r.randint(1, 500), r.randint(0, 50000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int n,m; vector<vector<int>> g; vector<int> matchR; vector<char> used;
bool dfs(int u){ for(int v:g[u]) if(!used[v]){ used[v]=1;
    if(matchR[v]==0 || dfs(matchR[v])){ matchR[v]=u; return true; } }
  return false; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int e; cin>>n>>m>>e; g.assign(n+1, {});
  for(int i=0;i<e;i++){ int u,v; cin>>u>>v; g[u].push_back(v); }
  matchR.assign(m+1, 0); int ans=0;
  for(int u=1;u<=n;u++){ used.assign(m+1, 0); if(dfs(u)) ans++; }
  cout<<ans<<"\n"; return 0; }''')

S(id='cl-067', src='洛谷 P3384 【模板】重链剖分 / 树链剖分', title='树链剖分模板', diff=6, tags=['树剖', '线段树', '模板'],
  st='带点权树，四种操作：1 x y z 路径加；2 x y 路径和；3 x z 子树加；4 x 子树和。所有输出对 P 取模。',
  inp='第一行 N, M, R, P；第二行 N 个非负整数点权；接下来 N-1 行边；再 M 行操作。',
  outp='若干行，操作 2/4 的结果 mod P。',
  con='1 ≤ N, M ≤ 10^5（本地测试最大 5×10^4），1 ≤ P ≤ 2^30，输入均在 int 范围。',
  samples=[('5 5 2 24\n7 3 7 8 0\n1 2\n1 5\n3 1\n4 1\n3 4 2\n3 2 2\n4 5\n1 5 1 3\n2 1 3', '2\n21')],
  gen=lambda r: ['1 1 1 7\n5\n4 1', '2 2 1 100\n1 2\n1 2\n2 1 2'] +
                [ (lambda n, m: '%d %d %d %d\n' % (n, m, r.randint(1, n), r.randint(1, 1000)) +
                    ' '.join(str(r.randint(0, 1000)) for _ in range(n)) + '\n' +
                    '\n'.join('%d %d' % (i+1, r.randint(1, i)) for i in range(1, n)) + '\n' +
                    '\n'.join((lambda t: (
                      '1 %d %d %d' % (r.randint(1, n), r.randint(1, n), r.randint(0, 100)) if t==1 else
                      '2 %d %d' % (r.randint(1, n), r.randint(1, n)) if t==2 else
                      '3 %d %d' % (r.randint(1, n), r.randint(0, 100)) if t==3 else
                      '4 %d' % r.randint(1, n)))(r.randint(1, 4)) for _ in range(m))
                  )(r.randint(1, 50000), r.randint(1, 50000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int n, P; vector<vector<int>> g;
vector<int> par, dep, sz, heavy, head, dfn, rdfn, w;
vector<long long> tr, lz;
void build(int o,int l,int r){ if(l==r){ tr[o]=w[rdfn[l]]%P; return; }
  int mid=(l+r)/2; build(o*2,l,mid); build(o*2+1,mid+1,r); tr[o]=(tr[o*2]+tr[o*2+1])%P; }
void push(int o,int l,int r){ if(lz[o]){ int mid=(l+r)/2;
  tr[o*2]=(tr[o*2]+lz[o]*(mid-l+1))%P; lz[o*2]=(lz[o*2]+lz[o])%P;
  tr[o*2+1]=(tr[o*2+1]+lz[o]*(r-mid))%P; lz[o*2+1]=(lz[o*2+1]+lz[o])%P; lz[o]=0; } }
void upd(int o,int l,int r,int ql,int qr,long long k){
  if(ql<=l&&r<=qr){ tr[o]=(tr[o]+k*(r-l+1))%P; lz[o]=(lz[o]+k)%P; return; }
  push(o,l,r); int mid=(l+r)/2;
  if(ql<=mid) upd(o*2,l,mid,ql,qr,k);
  if(qr>mid) upd(o*2+1,mid+1,r,ql,qr,k);
  tr[o]=(tr[o*2]+tr[o*2+1])%P; }
long long qry(int o,int l,int r,int ql,int qr){
  if(ql<=l&&r<=qr) return tr[o];
  push(o,l,r); int mid=(l+r)/2; long long s=0;
  if(ql<=mid) s+=qry(o*2,l,mid,ql,qr);
  if(qr>mid) s+=qry(o*2+1,mid+1,r,ql,qr);
  return s%P; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m, root; cin>>n>>m>>root>>P;
  w.resize(n+1); for(int i=1;i<=n;i++) cin>>w[i];
  g.assign(n+1, {});
  for(int i=0;i<n-1;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  par.assign(n+1,0); dep.assign(n+1,0); sz.assign(n+1,1); heavy.assign(n+1,0);
  vector<int> order; order.reserve(n); vector<char> vis(n+1,0);
  queue<int> q; q.push(root); vis[root]=1;
  while(!q.empty()){ int u=q.front(); q.pop(); order.push_back(u);
    for(int v:g[u]) if(!vis[v]){ vis[v]=1; par[v]=u; dep[v]=dep[u]+1; q.push(v); } }
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    if(par[u]) sz[par[u]]+=sz[u];
    for(int v:g[u]) if(v!=par[u] && (heavy[u]==0 || sz[v]>sz[heavy[u]])) heavy[u]=v; }
  head.assign(n+1,0); dfn.assign(n+1,0); rdfn.assign(n+1,0);
  int timer=0;
  vector<pair<int,int>> stk{{root, root}};
  while(!stk.empty()){ auto [u,h]=stk.back(); stk.pop_back();
    for(int x=u; x; x=heavy[x]){ head[x]=h; dfn[x]=++timer; rdfn[timer]=x;
      for(int v:g[x]) if(v!=par[x] && v!=heavy[x]) stk.push_back({v, v}); } }
  tr.assign(4*n+4, 0); lz.assign(4*n+4, 0); build(1,1,n);
  auto pathUpd=[&](int x,int y,long long k){ k%=P;
    while(head[x]!=head[y]){ if(dep[head[x]]<dep[head[y]]) swap(x,y);
      upd(1,1,n,dfn[head[x]],dfn[x],k); x=par[head[x]]; }
    if(dep[x]>dep[y]) swap(x,y); upd(1,1,n,dfn[x],dfn[y],k); };
  auto pathQry=[&](int x,int y){ long long s=0;
    while(head[x]!=head[y]){ if(dep[head[x]]<dep[head[y]]) swap(x,y);
      s+=qry(1,1,n,dfn[head[x]],dfn[x]); x=par[head[x]]; }
    if(dep[x]>dep[y]) swap(x,y); s+=qry(1,1,n,dfn[x],dfn[y]); return s%P; };
  while(m--){ int op; cin>>op;
    if(op==1){ int x,y; long long z; cin>>x>>y>>z; pathUpd(x,y,z); }
    else if(op==2){ int x,y; cin>>x>>y; cout<<pathQry(x,y)<<"\n"; }
    else if(op==3){ int x; long long z; cin>>x>>z; upd(1,1,n,dfn[x],dfn[x]+sz[x]-1,z%P); }
    else { int x; cin>>x; cout<<qry(1,1,n,dfn[x],dfn[x]+sz[x]-1)<<"\n"; } }
  return 0; }''')

S(id='cl-068', src='洛谷 P3376 【模板】网络最大流', title='网络最大流模板', diff=6, tags=['网络流', 'Dinic', '模板'],
  st='有向网络图与源汇，求最大流。',
  inp='第一行 n, m, s, t；接下来 m 行每行 u, v, w 表示容量 w 的有向边。',
  outp='一行一个整数，最大流。',
  con='1 ≤ n ≤ 200，1 ≤ m ≤ 5000，0 ≤ w < 2^31，s ≠ t。',
  samples=[('4 5 4 3\n4 2 30\n4 3 20\n2 3 20\n2 1 30\n1 3 30', '50')],
  gen=lambda r: ['2 0 1 2', '2 1 1 2\n1 2 5', '2 2 1 2\n1 2 3\n1 2 4'] +
                [ (lambda n, m: '%d %d %d %d\n' % (n, m, 1, n) + '\n'.join('%d %d %d' % (r.randint(1, n), r.randint(1, n), r.randint(0, 10**6)) for _ in range(m)))(r.randint(2, 200), r.randint(0, 5000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
struct Dinic{
  struct E{ int to; long long cap; int rev; };
  vector<vector<E>> g; vector<int> level, iter;
  Dinic(int n): g(n), level(n), iter(n) {}
  void add(int u,int v,long long c){ g[u].push_back({v,c,(int)g[v].size()}); g[v].push_back({u,0,(int)g[u].size()-1}); }
  bool bfs(int s,int t){ fill(level.begin(), level.end(), -1); queue<int> q; level[s]=0; q.push(s);
    while(!q.empty()){ int u=q.front(); q.pop();
      for(auto&e:g[u]) if(e.cap>0 && level[e.to]<0){ level[e.to]=level[u]+1; q.push(e.to); } }
    return level[t]>=0; }
  long long dfs(int u,int t,long long f){ if(u==t) return f;
    for(int &i=iter[u]; i<(int)g[u].size(); i++){ E&e=g[u][i];
      if(e.cap>0 && level[e.to]==level[u]+1){ long long d=dfs(e.to,t,min(f,e.cap));
        if(d>0){ e.cap-=d; g[e.to][e.rev].cap+=d; return d; } } }
    return 0; }
  long long maxflow(int s,int t){ long long flow=0;
    while(bfs(s,t)){ fill(iter.begin(), iter.end(), 0);
      long long f; while((f=dfs(s,t,LLONG_MAX/4))>0) flow+=f; }
    return flow; }
};
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s,t; cin>>n>>m>>s>>t; Dinic din(n+1);
  if(s==t){ cout<<0<<"\n"; return 0; }
  for(int i=0;i<m;i++){ int u,v; long long w; cin>>u>>v>>w; din.add(u,v,w); }
  cout<<din.maxflow(s,t)<<"\n"; return 0; }''')

S(id='cl-069', src='洛谷 P2704 [NOI2001] 炮兵阵地', title='炮兵阵地', diff=6, tags=['状压DP'],
  st='N×M 地图（H 山地 P 平原），平原可放炮兵。炮兵攻击范围为横向左右各两格、纵向上下各两格（不受地形影响）。任何两支炮兵不能互相攻击，求最多摆放数。',
  inp='第一行 N, M（1≤N≤100, 1≤M≤10）；接下来 N 行每行 M 个字符 P/H。',
  outp='一行一个整数。',
  con='1 ≤ N ≤ 100，1 ≤ M ≤ 10。',
  samples=[('5 4\nPHPP\nPPHH\nPPPP\nPHPP\nPHHP', '6')],
  gen=lambda r: ['1 1\nP', '1 1\nH', '1 10\nPPPPPPPPPP', '3 3\nPPP\nPPP\nPPP'] +
                [ (lambda N, M: '%d %d\n' % (N, M) + '\n'.join(''.join(r.choice('PH') for _ in range(M)) for _ in range(N)))(r.randint(1, 100), r.randint(1, 10)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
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
  cout<<ans<<"\n"; return 0; }''')

S(id='cl-070', src='洛谷 P3388 【模板】割点', title='割点模板', diff=6, tags=['图论', 'Tarjan', '模板'],
  st='无向图（不一定连通）求割点：第一行个数，第二行升序编号。',
  inp='第一行 n, m；接下来 m 行每行 x, y。',
  outp='第一行割点个数；第二行升序编号（空格隔开）。',
  con='1 ≤ n ≤ 2×10^4，1 ≤ m ≤ 10^5。',
  samples=[('6 7\n1 2\n1 3\n1 4\n2 5\n3 5\n4 5\n5 6', '1\n5')],
  gen=lambda r: ['1 0', '2 1\n1 2', '3 2\n1 2\n2 3', '4 4\n1 2\n2 3\n3 1\n3 4'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, n)) for _ in range(m)))(r.randint(1, 20000), r.randint(0, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int n,m; vector<vector<int>> g; vector<int> dfn, low; vector<char> cut; int timer=0;
void tarjan(int u,int root){ dfn[u]=low[u]=++timer; int child=0;
  for(int v:g[u]){
    if(!dfn[v]){ child++; tarjan(v, root); low[u]=min(low[u], low[v]);
      if(u!=root && low[v]>=dfn[u]) cut[u]=1; }
    else low[u]=min(low[u], dfn[v]); }
  if(u==root && child>=2) cut[u]=1; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  cin>>n>>m; g.assign(n+1, {}); dfn.assign(n+1, 0); low.assign(n+1, 0); cut.assign(n+1, 0);
  for(int i=0;i<m;i++){ int x,y; cin>>x>>y; if(x==y) continue; g[x].push_back(y); g[y].push_back(x); }
  for(int i=1;i<=n;i++) if(!dfn[i]) tarjan(i, i);
  vector<int> ans; for(int i=1;i<=n;i++) if(cut[i]) ans.push_back(i);
  cout<<ans.size()<<"\n";
  for(size_t i=0;i<ans.size();i++) cout<<ans[i]<<" \n"[i+1==ans.size()];
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<vector<int>> g(n+1);
  for(int i=0;i<m;i++){ int x,y; cin>>x>>y; if(x==y) continue; g[x].push_back(y); g[y].push_back(x); }
  auto comps=[&](int ban){ vector<char> vis(n+1, 0); int c=0;
    for(int s=1;s<=n;s++){ if(s==ban||vis[s]) continue; c++;
      queue<int> q; q.push(s); vis[s]=1;
      while(!q.empty()){ int u=q.front(); q.pop();
        for(int v:g[u]) if(v!=ban && !vis[v]){ vis[v]=1; q.push(v); } } }
    return c; };
  int base=comps(0); vector<int> ans;
  for(int u=1;u<=n;u++) if(comps(u)>base) ans.push_back(u);
  cout<<ans.size()<<"\n";
  for(size_t i=0;i<ans.size();i++) cout<<ans[i]<<" \n"[i+1==ans.size()];
  return 0; }''')

def _treap_ops(r):
    vals = [-1000, 1000] + [r.randint(-999, 999) for _ in range(498)]
    ops = [(1, v) for v in vals]
    present = list(vals)
    for _ in range(400):
        t = r.randint(1, 6)
        if t == 1:
            v = r.randint(-999, 999); ops.append((1, v)); present.append(v)
        elif t == 2:
            cand = [v for v in present if v not in (-1000, 1000)]
            if cand:
                v = r.choice(cand); ops.append((2, v)); present.remove(v)
        elif t == 3:
            ops.append((3, r.randint(-1000, 1000)))
        elif t == 4:
            ops.append((4, r.randint(1, len(present))))
        elif t == 5:
            ops.append((5, r.randint(-999, 1000)))
        else:
            ops.append((6, r.randint(-1000, 999)))
    return ops


S(id='cl-071', src='洛谷 P3369 【模板】普通平衡树', title='普通平衡树模板', diff=6, tags=['平衡树', '模板'],
  st='维护可重集合：1 插入 x；2 删除一个 x；3 查询比 x 小的数的个数+1（排名）；4 查询第 x 小的数；5 查询 x 的前驱（小于 x 的最大数）；6 查询 x 的后继（大于 x 的最小数）。操作 3/5/6 不保证 x 存在；4/5/6 保证答案存在。',
  inp='第一行 n；接下来 n 行每行 opt, x。',
  outp='对操作 3/4/5/6 各输出一行答案。',
  con='1 ≤ n ≤ 10^5，|x| ≤ 10^7。',
  samples=[('10\n1 106465\n4 1\n1 317721\n1 460929\n1 644985\n1 84185\n1 89851\n6 81968\n1 492737\n5 493598', '106465\n84185\n492737')],
  gen=lambda r: ['6\n1 1\n1 1\n1 1\n2 1\n3 1\n4 1', '6\n1 5\n1 3\n5 5\n6 3\n3 4\n4 2'] +
                [(lambda ops: '%d\n' % len(ops) + '\n'.join('%d %d' % o for o in ops))(_treap_ops(r)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
mt19937 rng(123456789);
struct Node{ int l, r, key, pri, cnt, sz; };
vector<Node> t; int root=0;
int newNode(int key){ t.push_back({0,0,key,(int)rng(),1,1}); return (int)t.size()-1; }
void pull(int x){ t[x].sz=t[x].cnt+t[t[x].l].sz+t[t[x].r].sz; }
void split(int x,int key,int &a,int &b){ // a: <key, b: >=key
  if(!x){ a=b=0; return; }
  if(t[x].key<key){ a=x; split(t[x].r, key, t[x].r, b); pull(x); }
  else { b=x; split(t[x].l, key, a, t[x].l); pull(x); } }
int merge(int a,int b){ if(!a||!b) return a+b;
  if(t[a].pri<t[b].pri){ t[a].r=merge(t[a].r, b); pull(a); return a; }
  t[b].l=merge(a, t[b].l); pull(b); return b; }
void insert(int key){ int a,b; split(root, key, a, b);
  int c,d; split(b, key+1, c, d);
  if(c) { t[c].cnt++; pull(c); } else c=newNode(key);
  root=merge(merge(a,c), d); }
void erase(int key){ int a,b; split(root, key, a, b);
  int c,d; split(b, key+1, c, d);
  if(c){ if(t[c].cnt>1){ t[c].cnt--; pull(c); } else c=0; }
  root=merge(merge(a,c), d); }
int rankOf(int key){ int a,b; split(root, key, a, b); int r=t[a].sz+1; root=merge(a,b); return r; }
int kth(int k){ int x=root;
  while(x){ if(k<=t[t[x].l].sz) x=t[x].l;
    else if(k<=t[t[x].l].sz+t[x].cnt) return t[x].key;
    else { k-=t[t[x].l].sz+t[x].cnt; x=t[x].r; } }
  return 0; }
int pred(int key){ int x=root, ans=INT_MIN;
  while(x){ if(t[x].key<key){ ans=t[x].key; x=t[x].r; } else x=t[x].l; } return ans; }
int succ(int key){ int x=root, ans=INT_MAX;
  while(x){ if(t[x].key>key){ ans=t[x].key; x=t[x].l; } else x=t[x].r; } return ans; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  t.push_back({0,0,0,0,0,0}); // 0 号空节点
  int n; cin>>n;
  while(n--){ int op,x; cin>>op>>x;
    if(op==1) insert(x);
    else if(op==2) erase(x);
    else if(op==3) cout<<rankOf(x)<<"\n";
    else if(op==4) cout<<kth(x)<<"\n";
    else if(op==5) cout<<pred(x)<<"\n";
    else cout<<succ(x)<<"\n"; }
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; multiset<int> s;
  while(n--){ int op,x; cin>>op>>x;
    if(op==1) s.insert(x);
    else if(op==2){ auto it=s.find(x); if(it!=s.end()) s.erase(it); }
    else if(op==3){ int c=0; for(int v:s) if(v<x) c++; cout<<c+1<<"\n"; }
    else if(op==4){ auto it=s.begin(); advance(it, x-1); cout<<*it<<"\n"; }
    else if(op==5){ auto it=s.lower_bound(x); --it; cout<<*it<<"\n"; }
    else { auto it=s.upper_bound(x); cout<<*it<<"\n"; } }
  return 0; }''')

S(id='cl-072', src='洛谷 P3834 【模板】可持久化线段树 2（静态区间第 k 小）', title='主席树模板', diff=7, tags=['可持久化', '线段树', '模板'],
  st='给定序列 a，m 个询问每次求闭区间 [l,r] 内第 k 小的值。',
  inp='第一行 n, m；第二行 n 个整数 ai；接下来 m 行每行 l, r, k。',
  outp='m 行，每行一个整数。',
  con='1 ≤ n, m ≤ 2×10^5（本地测试最大 10^5），0 ≤ ai ≤ 10^9，1 ≤ k ≤ r-l+1。',
  samples=[('5 5\n25957 6405 15770 26287 26465\n2 2 1\n3 4 1\n4 5 1\n1 2 2\n4 4 1', '6405\n15770\n26287\n25957\n26287')],
  gen=lambda r: ['1 1\n5\n1 1 1', '3 3\n3 1 2\n1 3 2\n2 3 1\n1 1 1'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + ' '.join(str(r.randint(0, 10**9)) for _ in range(n)) + '\n' +
                    '\n'.join((lambda a, b: '%d %d %d' % (a, b, r.randint(1, b-a+1)))(*sorted((r.randint(1, n), r.randint(1, n)))) for _ in range(m))
                  )(r.randint(1, 100000), r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
struct Node{ int l, r, cnt; };
vector<Node> tr; vector<int> roots;
int build(int l,int r){ int id=tr.size(); tr.push_back({0,0,0});
  if(l<r){ int mid=(l+r)/2; tr[id].l=build(l,mid); tr[id].r=build(mid+1,r); }
  return id; }
int update(int prev,int l,int r,int pos){ int id=tr.size(); tr.push_back(tr[prev]); tr[id].cnt++;
  if(l<r){ int mid=(l+r)/2;
    if(pos<=mid) tr[id].l=update(tr[prev].l,l,mid,pos);
    else tr[id].r=update(tr[prev].r,mid+1,r,pos); }
  return id; }
int query(int u,int v,int l,int r,int k){ if(l==r) return l;
  int mid=(l+r)/2; int lc=tr[tr[v].l].cnt-tr[tr[u].l].cnt;
  if(k<=lc) return query(tr[u].l, tr[v].l, l, mid, k);
  return query(tr[u].r, tr[v].r, mid+1, r, k-lc); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> vals=a; sort(vals.begin(), vals.end()); vals.erase(unique(vals.begin(), vals.end()), vals.end());
  int M=vals.size();
  tr.reserve((n+1)*20); roots.assign(n+1, 0);
  roots[0]=build(1, M);
  for(int i=1;i<=n;i++){ int pos=lower_bound(vals.begin(), vals.end(), a[i-1])-vals.begin()+1;
    roots[i]=update(roots[i-1], 1, M, pos); }
  while(m--){ int l,r,k; cin>>l>>r>>k;
    int idx=query(roots[l-1], roots[r], 1, M, k);
    cout<<vals[idx-1]<<"\n"; }
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<int> a(n); for(auto&x:a) cin>>x;
  while(m--){ int l,r,k; cin>>l>>r>>k;
    vector<int> b(a.begin()+l-1, a.begin()+r); sort(b.begin(), b.end());
    cout<<b[k-1]<<"\n"; }
  return 0; }''')

S(id='cl-073', src='洛谷 P3391 【模板】文艺平衡树', title='文艺平衡树模板', diff=7, tags=['平衡树', '区间翻转', '模板'],
  st='维护序列 1..n，m 次操作每次翻转区间 [l,r]，输出最终序列。',
  inp='第一行 n, m；接下来 m 行每行 l, r。',
  outp='一行 n 个整数，空格隔开。',
  con='1 ≤ n, m ≤ 10^5（本地测试最大 5×10^4）。',
  samples=[('5 3\n1 3\n1 3\n1 4', '4 3 2 1 5')],
  gen=lambda r: ['1 1\n1 1', '3 2\n1 3\n1 3', '4 1\n2 3'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + '\n'.join(
                    (lambda a, b: '%d %d' % (a, b))(*sorted((r.randint(1, n), r.randint(1, n)))) for _ in range(m))
                  )(r.randint(1, 50000), r.randint(1, 50000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
mt19937 rng(987654321);
struct Node{ int l, r, sz, val, pri; bool rev; };
vector<Node> t; int root=0;
int newNode(int v){ t.push_back({0,0,1,v,(int)rng(),false}); return (int)t.size()-1; }
void pull(int x){ t[x].sz=1+t[t[x].l].sz+t[t[x].r].sz; }
void push(int x){ if(x && t[x].rev){ swap(t[x].l, t[x].r);
    if(t[x].l) t[t[x].l].rev^=1; if(t[x].r) t[t[x].r].rev^=1; t[x].rev=false; } }
int merge(int a,int b){ if(!a||!b) return a+b;
  if(t[a].pri<t[b].pri){ push(a); t[a].r=merge(t[a].r, b); pull(a); return a; }
  push(b); t[b].l=merge(a, t[b].l); pull(b); return b; }
void split(int x,int k,int &a,int &b){ // a: 前 k 个
  if(!x){ a=b=0; return; }
  push(x);
  if(t[t[x].l].sz>=k){ b=x; split(t[x].l, k, a, t[x].l); pull(x); }
  else { a=x; split(t[x].r, k-t[t[x].l].sz-1, t[x].r, b); pull(x); } }
void out(int x, string &s){ if(!x) return; push(x);
  out(t[x].l, s); s+=to_string(t[x].val); s+=' '; out(t[x].r, s); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  t.push_back({0,0,0,0,0,false});
  int n,m; cin>>n>>m;
  for(int i=1;i<=n;i++) root=merge(root, newNode(i));
  while(m--){ int l,r; cin>>l>>r;
    int a,b,c; split(root, l-1, a, b); split(b, r-l+1, b, c);
    if(b) t[b].rev^=1;
    root=merge(merge(a,b), c); }
  string s; out(root, s); if(!s.empty()) s.pop_back();
  cout<<s<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<int> a(n); iota(a.begin(), a.end(), 1);
  while(m--){ int l,r; cin>>l>>r; reverse(a.begin()+l-1, a.begin()+r); }
  for(int i=0;i<n;i++) cout<<a[i]<<" \n"[i==n-1];
  return 0; }''')
