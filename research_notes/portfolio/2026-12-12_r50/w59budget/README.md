# 二分深度与矩数的最优分配

**总预算为 $s$ 时，唯一最优分配是 $\lfloor s/2\rfloor$ 层和 $\lceil s/2\rceil$ 个矩。** 结论同时适用于平方完成量和开方后的完成量，对每个整数 $s\ge2$ 成立。偏离这个分配，每移动一个单位，最优区间的宽度都至少增加原来的半倍。这里每个二分层和每个已知矩各计一个单位。若把已知起点扣掉，只需相应平移总预算。

这是从[有限矩端点](../w59radau/README.md)推出的全预算定理。它约束的是给定资源口径下由内部有限首模及相位前缀矩生成的证书，没有对所有计算方法或实际运行时间声称最优。

## 变量与目标

$q=2^n,\ n\ge1$。记内部最小正根为 $a_q$，用下标 $n$ 记
$$
 Y_n=q^2a_q,\qquad z_n=\frac{Y_n}{4q^2}.
$$
给定首段 $M\ge1$ 个相位矩，令 $L_M(z),U_M(z)$ 为[允许所有支撑在区间内、矩固定的测度时的精确端点](../w59radau/exact.md)。本文 $M$ 是矩数，故前稿的最大已知矩次数是 $N=M-1$。以 $\Delta_2,\Delta_1$ 记平方目标和开方目标的宽度，
$$
 \Delta_2(n,M)=Y_n(U_M-L_M)(z_n),\qquad
 \Delta_1(n,M)=\sqrt{Y_n}\,(\sqrt{U_M(z_n)}-\sqrt{L_M(z_n)}).
$$
在有限相位归一化下，二者给内部 $\tau^2$ 和 $\tau$ 的区间。不将 $\tau$ 的值输入证书。

## 完整结论

1. [相邻分配的逐层比较](allocation.md)给出严格单调方向。$n+M=s$ 的最优点上，若 $s$ 为奇数，多出的一个单位一定应给矩数。每向外走一步的最小宽度倍率都在 $s=3$ 取得。设 $c=4-2\sqrt2$，平方目标的锐倍率是 $15c(c-1)/2$，开方目标的锐倍率是 $(c-\sqrt c)/(\sqrt{4/3}-\sqrt{6/5})$。两者都在 $3/2$ 与 $151/100$ 之间，所有其他步均大于 $151/100$。
2. [有限设计与定向舍入](rounding.md)说明相同的唯一最优点可由[上篇小系统](../w59compress/README.md)在 $m=4$ 时保持，每个方程组至多 32 阶。该结论也允许额外开方和输入格点误差，给出可选的显式工作位数。该页为数学推论，本包没有执行原生端口试验。
3. [不同单价的分配](weighted.md)允许层和矩各有一个互素正整数单价 $a,b$。对所有充分大整数预算 $s$，最优点必用完预算。在 $an+bM=s$ 的允许格上，选择距 $(s+a\lambda)/(2b)$ 最近的 $M$ 即可，若等距则选较大者。常数 $\lambda$ 由内部二分律的极限定义，结论无需对它作无理性假设。此页还给出最优宽度的常数因子与格点舍入项。不同单价的起效门槛仅为存在性结论。

## 复算与边界

在本目录运行

```sh
python3 -BI verify.py | cmp verification.json -
```

[核验程序](verify.py)只用整数和有理数检查证明中出现的辅助不等式、前四项的矩多项式系数和代数数的符号隔离。[确定性记录](verification.json)给出各段的分数上界与下界。没有生成首模序列或完成常数的数值，没有调用 T5 原端口或运行经典参考比较。二分律、有限矩与整数舍入的全层论证均在文中给出。

母题 5 `EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION`，对应[原高阶精度任务](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md)。沿用[研究交接](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/EM_FREE_W59A_ISSUE1159_STATE_MACHINE_HANDOFF_20260909.md)所列的有限谱输入和各代作者归属。相位量子化原件及历史顺序见[来源表](../w59rg/sources.md)。[第八十七轮](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightyseventh/quadrature.md)在给定首模时已有矩对预算差不超过一对的保证，本稿研究层数与矩数可互换时的精确分配。属于 `EM-DVR-3EFD0A` 统属的 PORTABLE 知情作者研究，未作独立审查。未更改工具或控制面，也未据解析证书作原生物理归因。
