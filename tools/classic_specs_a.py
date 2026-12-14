# -*- coding: utf-8 -*-
"""经典题数据 A：难度 1-2（21 题）。题面与样例改编自互联网原题（洛谷/NOIP/USACO），来源见 src。"""

SPECS = []

def S(**kw):
    SPECS.append(kw)

S(id='cl-001', src='洛谷 P1001 A+B Problem', title='A+B Problem', diff=1, tags=['输入输出', '整数运算'],
  st='输入两个整数 a, b，输出它们的和。注意有负数，且和可能超过 int 范围。',
  inp='一行两个以空格分隔的整数 a, b。',
  outp='一行一个整数，表示 a+b。',
  con='-10^9 ≤ a, b ≤ 10^9。',
  samples=[('20 30', '50')],
  gen=lambda r: ['0 0', '-1000000000 -1000000000', '1000000000 1000000000', '-5 7'] +
                ['%d %d' % (r.randint(-10**9, 10**9), r.randint(-10**9, 10**9)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long a,b; cin>>a>>b; cout<<a+b<<"\n"; return 0; }''')

S(id='cl-002', src='洛谷 P1085 [NOIP2004 普及组] 不高兴的津津', title='不高兴的津津', diff=1, tags=['模拟', '最值'],
  st='津津每天在学校上课与妈妈安排的复习班时间之和若超过 8 小时就会不高兴，上得越久越不高兴。给出周一到周日每天两段时间，判断她会不会不高兴；若会，输出最不高兴的是周几（1-7）。不高兴程度相同输出最靠前的一天；都不会不高兴输出 0。',
  inp='7 行，每行两个小于 10 的非负整数，分别表示当天学校上课时间与妈妈安排上课时间。',
  outp='一行一个整数：0 或 1-7。',
  con='每行两个数均为 0-9 的整数。',
  samples=[('5 3\n6 2\n7 2\n5 3\n5 4\n0 4\n0 6', '3')],
  gen=lambda r: ['0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0',
                 '9 9\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1',
                 '4 4\n4 4\n4 4\n4 4\n4 4\n4 4\n4 4'] +
                ['\n'.join('%d %d' % (r.randint(0, 9), r.randint(0, 9)) for _ in range(7)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int best=0, day=0;
  for(int i=1;i<=7;i++){ int a,b; cin>>a>>b; int s=a+b;
    if(s>8 && s>best){ best=s; day=i; } }
  cout<<day<<"\n"; return 0; }''')

S(id='cl-003', src='洛谷 P1046 [NOIP2005 普及组] 陶陶摘苹果', title='陶陶摘苹果', diff=1, tags=['模拟', '计数'],
  st='树上有 10 个苹果，已知每个苹果到地面的高度。陶陶把手伸直能达到的最大高度已知，她还有一个 30 厘米高的板凳。碰到苹果苹果就会掉下来，求她能摘到的苹果数目。',
  inp='第一行 10 个 100 到 200 之间的整数，表示苹果高度；第二行一个 100 到 120 之间的整数，表示陶陶伸手最大高度。',
  outp='一行一个整数，表示能摘到的苹果数。',
  con='苹果高度 100-200，伸手高度 100-120，单位厘米。',
  samples=[('100 200 150 140 129 134 167 198 200 111\n110', '5')],
  gen=lambda r: ['100 100 100 100 100 100 100 100 100 100\n100',
                 '200 200 200 200 200 200 200 200 200 200\n120',
                 '130 130 130 130 130 130 130 130 130 130\n100'] +
                [' '.join(str(r.randint(100, 200)) for _ in range(10)) + '\n' + str(r.randint(100, 120)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int h[10], reach; for(int i=0;i<10;i++) cin>>h[i]; cin>>reach;
  int cnt=0; for(int i=0;i<10;i++) if(h[i]<=reach+30) cnt++;
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-004', src='洛谷 P1980 [NOIP2013 普及组] 计数问题', title='计数问题', diff=1, tags=['模拟', '数位'],
  st='计算在区间 1 到 n 的所有整数中，数字 x（0≤x≤9）共出现了多少次。例如 1 到 11 中数字 1 出现了 4 次。',
  inp='一行两个整数 n, x。',
  outp='一行一个整数，表示 x 出现的次数。',
  con='1 ≤ n ≤ 10^6，0 ≤ x ≤ 9。',
  samples=[('11 1', '4')],
  gen=lambda r: ['1 0', '1 1', '9 9', '1000000 0', '1000000 9'] +
                ['%d %d' % (r.randint(1, 10**6), r.randint(0, 9)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,x; cin>>n>>x; long long cnt=0;
  for(int i=1;i<=n;i++){ int t=i; while(t){ if(t%10==x) cnt++; t/=10; } }
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-005', src='洛谷 P1035 [NOIP2002 普及组] 级数求和', title='级数求和', diff=1, tags=['模拟', '浮点'],
  st='已知 Sn = 1 + 1/2 + 1/3 + … + 1/n。给出整数 k，求最小的 n 使得 Sn > k。',
  inp='一行一个正整数 k。',
  outp='一行一个正整数 n。',
  con='1 ≤ k ≤ 15。',
  samples=[('1', '2')],
  gen=lambda r: [str(k) for k in range(1, 16)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int k; cin>>k; double s=0; int n=0;
  while(s<=k){ n++; s+=1.0/n; }
  cout<<n<<"\n"; return 0; }''')

S(id='cl-006', src='洛谷 P1150 Peter 的烟', title='Peter 的烟', diff=1, tags=['模拟', '递推'],
  st='Peter 有 n 根烟，每吸完一根保存一个烟蒂，k（k>1）个烟蒂可以换一根新烟。问最终能吸到多少根烟。不能借烟蒂。',
  inp='一行两个整数 n, k。',
  outp='一行一个整数，表示最终吸到的烟的根数。',
  con='1 < n, k ≤ 10^8。',
  samples=[('4 3', '5'), ('10 3', '14')],
  gen=lambda r: ['2 2', '2 100000000', '100000000 2', '100000000 100000000'] +
                ['%d %d' % (r.randint(2, 10**8), r.randint(2, 10**8)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long n,k; cin>>n>>k; long long total=n, butts=n;
  while(butts>=k){ long long nw=butts/k; total+=nw; butts=butts%k+nw; }
  cout<<total<<"\n"; return 0; }''')

S(id='cl-007', src='洛谷 P1152 欢乐的跳', title='欢乐的跳', diff=1, tags=['模拟', '集合'],
  st='n 个元素的整数数组，若相邻元素差的绝对值恰好覆盖 [1, n-1] 中所有整数，则称符合“欢乐的跳”。判断给定数组是否符合。',
  inp='一行：先一个整数 n（1≤n≤1000），接着 n 个在 [-10^8, 10^8] 之间的整数。',
  outp='一行：符合输出 Jolly，否则输出 Not jolly。',
  con='1 ≤ n ≤ 1000，元素绝对值不超过 10^8。',
  samples=[('4 1 4 2 3', 'Jolly'), ('5 1 4 2 -1 6', 'Not jolly')],
  gen=lambda r: ['1 5', '2 1 2', '3 1 2 3'] +
                [' '.join(map(str, [r.randint(4, 30)] + [r.randint(-10**8, 10**8) for _ in range(r.randint(4, 30))])) for _ in range(0)] +
                [ (lambda n: ' '.join(map(str, [n] + [r.randint(-10**8, 10**8) for _ in range(n)])))(r.randint(2, 40)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); for(auto&x:a) cin>>x;
  vector<bool> seen(n, false); bool ok=true;
  for(int i=1;i<n;i++){ long long d=llabs(a[i]-a[i-1]);
    if(d<1||d>n-1||seen[d]) ok=false; else seen[d]=true; }
  for(int d=1;d<=n-1;d++) if(!seen[d]) ok=false;
  cout<<(ok?"Jolly":"Not jolly")<<"\n"; return 0; }''')

S(id='cl-008', src='洛谷 P1200 [USACO1.1] 你的飞碟在这儿', title='你的飞碟在这儿', diff=1, tags=['字符串', '取模'],
  st='小组名与彗星名都转换为数字：名字中所有字母的乘积（A=1, Z=26）。若两个数字 mod 47 相等输出 GO，否则输出 STAY。',
  inp='第一行彗星名，第二行小组名；均为不超过 6 个大写字母、无空格标点。',
  outp='一行 GO 或 STAY。',
  con='名字长度 1-6，仅大写字母。',
  samples=[('COMETQ\nHVNGAT', 'GO'), ('ABSTAR\nUSACO', 'STAY')],
  gen=lambda r: ['A\nA', 'Z\nZ', 'AAAAAA\nAAAAAA'] +
                [''.join(r.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(r.randint(1, 6))) + '\n' +
                 ''.join(r.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(r.randint(1, 6))) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int val(const string&s){ long long p=1; for(char c:s) p*=c-'A'+1; return (int)(p%47); }
int main(){ string a,b; cin>>a>>b; cout<<(val(a)==val(b)?"GO":"STAY")<<"\n"; return 0; }''')

S(id='cl-009', src='洛谷 P1421 小玉买文具', title='小玉买文具', diff=2, tags=['整数运算', '模拟'],
  st='签字笔每只 1 元 9 角。班主任给小玉 a 元 b 角，求最多能买多少只签字笔。',
  inp='一行两个整数 a, b。',
  outp='一行一个整数，表示最多能买的只数。',
  con='0 ≤ a ≤ 10^4，0 ≤ b ≤ 9。',
  samples=[('10 3', '5')],
  gen=lambda r: ['0 0', '0 9', '1 8', '1 9', '10000 9'] +
                ['%d %d' % (r.randint(0, 10**4), r.randint(0, 9)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int a,b; cin>>a>>b; cout<<(a*10+b)/19<<"\n"; return 0; }''')

S(id='cl-010', src='洛谷 P1422 小玉家的电费', title='小玉家的电费', diff=2, tags=['分段计算', '浮点'],
  st='月用电量 150 千瓦时及以下部分每千瓦时 0.4463 元；151-400 千瓦时部分每千瓦时 0.4663 元；401 千瓦时及以上部分每千瓦时 0.5663 元。给定用电总计，计算应交电费，保留 1 位小数。',
  inp='一行一个正整数，表示用电总计（千瓦时），不超过 10000。',
  outp='一行一个数，保留小数点后 1 位（元）。',
  con='1 ≤ 用电量 ≤ 10000。',
  samples=[('267', '121.5')],
  gen=lambda r: ['1', '150', '151', '400', '401', '10000'] +
                [str(r.randint(1, 10000)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int x; cin>>x; double fee;
  if(x<=150) fee=x*0.4463;
  else if(x<=400) fee=150*0.4463+(x-150)*0.4663;
  else fee=150*0.4463+250*0.4663+(x-400)*0.5663;
  cout<<fixed<<setprecision(1)<<fee<<"\n"; return 0; }''')

S(id='cl-011', src='洛谷 P1427 小鱼的数字游戏', title='小鱼的数字游戏', diff=2, tags=['模拟', '逆序'],
  st='小鱼看到一串数字（以 0 结束），要反着念出来（结束的 0 不念）。请倒序输出这串整数。',
  inp='一行一串整数，以 0 结束，空格间隔；有且仅有末尾一个 0。',
  outp='一行倒序的整数，空格间隔。',
  con='0 ≤ ai ≤ 2^31-1，数字个数不超过 100。',
  samples=[('3 65 23 5 34 1 30 0', '30 1 34 5 23 65 3')],
  gen=lambda r: ['0', '1 0', '2147483647 0'] +
                [' '.join(map(str, [r.randint(0, 2**31-1) for _ in range(r.randint(1, 100))])) + ' 0' for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ vector<long long> a; long long x;
  while(cin>>x && x!=0) a.push_back(x);
  for(int i=(int)a.size()-1;i>=0;i--) cout<<a[i]<<" \n"[i==0];
  return 0; }''')

S(id='cl-012', src='洛谷 P1909 [NOIP2016 普及组] 买铅笔', title='买铅笔', diff=2, tags=['模拟', '最值'],
  st='P 老师要买至少 n 支铅笔，商店有 3 种包装（每种数量与价格不同），只能买同一种包装且不拆包。求最少花费。',
  inp='第一行正整数 n；接下来 3 行每行两个正整数：包装内数量、包装价格。',
  outp='一行一个整数，表示最少花费。',
  con='所有 7 个数均为不超过 10000 的正整数。',
  samples=[('57\n2 2\n50 30\n30 27', '54'), ('9998\n128 233\n128 2333\n128 666', '18407'),
           ('9999\n101 1111\n1 9999\n1111 9999', '89991')],
  gen=lambda r: ['1\n1 1\n1 1\n1 1', '10000\n10000 10000\n10000 10000\n10000 10000'] +
                ['%d\n' % r.randint(1, 10000) + '\n'.join('%d %d' % (r.randint(1, 10000), r.randint(1, 10000)) for _ in range(3)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long n; cin>>n; long long best=LLONG_MAX;
  for(int i=0;i<3;i++){ long long c,p; cin>>c>>p; long long packs=(n+c-1)/c; best=min(best, packs*p); }
  cout<<best<<"\n"; return 0; }''')

S(id='cl-013', src='洛谷 P1059 [NOIP2006 普及组] 明明的随机数', title='明明的随机数', diff=2, tags=['排序', '去重'],
  st='明明生成了 N 个 1 到 1000 之间的随机整数，重复的只保留一个，然后从小到大排序。输出去重后的个数与排序结果。',
  inp='第一行正整数 N；第二行 N 个空格隔开的正整数。',
  outp='第一行一个整数 M 表示不同数的个数；第二行 M 个升序整数，空格隔开。',
  con='N ≤ 100，随机数在 1-1000 之间。',
  samples=[('10\n20 40 32 67 40 20 89 300 400 15', '8\n15 20 32 40 67 89 300 400')],
  gen=lambda r: ['1\n1', '5\n5 5 5 5 5', '3\n1000 1 500'] +
                [(lambda n: '%d\n' % n + ' '.join(str(r.randint(1, 1000)) for _ in range(n)))(r.randint(1, 100)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; set<int> s; for(int i=0;i<n;i++){ int x; cin>>x; s.insert(x); }
  cout<<s.size()<<"\n"; bool first=true;
  for(int x:s){ if(!first) cout<<' '; first=false; cout<<x; }
  cout<<"\n"; return 0; }''')

S(id='cl-014', src='洛谷 P1047 [NOIP2005 普及组] 校门外的树', title='校门外的树', diff=2, tags=['模拟', '区间'],
  st='马路长 l，整数点 0..l 各种一棵树。m 个区域 [u, v] 内的树（含端点）被移走，区域可能重合。求剩余树的数量。',
  inp='第一行两个整数 l, m；接下来 m 行每行两个整数 u, v。',
  outp='一行一个整数，表示剩余树木数量。',
  con='1 ≤ l ≤ 10^4，1 ≤ m ≤ 100，0 ≤ u ≤ v ≤ l。',
  samples=[('500 3\n150 300\n100 200\n470 471', '298')],
  gen=lambda r: ['1 1\n0 1', '10 2\n0 10\n0 10', '10000 1\n0 10000'] +
                [(lambda l, m: '%d %d\n' % (l, m) + '\n'.join(
                    (lambda u, v: '%d %d' % (u, v))(*sorted((r.randint(0, l), r.randint(0, l)))) for _ in range(m))
                 )(r.randint(1, 10000), r.randint(1, 100)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int l,m; cin>>l>>m; vector<bool> gone(l+1,false);
  for(int i=0;i<m;i++){ int u,v; cin>>u>>v; for(int j=u;j<=v;j++) gone[j]=true; }
  int cnt=0; for(int j=0;j<=l;j++) if(!gone[j]) cnt++;
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-015', src='洛谷 P1068 [NOIP2009 普及组] 分数线划定', title='分数线划定', diff=2, tags=['排序', '模拟'],
  st='计划录取 m 名志愿者，面试分数线为排名第 floor(m×1.5) 名选手的分数；所有不低于分数线的选手进入面试。输出分数线与实际人数，并按成绩从高到低、同分按报名号从小到大输出进入面试者。',
  inp='第一行 n, m（5≤n≤5000, 3≤m≤n）；接下来 n 行每行报名号 k（1000-9999）与成绩 s（1-100），报名号互不相同。',
  outp='第一行两个整数：分数线、实际进入面试人数；之后每行一个选手的报名号与成绩。',
  con='floor(m×1.5) ≤ n；报名号互不相同。',
  samples=[('6 3\n1000 90\n3239 88\n2390 95\n7231 84\n1005 95\n1001 88',
            '88 5\n1005 95\n2390 95\n1000 90\n1001 88\n3239 88')],
  gen=lambda r: ['5 3\n1000 100\n1001 100\n1002 100\n1003 100\n1004 100',
                 '5 3\n1000 1\n1001 2\n1002 3\n1003 4\n1004 5'] +
                [(lambda n: '%d %d\n' % (n, 3) + '\n'.join('%d %d' % (1000+i, r.randint(1, 100)) for i in range(n)))(r.randint(5, 200)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<pair<int,int>> a(n);
  for(auto&p:a) cin>>p.first>>p.second;
  sort(a.begin(), a.end(), [](const pair<int,int>&x, const pair<int,int>&y){
    if(x.second!=y.second) return x.second>y.second; return x.first<y.first; });
  int rank=m*3/2; int line=a[rank-1].second; int cnt=0;
  while(cnt<n && a[cnt].second>=line) cnt++;
  cout<<line<<" "<<cnt<<"\n";
  for(int i=0;i<cnt;i++) cout<<a[i].first<<" "<<a[i].second<<"\n";
  return 0; }''')

S(id='cl-016', src='洛谷 P1307 [NOIP2011 普及组] 数字反转', title='数字反转', diff=2, tags=['模拟', '数位'],
  st='给定整数 N，将各数位反转得到新数。新数满足整数常见形式：除非原数为零，否则最高位不为零；负号保留。',
  inp='一行一个整数 N。',
  outp='一行一个整数，表示反转后的新数。',
  con='-10^9 ≤ N ≤ 10^9。',
  samples=[('123', '321'), ('-380', '-83')],
  gen=lambda r: ['0', '1000000000', '-1000000000', '10', '-10', '5'] +
                [str(r.randint(-10**9, 10**9)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long n; cin>>n; bool neg=n<0; if(neg) n=-n;
  long long rev=0; while(n){ rev=rev*10+n%10; n/=10; }
  cout<<(neg?-rev:rev)<<"\n"; return 0; }''')

S(id='cl-017', src='洛谷 P1202 [USACO1.1] 黑色星期五', title='黑色星期五', diff=2, tags=['日期', '模拟'],
  st='计算 1900 年 1 月 1 日至 1900+n-1 年 12 月 31 日中，每个月的 13 号落在周一到周日的次数。1900 年 1 月 1 日是星期一；闰年规则：能被 4 整除但不能被 100 整除，或能被 400 整除。',
  inp='一行一个正整数 n。',
  outp='一行 7 个整数，依次为周六、周日、周一、周二、周三、周四、周五的 13 号出现次数，空格隔开。',
  con='1 ≤ n ≤ 400。',
  samples=[('20', '36 33 34 33 35 35 34')],
  gen=lambda r: ['1', '2', '400'] + [str(r.randint(1, 400)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
bool leap(int y){ return (y%4==0&&y%100!=0)||y%400==0; }
int main(){ int n; cin>>n; int cnt[7]={0}; int dow=0; // 0=Monday, day offset of month start
  int md[12]={31,28,31,30,31,30,31,31,30,31,30,31};
  for(int y=1900;y<1900+n;y++){
    for(int m=0;m<12;m++){
      int d13=(dow+12)%7; cnt[d13]++;
      int days=md[m]+((m==1&&leap(y))?1:0);
      dow=(dow+days)%7;
    }
  }
  int order[7]={5,6,0,1,2,3,4};
  for(int i=0;i<7;i++) cout<<cnt[order[i]]<<" \n"[i==6];
  return 0; }''')

S(id='cl-018', src='洛谷 P1031 [NOIP2002 提高组] 均分纸牌', title='均分纸牌', diff=2, tags=['贪心', '模拟'],
  st='N 堆纸牌，总数为 N 的倍数。每次可从一堆取若干张移到相邻堆（第 1 堆只能移向第 2 堆，第 N 堆只能移向第 N-1 堆）。求最少移动次数使每堆相等。',
  inp='第一行整数 N；第二行 N 个整数 A1..AN。',
  outp='一行一个整数，最少移动次数。',
  con='1 ≤ N ≤ 100，1 ≤ Ai ≤ 10000，总数为 N 的倍数。',
  samples=[('4\n9 8 17 6', '3')],
  gen=lambda r: ['1\n5', '3\n1 1 1', '2\n1 3'] +
                [(lambda n: (lambda ds: '%d\n' % n + ' '.join(str(5000 + d) for d in ds))(
                    (lambda ds: ds + [-sum(ds)])([r.randint(-50, 50) for _ in range(n - 1)])))(r.randint(2, 60)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); long long sum=0;
  for(auto&x:a){ cin>>x; sum+=x; }
  long long avg=sum/n, moves=0;
  for(int i=0;i<n-1;i++){ if(a[i]!=avg){ a[i+1]+=a[i]-avg; moves++; } }
  cout<<moves<<"\n"; return 0; }''')

S(id='cl-019', src='洛谷 P1147 连续正整数和', title='连续正整数和', diff=2, tags=['双指针', '数学'],
  st='给定正整数 M，求出所有至少含两个数的连续正整数段，使其和为 M。按左端点升序输出每段的左右端点。',
  inp='一行一个正整数 M。',
  outp='每行两个正整数，表示一个满足条件的连续正整数段的左右端点，按左端点升序。',
  con='10 ≤ M ≤ 2×10^6，保证至少一个解。',
  samples=[('10000', '18 142\n297 328\n388 412\n1998 2002')],
  gen=lambda r: ['10', '11', '15', '2000000'] + [str(r.randint(10, 2*10**6)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long M; cin>>M; long long l=1, r=2, s=3;
  while(l<r && l<=M/2){
    if(s==M){ cout<<l<<" "<<r<<"\n"; s-=l; l++; }
    else if(s<M){ r++; s+=r; }
    else { s-=l; l++; }
  }
  return 0; }''')

S(id='cl-020', src='洛谷 P1551 亲戚', title='亲戚', diff=2, tags=['并查集'],
  st='亲戚关系具有传递性。给出 n 个人、m 条亲戚关系与 p 个询问，判断每对人是否具有亲戚关系。',
  inp='第一行 n, m, p（均 ≤5000）；接下来 m 行每行两个数表示亲戚关系；再 p 行每行两个数表示询问。',
  outp='p 行，每行 Yes 或 No。',
  con='1 ≤ n, m, p ≤ 5000，编号 1-n。',
  samples=[('6 5 3\n1 2\n1 5\n3 4\n5 2\n1 3\n1 4\n2 3\n5 6', 'Yes\nYes\nNo')],
  gen=lambda r: ['1 0 1\n1 1', '3 0 2\n1 2\n2 3'] +
                [(lambda n, m, p: '%d %d %d\n' % (n, m, p) +
                  '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, n)) for _ in range(m)) + '\n' +
                  '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, n)) for _ in range(p))
                 )(r.randint(2, 300), r.randint(0, 300), r.randint(1, 50)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
vector<int> f;
int find(int x){ return f[x]==x?x:f[x]=find(f[x]); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,p; cin>>n>>m>>p; f.resize(n+1); iota(f.begin(), f.end(), 0);
  for(int i=0;i<m;i++){ int a,b; cin>>a>>b; f[find(a)]=find(b); }
  for(int i=0;i<p;i++){ int a,b; cin>>a>>b; cout<<(find(a)==find(b)?"Yes":"No")<<"\n"; }
  return 0; }''')

S(id='cl-021', src='洛谷 P3367 【模板】并查集', title='并查集模板', diff=2, tags=['并查集', '模板'],
  st='维护一个并查集：操作 1 合并 X 与 Y 所在集合；操作 2 查询 X 与 Y 是否同集合，是输出 Y 否则输出 N。',
  inp='第一行 N, M；接下来 M 行每行三个整数 Z, X, Y。',
  outp='对每个 Z=2 的操作输出一行 Y 或 N。',
  con='1 ≤ N ≤ 2×10^5，1 ≤ M ≤ 10^6（本地测试最大 N=5×10^4, M=2×10^5），1 ≤ X, Y ≤ N。',
  samples=[('4 7\n2 1 2\n1 1 2\n2 1 2\n1 3 4\n2 1 4\n1 2 3\n2 1 4', 'N\nY\nN\nY')],
  gen=lambda r: ['1 1\n2 1 1', '2 2\n1 1 2\n2 2 1'] +
                [(lambda n, m: '%d %d\n' % (n, m) + '\n'.join(
                    '%d %d %d' % (r.randint(1, 2), r.randint(1, n), r.randint(1, n)) for _ in range(m))
                 )(r.randint(2, 50000), r.randint(1, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
vector<int> f, sz;
int find(int x){ while(f[x]!=x){ f[x]=f[f[x]]; x=f[x]; } return x; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; f.resize(n+1); sz.assign(n+1,1); iota(f.begin(), f.end(), 0);
  for(int i=0;i<m;i++){ int z,x,y; cin>>z>>x>>y; int a=find(x), b=find(y);
    if(z==1){ if(a!=b){ if(sz[a]<sz[b]) swap(a,b); f[b]=a; sz[a]+=sz[b]; } }
    else cout<<(a==b?'Y':'N')<<"\n";
  }
  return 0; }''')
