# 反向估计 Weil 窗能排除多大的零点偏离

设 $Q$ 是[原证书第 1 节](../weil/README.md)的 Riemann–Weil 二次型，$L$ 为支撑半宽。令
$$
 \mathsf P(L)\quad\Longleftrightarrow\quad
 Q(f)\ge0\quad\text{对所有 } f\in C_c^\infty((-L,L),\mathbb C).
$$

**定理。** 取 $Y\ge0$，$D=\log(22+2Y)$。若 $\mathsf P(L)$ 成立且 $L\ge128D$，则 Riemann $\zeta$ 在 $|\Im\rho|\le Y$ 内的所有非平凡零点满足
$$
 \boxed{\displaystyle
 \left|\Re\rho-\tfrac12\right|
 \le \exp\!\left(-\frac{L\log D}{256D}\right).} \tag{1}
$$
等价地，若某一非平凡零点的虚部为 $T$，偏离量 $\sigma=|\Re\rho-1/2|>0$，置 $D_T=\log(22+2|T|)$，那么一旦
$$
 L>\max\!\left(128D_T,\ \frac{256D_T}{\log D_T}\log(1/\sigma)\right),
$$
便存在该窗内的光滑紧支撑函数使 $Q(f)<0$。没有关于其它零点、最小间距、单性或已经验证高度的前提。一次出现的非实频点即能触发结论，允许多个极近的零点同时被检出。

这里的方向是从窗上正性推零点窄带。此前[从有限高度验证推出正性](../weil_scales/README.md)使用相反方向的假设。两个充分条件相距很远，本定理不把正性传递到更宽的窗，也没有给出新的 RH 验证高度。即使 (1) 的右端很小，零点是否**恰在**临界线上仍需另外论证。

## 1. 更细的局部结论

设 $\rho_*$ 为偏离量 $\sigma>0$、纵坐标 $T$ 的零点。由对称性，可取 $\rho_*=1/2+\sigma+iT$。写 $z_\rho=(\rho-1/2)/i$，令
$$
 \begin{aligned}
 \mathcal S_T&=\{z_\rho-T:|\Im\rho-T|\le8\},\qquad d=|\mathcal S_T|,\\
 \Lambda_*&=\sum_{\xi\in\mathcal S_T}
       \log^+\!\left(\frac1{\max(\sigma,|\xi+i\sigma|)}\right).
 \end{aligned}
$$
这里集合中的点**不**计重数，显式公式及下文的零点计数均计重数。$\Lambda_*$ 与 von Mangoldt 函数无关。取任意 $D\ge\log(11+|T|)$，置 $B=3+D/2$。[局部插值构造](interpolation.md)直接证明
$$
 \mathsf P(L)\ \Longrightarrow\
 \lfloor 2L\rfloor\log 3\le 7d+\Lambda_*+\tfrac12\log(68B). \tag{2}
$$
当 (2) 失效时，该构造用 $[T-8,T+8]$ 内的零点生成一个负方向，高处及远处的零点只用总量上界。即使 $\mathcal S_T$ 里有非常近的点，估计也只收取截到 $\sigma$ 的对数代价。

比如若另知中心附近的不同频点 $\xi\in\mathcal S_T$ 满足
$$
 \#\{\xi:|\xi+i\sigma|<v\}\le a_0+a_1 Dv\qquad (0<v\le1),
$$
则 $\Lambda_*\le a_0\log(1/\sigma)+a_1D$，因为每个对数等于相应示性函数在 $[\sigma,1]$ 上按 $dv/v$ 的积分。这一额外计数假设可用于 (2)，定理 (1) 不使用它。

## 2. 无间距条件的推导

定义
$$
 \Delta(T,D)=\max_{|\Im\rho-T|\le D^2}|\Re\rho-1/2|,\qquad
 b=\log D.
$$
由[零点局部计数](count.md)，在 $\mathsf P(L)$ 下，任意上述 $T,\sigma,D$ 均满足
$$
 2L\le120D+
 44D\left(\sqrt{\Delta(T,D)}+\frac2b\right)\log(1/\sigma).
 \tag{3}
$$
这里 $\Delta$ 可能远大于 $\sigma$。保留这项可以沿附近零点逐步增强结论。

现在取定理中的 $D$，对 $|T|\le2Y+11$ 均可用 (3)。若有 $|T_0|\le Y$ 的零点违反 (1)，则 $K_0=\log(1/\sigma_0)<Lb/(256D)$。对任意已经找到的零点，若 $|T_j|\le2Y+11$ 且 $K_j=\log(1/\sigma_j)\le K_0$，由 (3)、$L\ge128D$ 得
$$
 \sqrt{\Delta(T_j,D)}\,K_j>\frac{L}{64D}\ge2,
$$
因 $2-120/128-88/256>44/64$。于是
$$
 \sqrt{\Delta(T_j,D)}>4/b,\qquad \Delta(T_j,D)>2\sigma_j .
$$
后一式用 $\sqrt{2s}\log(1/s)\le2\sqrt2/e<2$ 对 $0<s\le1/2$ 成立。取一个达到该最大偏离的零点为下一点，就有
$$
 |T_{j+1}-T_j|\le D^2,\qquad
 \sigma_{j+1}>16/b^2,\qquad \sigma_{j+1}>2\sigma_j.
$$

若 $b\le4$，第一步即与 $\Delta\le1/2$ 冲突。若 $b>4$，在 $1+\lceil2\log_2 b\rceil$ 步内偏离量必超过 $1/2$。在整个过程中，位移总和至多为
$$
 (3+4b)D^2<D^3<e^D/2=11+Y.
$$
的确，$D=e^b>50$，$3+4b<e^b$ 从 $b=4$ 起成立，$2D^3<e^D$ 从 $D=50$ 起成立。因此每步都在允许的纵坐标范围内。矛盾证明 (1)。

由此也得到只需一列窗的判据。若存在无界的 $L$ 序列使 $\mathsf P(L)$ 成立，则任意固定高度上令 $L$ 趋于无穷，得到 RH。反向由零点侧逐项非负即得。这个等价关系本身是经典 Weil 判据的直接后果，本稿着重于 (1)、(2) 对单个窗的量化。

## 3. 算术复算和范围

[复算程序](verify.py)沿用[有理对数包围](../weil/verify.py)。在本目录运行 `python3 -BI verify.py | cmp - checked.json`，需要 Python 3.10 以上的标准库。程序检查插值、计数和最后迭代中的数值常数，并给出三个**假设**窗宽，见[输出](checked.json)。

|目标高度 $Y$|若能在该半宽证明 $\mathsf P(L)$|由 (1) 可推的偏离上界|
|---:|---:|---:|
|$10^{13}$|$52\,759$|$<10^{-10}$|
|$10^{30}$|$96\,879$|$<10^{-10}$|
|$10^{100}$|$250\,151$|$<10^{-10}$|

表中这些大窗的正性均未证明。程序不生成假想的零点，也不重做任何高度认证。下一步可研究怎样用同一簇的多个独立负方向，给出窗内负谱个数与不同非实频点数的双向不等式。

---

母题 [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json)，R50，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导及复算。本文为知情研究，未作独立审查，不改变原[固定窗任务](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md)的条件与状态，也不主张文献优先权或 P000 原生认证。
