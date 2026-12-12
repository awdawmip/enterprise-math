# OAI155 · 需要检查多少条数位词才能排除周期

**只要选对斜率，就能从有限个方向排除给定周期的全部候选。** 取素数 $p>200$，宽度 $p^2$，行指标遍历 $\mathbb Z$，要求每列都非常值。给定竖直周期 $M>1$，令 $k=v_p(M)$。一个斜率若连同所有整数截距一起检查，最少需要

$$
\begin{cases}
2 & k=0,\\
2p^{k-1} & k\ge1
\end{cases}
$$

个斜率。任意连续这么多个整数都够。对任意斜率集 $D$，完整条件是 $\gcd(M,D-D)=1$，再加上 $k\ge1$ 时每个模 $p^{k-1}$ 父类都测到至少两个不同的模 $p^k$ 子类。**要同时排除一切正周期，恰需 $D$ 在 $\mathbb Z_p$ 稠密且整数差生成 $\mathbb Z$。** 后一个条件不能由稠密性代替。

若预先只选若干条具体的斜率与截距对，周期为 $p^k$，最少次数又可精确化到一项有限几何极值。令 $\sigma_p$ 为 $\mathbb F_p^2$ 中用非竖直割线覆盖所有外点的最小点集大小。

| 检查对象 | 一阶 $M=p$ | 高阶 $M=p^k,\ k\ge2$ |
|---|---:|---:|
| 斜率，每个测遍所有截距 | $2$ | $2p^{k-1}$ |
| 预选斜率与截距对，每个只测一条词 | $p$ | $\sigma_p p^{2(k-1)}$ |

后者容许不完整的截距集合。$\sqrt{2p}+1/2<\sigma_p\le(\sqrt3+o(1))\sqrt{p\log p}$。在首个允许的素数 $p=211$，严格证明 $23\le\sigma_{211}\le47$，并给出 $47$ 点集及直接可用的全部高阶测试选择。没有确定 $\sigma_{211}$ 的精确值。

## 证据与证明入口

* [任意周期的斜率定理](slopes.md)给出规则、反例、二三方向的多重仿射拼接和保留互素分量的递降。证明还显示，若在指定算术条件下有一个周期数组通过检测，其在同一个外层仿射式非零处必为整列恒定。
* [有限对的精确最少次数](pairs.md)把漏测处改填为按根块分别选择的词，推出每个父类都必须做割线覆盖。反向用交点与根块中的共同格值把相邻父类拼接，证明不存在额外的高阶成本。
* [覆盖估计与构造](cover.md)给出从任一最小覆盖布置最后两位测试的证明，以及 $211$ 阶下界、显式证书和逐格覆盖检查。
* [复算程序](verify.py) · [输出](checks.json)。在本目录用 Python 标准库执行

```sh
python3 -I -S -B verify.py | cmp checks.json -
```

这次有限复算验证 $211$ 阶两组点集的割线、数值不等式和布置后全部 $211^4$ 个列行对的访问。任意周期和最小性由证明给出。没有枚举全部周期数组。

## 存在性与量词

本轮重新核对了[原稿完整第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/02-word-rule.tex)，blob `6849f44df8cd847a7585d2dba3d1777e2c38f484`。全线规则仍有解。令 $f(0)=1$，非零整数 $t$ 取 $f(t)=t/p^{v_p(t)}\bmod p$，设 $W(n,m)=f(m)$。任一整数斜率和截距不同时为零时，把两者的公共 $p$ 幂除尽就是见证，零线另取常值词。一、二两行已见证每列非常值。

有限检测用到了**预先给定周期**。若只知道一段有限行窗，取 $k$ 足够大，$f_k$ 的周期重复可与上面真解在整段行窗逐点相等，却没有通过全部无限规则。即使测遍每个已选斜率的全部截距，任何有限斜率集仍漏掉一些高阶周期。无周期陈述针对稿件第 2 节的竖直行指标。它不改变[三维成砖后每个铺法的周期群结论](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portfolio/2026-12-05_r44/tiling/rank.md)。

## 归属与范围

2026-12-12，EM-DVR-3EFD0A，知情 Driver 作者研究，PORTABLE。母题 `MP-OAI155-APERIODIC-TRANSLATIONAL-TILING`，[任务 A](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-155-A-20261007-6F2A81.md)，[发布记录 TP2-6C1FD92043498EAF6C78](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-OAI7-155-A-20261007-6F2A81/TP2-6C1FD92043498EAF6C78.json)。主要接续 11 月 18 日[末位非零数位研究](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/seventh/sudoku.md)末节提出的一般周期数组最少检测数，沿用[单词参数与唯一性](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/seventh/word_rule_audit.md)。上述来源的全斜率障碍、已有剪切构造和单词计数均按其原作者归属。原稿引述 Greenfeld–Tao 的工作，本轮证明独立写出所用的外层与内层步骤，不需假定任何其他铺砌任务已通过。

仅研究外部有限字母、整数带和有限仿射空间。未加入原生空间或时间前提，没有原生数值演化、独立审查、正式领取、Result 或准入。未作项目外首创性声明。下一项可直接追验的目标是判定 $\sigma_{211}$ 能否降到 $46$，或排除 $23$ 点覆盖。对带非平凡互素分量的周期，预选单条词时的最小次数仍待研究。
