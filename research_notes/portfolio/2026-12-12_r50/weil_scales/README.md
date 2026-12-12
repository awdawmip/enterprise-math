# 用不同支撑的两个乘子扩展 Weil 正性窗

在[归一化及形式域](../weil/README.md)不变的条件下，得到两个结果。记 $L$ 为支撑半宽。两者允许任意复振幅，均保留奇部可能为负的极项。

**有限窗。** 用 [Platt–Trudgian 定理 1](https://arxiv.org/pdf/2004.09765v1)（[期刊版](https://doi.org/10.1112/blms.12460)）的弱化零点高度 $H=3\cdot10^{12}$，得到
$$
 \boxed{\quad L=151/50=3.02,\qquad
 Q(f)\ge \exp(-1\,670\,000\,000\,000)\,\|f\|_2^2.\quad} \tag{1}
$$
这覆盖 $\log n<2L$ 即 $2\le n\le419$ 中的全部素数幂。所用两个扩大窗的半宽是 $3.031$、$3.12$。[定量证明及程序说明](finite.md)。在半宽 $239/80$ 及 $11/4$ 上，此前的[角向证书](../weil_packet/README.md)及[初始证书](../weil/README.md)给出较大的余量。

**高度与窗宽。** 存在绝对常数 $L_0,C_1,C_2>0$，若 $L\ge L_0$，Riemann $\zeta$ 的所有非平凡零点在 $|\Im\rho|\le H$ 内均有 $\Re\rho=1/2$，且
$$
 \boxed{\quad\log H\ge e^L+3L-\log L+C_1,\quad} \tag{2}
$$
则
$$
 Q(f)\ge\exp\big(-C_2 L\exp(e^L+2L)\big)\|f\|_2^2 . \tag{3}
$$
[渐近证明](asymptotic.md)用[两端指数加权矩](edge.md)消去全窗做多项式逼近造成的一个 $L$ 因子，再用大支撑的第二个乘子节省高度。与[此前的充分条件](../weil/height.md)相比，所需高度的表达式少了一个量级为 $L^2$ 的因子，余量负对数的上界少了一个量级为 $L$ 的因子。这里没有数值化 $L_0$。式 (1) 另行给出有限证书。

两项研究仅使用指定高度内的零点位置条件，较高处允许偏离临界线。不主张条件最优，不给出新的零点验证高度或全支撑正性。以下证明说明如何组合两个乘子。

## 1. 形式与双尺度引理

先取 $f\in C_c^\infty((-L,L))$，$\|f\|_2=1$，记
$$
 F(z)=\int f(x)e^{izx}dx,\qquad F^\#(z)=\overline{F(\bar z)},\qquad
 G=FF^\#,\qquad D(t)=\Re\psi(1/4+it/2)-\log\pi .
$$
在光滑紧支撑函数 $u$ 的变换 $U$ 上，[Riemann–Weil 显式公式及基础估计](../weil/README.md)为
$$
\begin{aligned}
 \mathcal W(U)&=\sum_{\rho} U((\rho-1/2)/i)\\
 &=U(i/2)+U(-i/2)+\int D(t)U(t)\frac{dt}{2\pi}
 -\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\big(u(\log n)+u(-\log n)\big),\\
 D(t)&>-7,\qquad D(t)\ge\log(|t|/(2\pi))-1/|t|\quad (|t|\ge4).
\end{aligned}
$$
记 $Q(f)=\mathcal W(G)$。几何侧三项依次称为极项、伽马项、平移项，最后一项包含上式负号。

取两个整函数 $h_1,h_2$，分别为支撑于 $[-2a,2a]$、$[-2c,2c]$ 的有限复测度的傅里叶变换，实轴上 $0\le h_i\le1$。设
$$
 A=L+a,\quad C=L+c,\quad J=L+a+c,\quad
 Z_j=\int h_j(t)|F(t)|^2\frac{dt}{2\pi}.
$$
选 $T_2\ge4$、$D_0>0$，使得 $D(t)\ge D_0$ 在 $|t|\ge T_2$ 成立。假定下列界成立。

- 第一项已能给出 $\mathcal W(h_1G)\ge\kappa Z_1$，其中 $\kappa>0$。
- 对 $h_2G$，平移项至少为 $-R_2 Z_2$，极项至少为 $-\beta_2 Z_2$。
- 存在 $\lambda>0$ 使得实轴上 $|t|\le T_2$ 时 $h_2(t)\le\lambda h_1(t)$。

取 $0<\delta<1$，令
$$
 W=(1-h_2)(1-\delta h_1),\qquad h=1-W=h_2+\delta h_1-\delta h_1h_2 .
$$
若全部非平凡零点在 $|\Im\rho|\le H_0$ 内都满足 $\Re\rho=1/2$，其中 $H_0>1$，且
$$
 |W(z)|\le d\,(H_0/|\Re z|)^2\quad (|\Im z|\le1/2,\ |\Re z|\ge H_0),\qquad
 d<1/2,\qquad \eta=72Je^J H_0^2 d ,
$$
则
$$
\begin{aligned}
 Q(f)&\ge(\delta(\kappa-\eta)-(D_0+7)\lambda)Z_1\\
 &\quad+\big((1-\delta)D_0-R_2-\beta_2-16\delta Je^J-\eta\big) Z_2 . \tag{4}
\end{aligned}
$$

此处允许第二个乘子单独在低频损失正性。只需在对应的低频带内使它比第一个乘子充分小。这样，控制未知零点的支撑开销可大于第一个扩大窗的余量所能承受的开销。

## 2. 引理证明

$WG,hG$ 都是支撑于 $[-2J,2J]$ 的光滑函数的变换。$W,h$ 在实轴均取 $[0,1]$ 内的值。因此已验证高度内 $WG$ 的每个零点项均非负。其余零点按 $\rho\mapsto1-\bar\rho$ 配对使和为实。由[相对误差估计 (3)、(4)](../weil/height.md)，
$$
 \mathcal W(WG)\ge-\eta \int h(t)|F(t)|^2\frac{dt}{2\pi}
 \ge-\eta(Z_2+\delta Z_1).
$$
具体地，$hG$ 的反变换模长至多为上述积分值，故复带内 $|hG|$ 至多为该值乘 $4Je^J$。在未验证高度 $|h|\ge1/2$，再用 $\sum_{|\Im\rho|>H_0}|\Im\rho|^{-2}<9$ 即可。

对 $hG$ 先保留 $\delta h_1G$ 的全部贡献。剩余部分 $(1-\delta h_1)h_2G$ 的伽马项至少为
$$
 (1-\delta)D_0 Z_2-(D_0+7)\int_{|t|\le T_2} h_2(t)|F(t)|^2\frac{dt}{2\pi}
 \ \ge\ (1-\delta)D_0 Z_2-(D_0+7)\lambda Z_1.
$$
极项和平移项可直接使用 $h_2G$ 的假设，并估计差项。$h_1h_2G$ 的反变换在整个物理支撑上的模长至多为 $Z_2$，故其两极项绝对值和至多为 $8Je^J Z_2$。又
$$
 2\sum_{n\le e^{2J}}\frac{\Lambda(n)}{\sqrt n}
 \le4J\sum_{n\le e^{2J}}n^{-1/2}\le8Je^J,
$$
故平移项的差额也至多为 $\delta\,8Je^J Z_2$。全部合并即证 (4)。式 (1)、(3) 都按[原证书第 6 节](../weil/README.md)的缩入支撑和光滑逼近，延拓至在 $[-L,L]$ 支撑、$\int\log(2+|t|)|F(t)|^2dt<\infty$ 的整个形式域。

---

母题 [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json)，R50，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导与复算。本文为知情研究，未作独立审查。原[小窗任务](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md)的证书要求及接纳状态均不变。不主张文献优先权或 P000 原生认证。
