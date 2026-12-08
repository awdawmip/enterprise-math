# 冻结 R17 合数块合并系数的完整余核

本文处理真实 R17 合数块在固定整数闭窗上的系数表示。固定原源索引、原除数权、轮筛、观测及 Gram 归一化。候选修正作用于合并系数的形式表示。对其分解的结果可回到原观测逐点核对。研究来源为原任务及 R17 的完整公式，状态为独立作者检查。[原任务](https://github.com/awdawmip/enterprise-math/blob/41ed5b5e9a62a9c63af61cb98ed44053b6666b26/research_tasks/RS-RST-EXACT-QUADRATIC-REPAIR-20261204.md) · [冻结 R17 原式 §§1–2](https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/REPORT.md) · [原合并程序](https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/arithmetic/composite_blocks.py)

## 源、目标和合法坐标

R17 的三个正式实例为 $(X,R,w)=(64,16,6),(128,32,30),(256,64,30)$，其中 $w$ 为平方自由轮筛。除数权固定为
$$
\lambda_d=d\sum_{j\le R/d}\frac{\mu(j)\mu(dj)}{\varphi(dj)}.
$$
三个 $R$ 都被 $4$ 整除，故 $\lambda_R=R\mu(R)/\varphi(R)=0$。取形式输入空间 $U=\mathbb Q^{\{1,\dots,R-1\}}$，目标空间 $V=\mathbb Q^{\mathcal I}$，其中 $\mathcal I=\{\mathrm{lcm}(a,d):1<a\mid w,\ 1\le d<R\}$。$\xi_d$ 是表示系数的增量坐标，算术输入始终使用上述固定 $\lambda_d$。沿用 R17 的容斥合并，定义
$$
D:\ U\to V,\qquad
(D\xi)_\ell=-\sum_{\substack{1<a\mid w,\ d<R\\\mathrm{lcm}(a,d)=\ell}}\mu(a)\xi_d.
$$
原合数块的系数目标 $t=D\lambda$，经 $Z(y)=\sum_n\Omega_y(n)$ 合成原始观察 $B_w(x)=\sum_{\ell\in\mathcal I}t_\ell Z(x/\ell)$。冻结的直接求值仍从 $\mathbf1_{(n,w)>1}\sum_{d\mid n}\lambda_d$ 和原 $\Omega_x(n)$ 计算 $x=X,\dots,2X$ 的全闭窗。

## 核和像的显式分解

设 $e_j$ 为相应坐标的单位向量。若 $(d,w)>1$，任选一个共同素因子 $p$。在包含 $a=1$ 的容斥和中，将除数对 $a,pa$ 配对，二者的最小公倍数位置相同、系数相反。去掉 $a=1$ 后得到 $D e_d=e_d$。若 $(q,w)=1$，则
$$
D e_q=\sum_{1<a\mid w}\sigma_a e_{qa},\qquad \sigma_a=-\mu(a)\in\{-1,1\}.
$$
因此，所有 $\ell<R$ 的输出坐标独立可取。对于每个 $(q,w)=1$、$q<R$，记 $T_q=\{qa:1<a\mid w,\ qa\ge R\}$。非空 $T_q$ 的尾部必须为一个倍数的符号向量，且这些集合两两不交。其余 $\ell\ge R$ 若出现于 $\mathcal I$，是恒为零的行。这些行恰好是含某个 $p^2$（$p\mid w$）的外侧标签。若一个外侧标签的轮筛素因子都只出现一次，则移去这些素因子得到唯一的互素部分 $q<R$，它属于相应的 $T_q$。这也给出可实现性，因为先用每个 $e_q$ 设定其尾部倍数，再用 $e_d$ 修正全部内部坐标。

只有 $T_q$ 为空的原始坐标 $q$ 可在核中自由选择。对应的核向量为 $\sum_{a\mid w}\mu(a)e_{qa}$，这些向量以各自不同的互素坐标 $q$ 为主坐标，形成一组基。故
$$
\dim\ker D=\#\{q\ge1:qw<R,\ (q,w)=1\},\qquad
\operatorname{rank}D=(R-1)-\dim\ker D.
$$
三组实例都只有 $q=1$。在 $w=6$ 时，核向量为 $e_1-e_2-e_3+e_6$。

## 完整障碍与反解

对每个非空 $T_q$，取其最小元素 $h_q$ 作为代表。定义 $C_*$ 的坐标为

- 每个恒零行 $\ell$ 的 $f_\ell$。
- 每个非代表尾部坐标 $\ell\in T_q\setminus\{h_q\}$ 的 $f_\ell-\sigma_{\ell/q}\sigma_{h_q/q}f_{h_q}$。

取 $B$ 将各障碍坐标回填至其对应的 $\ell$，别处填零。则 $C_*B=I$。上节证明 $\ker C_*=\operatorname{im}D$。因此 $P=BC_*$ 给出精确分解 $f=(I-P)f+Pf$，并有 $C_*(I-P)=0$。对可解部分，设 $\xi_q=\sigma_{h_q/q}f_{h_q}$（尾部非空）或 $\xi_q=0$（尾部为空）。先写入这些 $q$，再取
$$
\xi_d=f_d-\sum_{q:\ d/q\mid w,\ d/q>1}\sigma_{d/q}\xi_q,\qquad (d,w)>1,\ d<R,
$$
求和仅用 $(q,w)=1$ 的 $q$。每个 $d$ 的和至多一项。于是 $D\xi=(I-P)f$。选择 $\xi_q=0$ 的规范去除全部核自由度。

例如 $(X,R,w)=(64,16,6)$ 时，$18$ 和 $24$ 都是恒零行。取 $g=3e_{18}-4e_{24}$。它通过 R17 的原倒数矩检查，因为 $3/18-4/24=0$，但在完整障碍中有 $3$、$-4$ 两个非零坐标。精确秩从 $14$ 增至 $\operatorname{rank}[D\mid g]=15$。合法输入 $y=2e_2-3e_3$ 同样保持原平均值约束 $\sum_\ell y_\ell/\ell=0$，受限逆以同名坐标提升并逐项还原它。以候选表示系数 $t-y-g$ 为例，目标 $t$ 减去候选产生缺陷 $f=y+g$，因此 $Pf=g$、$D L(I-P)f=y$。这两个明示向量用于检验实际 R17 映射的可实现性。原冻结算术缺陷或原权重从未用这两个检验向量代替。

## 成本与闭窗检查

| $(X,R,w)$ | $\dim U$ | $\dim V$ | $\operatorname{rank}D$ | $\dim\ker D$ | 完整余核维数 | 原观察逐点复算 |
|---|---:|---:|---:|---:|---:|---:|
| $(64,16,6)$ | 15 | 21 | 14 | 1 | 7 | 65 |
| $(128,32,30)$ | 31 | 91 | 30 | 1 | 61 | 129 |
| $(256,64,30)$ | 63 | 169 | 62 | 1 | 107 | 257 |

准备步骤需枚举 $(R-1)(\tau(w)-1)$ 个原容斥项、合并得到 $\mathcal I$，并确定独立坐标；验证器另做有理消元校验秩。投影每个障碍至多一次加减，反解每个输出参数也至多一次加减。已建索引后，单个密集向量的分解和反解用 $O(\dim V+\dim U)$ 次读取或有理操作。每个输出参数至多是两个输入数的带符号和，有 $\|\xi\|_\infty\le2\|f\|_\infty$。若输入各有理数的分子与分母绝对值均小于 $2^b$，输出分子绝对值小于 $2^{2b+1}$、分母小于 $2^{2b}$。这同时适用于障碍坐标。

验证器用固定算术权重独立重建每个窗口的闭整数总能量、对角项和非对角项，三组九个有理数的摘要与冻结证书一致。规范移位通过 $D$ 的像与原合并目标逐项比较。对角项始终由原源分解直接读取，避免把合并表示中的规范变动用作换源。原直接算术前缀已提供精确 Gram 值，本分解的成本收益限于可行性检查与反解；当前实例无需为原 Gram 的数值核验引入非线性迭代。任意尺寸的完整二次修正、累计位移不变量及收敛仍留原任务。[冻结原证书](https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/arithmetic/composite_blocks_certificate.json) · [独立回执](verification_output.json)
