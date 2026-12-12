# 固定参数三点窗的必要条件与充分构造

以下只用
$$
 f(m)=\rho m+c+d/m,\qquad
 9<d<10,\qquad E=400000,\qquad |e_m|=|f(m)-j_m|\le E/m^2
$$
定义近点，$m\ge10^8$ 和 $j_m$ 为整数。令 $H(L)$ 为 $[L,2L)$ 中的近点数。若三个以上近点同时出现，已有 [1118](../../../portable_direct/2026-11-27_r6_prefix1118_determinant_collinearity.md) 的共线性与 [1121](../../../portable_direct/2026-11-27_r6_prefix1121_signed_curvature_sharp_box.md) 的曲率界。以下保留截距与斜率误差之间的二次关系。

## 1　同一条整线上的抛物线约束

设 $n=H(L)\ge3$，$L$ 充分大。记 $a,z$ 为首尾近点，$b$ 为序列中间的一个点。把共线方程写成
$$
      qj_m=pm+h,\qquad q>0,\quad (p,q)=1,\qquad
      \delta=\rho-p/q,\quad\eta=h/q-c .
$$
简要复述所需的有限关系。三点的整行列式
$(z-b)j_a-(z-a)j_b+(b-a)j_z$ 绝对值不超过
$d(b-a)(z-b)(z-a)/(abz)+2E/L$。对 $t=b/a,\ u=z/a$，分式至多 $(t-1)(2-t)/(2t)<1/10$，因为 $u\le2$ 且 $5t^2-14t+10>0$。固定 $d<10$ 后，充分大的 $L$ 使整行列式为零。对任意三点适用，所以共线。线上的间距为 $q$ 的倍数。三点残差恒等式给出
$$
 d(b-a)(z-b)\le E\left(w b z/a+a z/b+(1-w)ab/z\right)<4EL,\qquad
                         w=(z-b)/(z-a).
$$
末式的严格界见[三点界的因式分解](../r6_cheb/pairs.md)。因两个间距都至少为 $nq/4$，得
$$
              (nq)^2<64 EL/d,\qquad z-a<32EL/(dnq).                    \tag{1}
$$
从首尾方程消去 $\delta$，得到
$$
      \eta=d(1/a+1/z)-(z e_a-a e_z)/(z-a).
$$
误差绝对值不超过 $4E/((n-1)qL)\le6E/(nqL)$。由 (1)，对任何一个近点 $m$，
$$
 \left|\eta-\frac{2d}{m}\right|\le \frac{38E}{nqL}.
$$
此处 $2/m$ 与 $1/a+1/z$ 的差至多 $(z-a)/L^2$。关键是代回同一条残差方程后线性项消失，
$$
 \boxed{\quad
 \delta-\frac{\eta^2}{4d}=\frac{e_m}{m}
                -\frac{(\eta-2d/m)^2}{4d}.\quad}                       \tag{2}
$$
因此
$$
             |\delta-\eta^2/(4d)|
                 \le\frac{425 E^2}{d\,n^2 q^2 L^2}.                    \tag{3}
$$
第一项用 (1) 支付 $64E^2/(d\,n^2 q^2 L^2)$，另一项系数为 $38^2/4$。在 $q$ 充分大时，$\eta$ 介于 $d/(2L)$ 和 $3d/L$，$\delta$ 为正且与 $L^{-2}$ 同阶。

若截距 $c$ 固定无理，沿任何 $L\to\infty$ 的三点窗都有 $q\to\infty$。否则有界分母的 $h/q$ 趋于 $c$，矛盾。这一条对可变的 $\rho$ 也成立。若 $c$ 有理而固定 $\rho$ 无理，由 $\delta=O(L^{-2})$ 同样有 $q\to\infty$。但 $c=A/B$ 给出 $1/(Bq)\le\eta=O(L^{-1})$，与 (1) 矛盾。若 $\rho$ 有理，$\rho m+c$ 模一的可能值有限。最终非零余数不命中，零余数也因 $d/m>E/m^2$ 而不命中。因此固定有理 $c$ 或固定有理 $\rho$ 时，对每个固定参数三元组只有有限多个加倍窗可含三个近点。

## 2　幂次增长所需的精确尺度

取 $0\le\alpha<1/2$，记 $T=1/(1/2-\alpha)$。假定固定无理 $c$ 的某个大窗有 $n\ge3$ 及 $n\ge L^\alpha$。由 (1)、(3)，存在同分母的 $p,h$ 使
$$
 \begin{aligned}
        q&\ll L^{1/T},\\
    0<h/q-c&\ll q^{-T},\\
    \left|\rho-\left(\frac pq+\frac{(h/q-c)^2}{4d}\right)\right|
                   &\ll q^{-3T}.
 \end{aligned}                                                        \tag{4}
$$
末式用 $q^{-2}L^{-2-2\alpha}\ll q^{-2-(2+2\alpha)T}=q^{-3T}$。在三点情形 $T=2$，截距误差尺度为 $q^{-2}$，斜率在显式抛物线上的横向误差尺度为 $q^{-6}$。旧的 $0<\rho-p/q\ll q^{-4}$ 必要条件因而还能收紧两次幂。

记 $\mu=\mu_+(c)$ 为从上方有理逼近 $c$ 的指数。按定义，任取有限 $\nu>\mu$，所有充分大 $q$ 都有 $\eta\ge q^{-\nu}$。那么 $q\gg L^{1/\nu}$，结合 (1) 得
$$
 \limsup_{L\to\infty}\frac{\log\max(1,H(L))}{\log L}
                   \le \frac12-\frac1\mu.
$$
当 $\mu=\infty$ 时直接用 (1)。固定参数还总有 $H(L)=o(\sqrt L)$，因为三点窗必有 $q\to\infty$，其余窗至多两点。若
$\lambda_+(c)=\liminf_{q\to\infty} q(\lceil qc\rceil-qc)>0$，
则 $q\gg\sqrt L$，所以 $H(L)$ 甚至有与 $\rho$ 无关的统一上界。

## 3　反向构造与加倍窗对齐

固定 $c,d$。令 $0<\eta=h/q-c$ 很小，$q\le2/\sqrt\eta$，$(p,q)=1$，取
$$
       m_*=\frac{2d}{\eta},\qquad
       \rho=\frac pq+\frac{\eta^2}{4d}+\epsilon,\qquad
       |\epsilon|\le\eta^3 .
$$
令 $[L,2L)$ 为从 $10^8$ 起加倍的网格中包含 $m_*$ 的那个窗。只要
$$
 m\equiv-hp^{-1}\bmod q,\qquad m\in[L,2L),\qquad
                |m-m_*|\le8\sqrt{m_*},
$$
就能取整数 $j_m=(pm+h)/q$，且
$$
       e_m=\frac{d(m-m_*)^2}{m m_*^2}+\epsilon m,\qquad
       m^2|e_m|\le128d+(4d)^3<400000.
$$
当 $m_*$ 充分大时，至少一侧从 $m_*$ 起有长度 $8\sqrt{m_*}$ 的半开区间落在本窗，因为较长的一侧至少有 $L/2\ge m_*/4$。在该侧至少得到
$$
                   \left\lfloor8\sqrt{m_*}/q\right\rfloor
$$
个近点。由 $q\le 2/\sqrt\eta$，此数至少为 16。这里要求的斜率区间在同一窗内逐点都有效。特别地，对固定 $\eta$，若把 $h/q$ 用同一有理数的多个整数倍表示，各个斜率中心的修正 $\eta^2/(4d)$ 完全相同。这一点在计算[斜率切片维数](dimension.md)时决定了可用的中心间距。
