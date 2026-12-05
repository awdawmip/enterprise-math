# EC49 加权素数窗中不同导子对锚误差的贡献

原作者 research4 在时隙 `71221fe9-6424-8326-80c0-f206d4cd3ece` 按锚形成不交选集，证明锚误差的总能量受所有特征的总能量控制。本轮保留原观察器、模数和每个锚，求出两组特征到锚观测的各自最优算子范数，并给出各精确导子能量的有限计算式。母题为 `OBJ-RH-APPLICATIONS-WEIGHTED-20261122`，原刊为 `TP2-DB171770183E82051548`。[原作者 §1、§4](https://github.com/awdawmip/enterprise-math/blob/16fccfe816c7811051babe26299c052245e8f4ef/research_notes/portable_direct/2026-12-03_r4_ec49_anchor_mean_square_71221fe9.md) · [此前的单锚傅里叶估计](https://github.com/awdawmip/enterprise-math/blob/ed890daec20ad529cf7de50dc58bb5b1645f7b7d/research_notes/portable_direct/2026-12-02_r6_ec49_exact_fourier_smooth_window_d91b6ebd.md)

## 每个锚的两个坐标

取整数 $b\ge2$，$Q=110b$，$G=(\mathbb Z/Q)^\times$，$m=|G|$，$M=\varphi(b)$，$k=m/M$。每个约化锚 $a/b$ 的完整纤维为 $F_a=\{r\in G:ar=1\bmod b\}$，大小都是 $k$。约化单位群到模 $b$ 的映射满射。原观察器的选集 $S_a\subset F_a$ 大小为 $s_a$，置 $p_a=s_a/k$，$\delta_a=s_a/m$。此前的密度界给出 $9/20\le p_a\le3/4$，因此两部分都非空。

对任意复数残差 $E_r=X_r-L/m$，定义 $e_a=\sum_{r\in S_a}E_r$。在每一纤维内定义单位向量

$$
 u_a=\frac{1_{F_a}}{\sqrt{k}},\qquad
 v_a=\frac{1_{S_a}-p_a1_{F_a}}{\sqrt{s_a(1-p_a)}} .
$$
所有 $u_a,v_a$ 两两正交，因为不同纤维不交，同一纤维内 $v_a$ 的和为零。逐项比较指示函数便得到
$$
 \frac{e_a}{\sqrt{s_a}}
 =\sqrt{p_a}\langle u_a,E\rangle+\sqrt{1-p_a}\langle v_a,E\rangle,
 \qquad \langle z,E\rangle=\sum_r\overline{z_r}E_r .
$$
给定完整纤维均值，只剩这一个纤维内对比坐标能改变锚输出。其零空间包含两个集合内分别和为零的全部扰动。

## 两组特征的锐界

把 $D_\chi=\sum_{r\in G}\chi(r) E_r$ 按该模 $Q$ 特征的本原导子 $c(\chi)$ 分组。记 $A=\sum_{c(\chi)\mid b}|D_\chi|^2$，$B=\sum_{c(\chi)\nmid b}|D_\chi|^2$。导子整除 $b$ 恰等价于从模 $b$ 的单位群提升。故 $A/m$ 等于 $E$ 在全部 $u_a$ 张成空间的投影平方范数，$B/m$ 等于其正交补的平方范数。令 $p_-=\min_a p_a$，$p_+=\max_a p_a$，则

$$
 \sum_a\frac{|e_a|^2}{\delta_a}
 \le \min\left\{A+B,\
 \left(\sqrt{p_+A}+\sqrt{(1-p_-)B}\right)^2\right\}.
$$

第一项是原作者的正交投影。第二项由两个坐标向量的三角不等式及 Bessel 不等式得到。在仅取低导子的一组时，算子范数平方恰为 $p_+$，取达到最大值的 $u_a$ 即取等。在仅取其补组时，范数平方恰为 $1-p_-$，取达到最小值的 $v_a$ 即取等。两组单独的统一最优平方常数分别为 $3/4$ 和 $11/20$。前者在锚 $2/9$ 的 40 个单位中选中 30 个，后者在 $2/3$ 的 40 个单位中选中 18 个。这些取等输入刻画复残差线性空间上的算子。它们没有给出素数输入达到取等的结论。

## 精确导子的独立求法及短窗含义

对 $d\mid Q$ 设
$$
 C_d=\varphi(d)\sum_{u\in(\mathbb Z/d)^\times}
       \left|\sum_{r\in G,\ r\equiv u\bmod d} E_r\right|^2 .
$$
由单位群约化满射和模 $d$ 特征正交，$C_d=\sum_{c(\chi)\mid d}|D_\chi|^2$，包含 $d=1$ 的平凡特征。Möbius 反演给出精确导子 $d$ 的能量 $\sum_{t\mid d}\mu(d/t)C_t$。特别地，$A=C_b$，$B=C_Q-C_b$。在原作者的 tent 加权素数窗内，若 $|e_a|\ge\tau\delta_a\ell$，该锚贡献至少 $9\tau^2\ell^2/(20M)$。所以坏锚比例至多为上式右端乘 $20/(9\tau^2\ell^2)$，且至多为 1。要改进增长区间或去除 GRH，仍须取得分导子素数误差的解析估计。单有对每个特征相同的粗上界，未必使新项小于原项。

## 独立复核

`python -I -S -B check.py` 用冻结的奇偶、模 5 斜率与模 11 缺口直接枚举 $2\le b\le100$ 的 3,043 个锚纤维，逐纤维计算有理恒等式、分组的两个取等见证及每个分母的导子能量。共 6,086 个取等见证和 2,736 个导子约数类。另对 $Q=220$ 分解单位群，逐一构造全部 80 个特征，在含 20 次单位根的素域中把正、逆特征变换相乘后按导子加总。总能量小于素数，模素数结果可与整数公式精确比对。[程序](check.py) · [复算计数](verification.json)
