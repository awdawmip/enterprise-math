# Weil 正性窗扩至半宽 $239/80$

**定理。** 设 $L=239/80=2.9875$，$f\in L^2(\mathbb R,\mathbb C)$ 支撑在 $[-L,L]$，且
$\int \log(2+|t|)|F(t)|^2dt<\infty$，其中 $F(t)=\int f(x)e^{itx}dx$。在[原显式公式 (1)](../weil/README.md) 的归一化下，

$$
 \boxed{Q(f)\ge \exp(-1\,520\,000\,000\,000)\|f\|_2^2.} \tag{1}
$$

本窗的平移范围为 $\log n<2L$，即 $2\le n\le393$，其中只保留素数幂。扩大窗用于证明，有 101 个素数幂。下界很小，改善的是窗宽。对半宽不超过 $11/4$ 的窗，仍可用[此前较强的下界](../weil/README.md)。

外部输入为 [Platt–Trudgian 定理 1](https://arxiv.org/pdf/2004.09765v1)（[期刊版](https://doi.org/10.1112/blms.12460)）的弱化值 $H=3\cdot10^{12}$。全部非平凡零点 $\rho$ 在 $|\Im\rho|\le H$ 内均满足 $\Re\rho=1/2$。本文没有重算这一高度，也没有假设更高处满足 RH。作者线研究，未作独立审查，不推出任意支撑上的正性。

## 1. 为什么要用角变量

用几何侧的伽马因子压过素数幂平移需要很高的频率。对每个扩大窗上的分量，我们先严格消去前 $M$ 阶矩，再用 $x=A\cos\theta$ 度量矩消失对频率的限制。全局频率门槛约为 $M/A$。靠近窗端时，局部门槛还要除以 $|\sin\theta|$。这部分增益正好可以作为非负势从素数幂算子中扣除。

另一次角变量用于制造这些矩。对位移 $a\cos\theta$ 作加权傅里叶展开，舍去适量低阶项。所留各项必然有足够多的零矩。权重集中在 $|\sin\theta|$ 接近 1 处，可使低阶项的总和在未验证高度迅速变小。这样允许 $M$ 接近 $aH$，而 $a$ 是支撑半宽的实际开销。

## 2. 记号及分解

先取 $f\in C^\infty_c((-L,L))$，$\|f\|_2=1$。记 $F^\#(z)=\overline{F(\bar z)}$，$G=FF^\#$，$D(t)=\Re\psi(1/4+it/2)-\log\pi$。对光滑紧支撑函数 $u$ 的同号变换 $U$ 采用

$$
\mathcal W(U)=\sum_\rho U(z_\rho)
=U(i/2)+U(-i/2)+\int_{\mathbb R} D(t)U(t)\,\frac{dt}{2\pi}
-\sum_{n\ge 2}\frac{\Lambda(n)}{\sqrt n}\big(u(\log n)+u(-\log n)\big),
\qquad z_\rho=(\rho-1/2)/i.
$$

所有非平凡零点计重数。$Q(f)=\mathcal W(G)$。取

$$
\begin{aligned}
 A&=3031/1000,&a&=A-L=87/2000, &M&=130\,350\,000\,000,\\
 k&=10^6,&\epsilon&=1/1000, &T&=(1-\epsilon)M/A,\\
 K&=32,&R&=566/25, &B&=44\,000\,000\,000,\qquad\delta=10^{-65}.
\end{aligned}
$$

[乘子构造](packet.md)给出整函数 $h=h^\#$，实轴上 $0\le h\le1$。有以下三个性质。

1. $hG$ 来自支撑于 $[-2A,2A]$ 的光滑函数。在几何侧可将它分解为非负加权的一族 $\widehat g\widehat g^\#$。每个 $g$ 光滑，支撑于 $[-A,A]$ 且满足
$$
 \int_{-A}^A x^j g(x)\,dx=0\qquad(0\le j<M). \tag{2}
$$
2. 对 $|\Im z|\le1/2$、$|\Re z|\ge H$ 有
$$
 |1-h(z)|\le 10^{-50}(H/|\Re z|)^2 . \tag{3}
$$
3. 保留的总质量为
$$
 Z=\int_{\mathbb R} h(t)|F(t)|^2\frac{dt}{2\pi}
 \ \ge\ \tfrac12\delta(7/100000)^M e^{-2LB}. \tag{4}
$$

## 3. 两侧估计

对每个 $g$，写
$$
 V(x)=-\log\max\!\left(\sqrt{1-x^2/A^2},1/K\right),\qquad
 P_A g(x)=\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
 \big(g(x+\log n)+g(x-\log n)\big).
$$
[矩与势的估计](potential.md)给出
$$
\begin{aligned}
 &2\Re\big(\widehat g(i/2)\overline{\widehat g(-i/2)}\big)
 +\int_{\mathbb R}D(t)|\widehat g(t)|^2\frac{dt}{2\pi}
 \ \ge\ (R+1/500)\|g\|_2^2+\int_{-A}^A V(x)|g(x)|^2dx,\\
 &\langle g,(P_A-V)g\rangle\le R\|g\|_2^2 .
\end{aligned}
$$
第一行保留了可能为负的极项，第二行用整数证书控制整个连续窗上的平移。相减并按分解求和，得 $\mathcal W(hG)\ge Z/500$。

对 $W=1-h$ 则用零点侧。已验证高度内所有 $W(z_\rho)G(z_\rho)$ 非负。高处零点按 $\rho\mapsto1-\bar\rho$ 配对，$z_\rho$ 和 $\bar z_\rho$ 对应的项之和为实。由 $hG$ 在实轴非负，反演得其反变换逐点模长至多为 $Z$，再变换得带内 $|h(z)G(z)|\le4Ae^A Z$。由 (3)，未验证高度有 $|h(z_\rho)|\ge1/2$。用[零点尾界 (2)](../weil/README.md) 或直接用[相对估计 (4)](../weil/height.md)，得到
$$
 \mathcal W(WG)\ge-72 A e^A H^2\,10^{-50} Z\ge-10^{-15}Z.
$$
所以 $Q(f)\ge Z/1000$。由 (4) 及
$$
 2LB+9.57M+160<1\,520\,000\,000\,000,\qquad
 \log(100000/7)<9.57,\quad \log(2000/\delta)<160
$$
即证 (1)。最后按[固定窗证明第 6 节](../weil/README.md)缩入支撑、光滑逼近并恢复齐次性。这里在整个形式域上都按连续延拓解释 $Q$，无须逐项延拓零点和。

## 4. 复算与归属

在本目录执行 `python3 -BI verify.py | cmp - checked.json`。需要 Python 3.10 以上的标准库及 [原有的有理对数函数](../weil/verify.py)。[程序](verify.py)从常权重生成候选，再另行逐格验证每个平移和势的界。所有断言仅用整数、有理数。下游若只引用第二个不等式，可单独复算 `schur()`。输出见 [checked.json](checked.json)，含两个程序及生成权重的 SHA-256。程序没有枚举零点或 $M$ 个矩，分析部分由上述推导给出。

- 母题 [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json)，R50，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导与计算。[原任务](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md) 的小窗交付条件与接纳状态保持原样。本稿仅为作者数学推导，无 P000 原生验收含义，未主张文献优先权。
- 下一步可分别优化靠近窗端的局部频率门槛和乘子的支撑开销。也可尝试在 $M$ 个普通矩之外加入以两个端点为中心的指数加权矩，精细调整频率门槛随位置的分布。
