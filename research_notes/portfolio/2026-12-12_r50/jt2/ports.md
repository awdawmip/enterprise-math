# 对原始 Legendre 与 Jacobi 量的推论

本篇只使用已公开的来源和 [原截断定理](proof.md)。源推导及其归属保留。符号在本篇内恢复原来的正分支约定，尤其 $h$ 是加权和，$\Phi$ 是 Jacobi 参数多项式，$R_p$ 是独立给定的反射标量。它们与 [素数幂证明](powers.md) 中用于插值的记号分开。

## 1　来源与同一个加权和

限定 $p\equiv13,19\bmod24$，令 $m=(p-1)/6,\ n=2m$，系数环为
$\mathbf Z_{(p)}[t]/(2t^2-1)$。特别 $t^{-1}=2t$，约化后 $t^p=-t$。保留 $t,-t$ 两个位置。写
$$
 u_k=\frac{(1/6)_k(1/3)_k}{(k!)^2},\quad B_k=2^{-k}u_k,\quad
 g=\sum_{k=0}^{p-1}B_k,\quad
 h=\sum_{k=0}^{p-1}(12k+1)B_k.
$$
[终止 Jacobi 归约](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_TERMINATING_JACOBI_JET_CERTIFICATE_RETURN_20260828.md) 与 [相应记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/driver_reviews/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_TERMINATING_JACOBI_JET_CERTIFICATE_DRIVER_REVIEW_20260908.md) 给出 CM0、SIMPLE 和两位精度的标量接口。即 $P_n(T)=Q_m(T^2)$ 满足 $Q_m(1/2)\equiv0$、$Q'_m(1/2)\not\equiv0\bmod p$，并有
$$
 g\in p\mathbf Z_{(p)},\qquad h\equiv -6Q'_m(1/2)\pmod p .
$$
此处 $P_n$ 表示普通 Legendre 多项式。下文才定义 $G=g/p$，与旧文有时用 $G_p$ 表示的原始 $g$ 区分。既有 [D24 首位结论](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/driver_reviews/mcp/MCP-98288d02291d47c9b0ebffd45b7e3be7/354f25b387a48ff263a2/D24_UR_JT0_DRIVER_REVIEW_20260924.md) 和 [JT2 一阶转用](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/JT2_ONHOUR_D24_UR_NORM_JET_TRANSFER_20261202_6d289bec.md) 只依赖模 $p^2$ 的加权和。这里要取到模 $p^3$。

[正分支原始反射式](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_REFLECTED_DERIVATIVE_PRODUCT_BRIDGE_RETURN_20260827.md) 为
$$
 R_p=2\sum_{i=1}^{m} B_i\sum_{\ell=1}^i(6(i-\ell)+1) C_\ell,
 \qquad C_\ell=\frac{2^{\ell-1}((\ell-1)!)^2}
 {18(5/6)_\ell(2/3)_\ell}\pmod p .
$$
这个值独立于待算的 $\Delta_p$。由 [既有整式尾项](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r6_jt2_clausen_cubic_tail_64ef56bb.md) 以及 [反射式逐项对应](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261107_onhour_d25_frozen_R_clausen_exact_bridge.md)，
$$
 gh-W_p\equiv p^2 R_p\pmod{p^3}.
 \tag{A}
$$
这里 $W_p$ 与 [定理 (1)](proof.md) 逐项相同。为便于检查常数，Clausen 平方的系数为
$(1/2)_k(1/3)_k(2/3)_k/(k!)^3$，在 $z=1/2$ 加权 $1+6z\partial_z$ 正好给分母 $216^k$ 的和。乘积中总下标小于 $p$ 的项由此用尽。其余模 $p^3$ 仅保留低下标 $i\le m$ 和高下标 $p-\ell$ 的两种次序，$1\le\ell\le i$。两种次序合并后的权是 $2(1+6(i-\ell))\bmod p$，并且
$$
 \frac{B_{p-\ell}}{p^2}\equiv
 2^{\ell-1}\frac{u_{p-\ell}}{p^2}\equiv C_\ell\pmod p .
