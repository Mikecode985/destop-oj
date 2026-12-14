# UESTC 第 17 届趣味程序设计竞赛 · 导入记录

2026-11-22 将 Round 1 / Round 2 共 12 题（fun1-a…f、fun2-a…f）导入本地 OJ，
题库 473 → 485，新增第 35 章「UESTC 趣味程序设计竞赛」，前端新增「趣味赛」筛选与 FUN 分组。

## 来源

- 题面：`The 17th UESTC Fun Programming Contest Round 1.pdf`（中文）、
  `contest-fun17th_contest2.pdf`（英文），全文抽取见 `r1.txt` / `r2.txt`。
- 题解：两份官方题解 PDF，全文抽取见 `s1.txt` / `s2.txt`。
- 原始 PDF 位于 `D:\CDriveMigration\Downloads\`。

## 两道通信题的本地改编（重要）

原赛 D 题是通信题（两个程序互传信息），本地 OJ 只支持单程序判题，故改编为
「固定编码方案实现题」，题面 note 与来源栏均已标注「本地改编版」：

- **fun1-d 三相电（改编）**：采用 Plan B 规范形——输出长 2n−1，偶数位复制 s，
  相邻字符之间插入与两侧都不同的最小数字；n=1 时直接输出 s。
- **fun2-d Git 摸鱼聊天（改编）**：采用官方题解的分组编码——每 30 字符一组传
  x 的两个字母 a,b（0..25）：b>0 时把组内下标 a 处循环 +b；b=0 且 a>0 时把
  下标 26 处 +a；全 0 不改。判题按改动数 ≤k 且可解码还原 x 校验。

## 验证

- 全部 22 个样例与独立 Python 参考一致（含 fun1-c 样例②全暴力复核）。
- 独立算法交叉对拍 1280 组：fun1-c 阈值法 vs 全暴力 120、fun1-e 扫描 vs 配对暴力 200、
  fun1-f Johnson vs 全排列 250、fun2-c 扫描 vs 定义式 200、fun2-e 二分 vs 全排列 250、
  fun2-f DP vs 游戏规则暴力 220 + 单调队列 vs 有序表 40。
- 每题测试 = 样例 + 边界 + 随机小数据（暴力期望）+ 大数据压力，共 150 组。
- 12 份 C++ 参考解 g++ -O2 -std=c++17 编译后逐测试全 AC；
  合并后又用 OJ 真实 judge() 复判 12 题全 AC。

## 复现

```
python gen.py          # 样例校验 + 对拍 + 生成测试 + C++ 逐测试验证
python gen.py --merge  # 验证通过后合并进 data/problems.json（自动备份）与 data/solutions/
```

`bank.py` 固化 12 题题面/样例/提示/难度因子与 12 份 C++ 参考解；
`gen.py` 内含各题独立 Python 参考与暴力。合并前备份：
`data/problems.json.bak-fun17-20261122`。