$$
在此用到的高位归一化为 $u_{p-1}/p^2\equiv1/10$，逆向比值为
$18\ell^2/((6\ell+5)(3\ell+2))$，乘 $2^{\ell-1}$ 后的比值改为分子 $36\ell^2$。这也解释了 (A) 中不能漏掉这一整个边界。另见 [线性时间尾项递推](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/JT2_CLAUSEN_INHOMOGENEOUS_SQUARE_LINEAR_TAIL_20261202_172e7edf.md)。

## 2　两位接口

这里 $\varepsilon=(\frac p3)=1$。[原截断定理](proof.md) 将 (A) 化为
$$
 gh\equiv p+p^2R_p\pmod{p^3}.
$$
因此
$$
 \boxed{Gh\equiv1+pR_p\pmod{p^2},
 \qquad \Delta_p=\frac{Gh-1}{p}\equiv R_p\pmod p.}
 \tag{B}
$$
这给出 [所留 LIFT 标量](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-ENTERPRISE-BRC-HALF-COUPLING-INERT-PLUS-D24-SECOND-DIGIT-LIFT_610cb297.md) 的两类素数上的值。没有用有限检验推断全称式。

为将 (B) 写回源量，保持截断点 $6m=p-1$ 不动，记
$$
 \Phi(x,z)=\sum_{k=0}^{6m}\frac{(-x)_k(-2x)_k}{(k!)^2}z^k,\qquad
 \Psi(x,z)=(1+12z\partial_z)\Phi(x,z).
$$
以下右侧在 $(m,1/2)$ 取值。因 $m-p/6=-1/6$，先做有限多项式 Taylor 展开，再按已经成立的整除性除以 $p$，有
$$
 G\equiv\frac{\Phi}{p}-\frac{\Phi_x}{6}+\frac{p\Phi_{xx}}{72},\qquad
 h\equiv\Psi-\frac{p\Psi_x}{6}\pmod{p^2}.
$$
由 (B) 得原始 JT2 式
$$
 \boxed{\displaystyle
 \left(\frac{\Phi}{p}-\frac{\Phi_x}6+\frac{p\Phi_{xx}}{72}\right)
 \left(\Psi-\frac{p\Psi_x}6\right)\equiv1+pR_p\pmod{p^2}.}
$$
保留全部 $k>2m$ 的项对二阶导数的贡献。若在 $x=m$ 处仅看未微分的非零项，就没有理由得到这个两位式。

## 3　与原 Legendre 归约的关系

沿用 [原始 Sun 奇偶缺陷消元](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/EMW59A_JT2_UR_SUN_PARITY_DEFECT_RETURN_EF9380_20260910.md) 中的 EQUIV、BL 和最后的除法归一化。令 $I_n'=P_n^2,\ I_n(0)=0$，因 $2n+1<p$，其系数均为 $p$ 整。该归约保留了 $x^p$ 项和 $t^p=-t$ 的交换符号，给出
$$
 9\frac{P_n(t)}p\frac{P_n'(t)}{t}
   -2\frac{I_n(t)}t-3
 \equiv 3\big[1-G(-6Q'_m(1/2))\big]\pmod p.
$$
按 (B)，右边为零。故
$$
 9P_n(t)P'_n(t)\equiv p(2I_n(t)+3t)\pmod{p^2}.
$$
相应地，对 $B(x)=P_{p-1}(-1/3,x)$ 的旧记号，EQUIV 和 BL 依次给出
$$
 3B(t)P'_n(t)\equiv-pt,\qquad
 (P_{2n}(t)+2P_n(t))P'_n(t)\equiv-pt\pmod{p^2}.
$$
这部分是同一首位归约的应用，保留已有工作的归属。本篇不进行 [独立证书核验](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/EMW59A_JT2_INDEPENDENT_CERTIFICATE_AUDIT_20260909.md) 或 [正式集成](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/EMW59A_JT2_FINAL_INTEGRATION_20260909.md)，也未将新的证明视作满足这些程序的前提。

[有限复算](ports.py) 分别从二项式、$B_k$、原始 $x$ 变量二阶展开、反射递推和 Legendre 系数计算 [七个样例](ports.json)，包含 $p=19,373$ 的非零边界 $12,196$ 及 $p=13,1171$ 的零边界。
