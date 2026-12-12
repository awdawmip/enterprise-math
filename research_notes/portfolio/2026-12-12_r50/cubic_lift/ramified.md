# 把长行分到模 9 的九个主类

本节和[下一节](levels.md)的 $X$ 表示长行的范数尺度，$Y$ 表示平方自由短列的尺度。这里先固定 $0<\delta<1/2$，要求
$$
                Y^{1+\delta}\le X\le Y^{2-\delta}.
$$
两边都是主生成元。写
$$
  T y(n)=\sum_{Y\le Nb\le2Y}\mu^2(b)y_bG(b)\overline{\chi_b(n)},\qquad
  \|T_c y\|^2=\sum_{n\equiv c\bmod9}\mu^2(n)W(n/\sqrt X)|T y(n)|^2 ,
$$
列本来就只取平方自由元，$c\equiv1\bmod3$，$W$ 取[正文](README.md)的光滑径向环带权。$T$ 不带下标时在行范数中加总这九类。记
$$
    R_{XY}=(XY)^{2/3},\qquad
    \mathcal E=\{1,\eta_0,\eta_1,\eta_2\},\qquad \eta_k=-3\omega^k .
$$

## 1. 公式

完全沿用[合成列的有符号核](https://github.com/awdawmip/enterprise-math/blob/c7f2f43f4d12b92d6c48f944d7a22ca348bb6eb2/research_notes/portfolio/2026-12-12_r50/cubic_dense/kernel.md)的记号。$f,m,l,d$ 均平方自由，$m\mid f,\ (l,f)=1$，$t$ 为无立方因子的主生成元，$F=Nf,M=Nm,V=Nl$。写
$$
\begin{aligned}
 w(b)&=(Nb/Y)^{-1/6},\qquad \Phi(b)=\prod_{\rho\mid b}(1-1/N\rho),\\
 L_{fmltd}(y)&=\sum_{\substack{b=fp\\l\mid p}}
       y_b w(b)\Phi(p)\chi_p(t)\overline{\chi_p(fm)}\chi_b(d),\\
 c_{fmltd}&=\mu(m)\mu(l)\mu(d) F^{1/3}M^{-2/3}(Nt)^{-1/3}(Nd)^{-4/3},\\
 e_9(j)&=\exp(2\pi i j/9),\qquad b_2(r+s\omega)=s .
\end{aligned}
$$
只对平方自由列求和，空项及与特征模不互素的项为零。令 $z$ 为 $dt/(fm)$ 在 3 以外把素指数取模 3 后的无立方因子主代表。$D_\eta y$ 表示乘上 $\chi_b(\eta)$。对任意主生成元 $h$ 置
$$
 A_1(h)=1,\qquad
 A_{\eta_k}(h)=3^{-1/3} e_9\big(b_2(\omega^{-k})\big)\chi_h(\eta_k).
$$
存在 $\theta,\kappa>0$，对 $1\le Z\le Y^\theta$ 有
$$
\boxed{
 \frac{\|T_c y\|^2}{C_W R_{XY}}
  =\frac1{9Y}\sum_{F,V,Nt,Nd\le Z} c_{fmltd}
      \left|\sum_{\eta\in\mathcal E} A_\eta(cz)L_{fmltd}(D_\eta y)\right|^2
       +O\big((Y^{-\kappa}+Z^{-1/3})\|y\|^2\big).
}                                                                         \tag{4}
$$
此式对任意输入一致。分歧处每个剩余类只出现一个线性组合。重新合并九类时由正交性恢复原核的四个正项。

## 2. 两个补充特征

若 $h=1+3(a+b\omega)$，则
$$
                  \chi_h(\omega)=\omega^{2a-b},
          \qquad \chi_h(\lambda)=\omega^{-b}.                            \tag{5}
$$
第一式按素元用 $Nh\bmod9$，再利用乘法。为核实第二式的符号，只用[外稿的补充律](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L24-L40)中导子支撑在 3 上这一事实。任意 $1\bmod9$ 的元在每个固定的 $\lambda^M$ 模下都是主元的立方。当 $k\ge2$ 时
$$
       (1+\lambda^k s)^3\equiv 1-\lambda^{k+2}s\bmod\lambda^{k+3}
$$
可逐位提升。故该三次特征只依赖模 9 的主类。此群按 $(a,b)\bmod3$ 加法，两个基元 $-2,1+3\omega$ 的 $\chi_h(\lambda)$ 由有限域定义分别为 $1,\omega^2$，即得 (5)。尤其九个 $\chi_h(\omega^k\lambda^j)$，$j,k\bmod3$，互异。

## 3. 加性相位与立方平均

先在行平方因子反演的 $d$ 项取 $n=d^2 n'$，$n'\equiv cd\bmod9$。因 $d^3\equiv1\bmod9$，没有商的歧义。对列对 $b_i=fp_i,\ (p_1,p_2)=1$，先对 $(f,n')=1$ 反演，到 $n'=m x$。记 $X'=X/(Nd)^2$，列中已有 $\chi_{b_i}(d)$ 的扭转，以下暂时略去。在[原非对角 Poisson 公式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L167-L213)中把同余模 3 换成模 9，固定 $m$ 后的非零频项为
$$
 \frac{\mu(m)X'}{81M\sqrt{Np_1Np_2}}
 \sum_{0\ne y'\in\mathcal O}
 e\!\left(\operatorname{Tr}\frac{y' C}{9\lambda}\right)
 \widehat W\left(\frac{y'\sqrt{X'}}{9\lambda\sqrt M\,p_1p_2}\right)
 \chi_{p_1}\left(\frac{y'}{9\lambda fm}\right)
 \overline{\chi_{p_2}\left(\frac{y'}{9\lambda fm}\right)},
 \qquad
 C\equiv cd\,(mp_1p_2)^{-1}\pmod9 .                                      \tag{6}
$$
这里 $e(x)=\exp(2\pi i x)$，$\widehat W$ 与原公式同为迹配对变换。具体地，对 $x$ 按 $9p_1p_2$ 分类。其模 9 部分的 CRT 项在除以 $9\lambda p_1p_2$ 后恰为 $C/(9\lambda)$。其余两部分分别在 $p_i$ 上以 $y'/(9\lambda p_{3-i})$ 为加性频率。完整 Gauss 求和及互反消去交叉因子，得到 (6)。$p_i=1$ 时相应特征取恒 1。两者不会同时为 1。与原式相比要保留 $9\lambda=\lambda^5$，它在特征的分母上等价于在分子乘 $\lambda$。

写 $y'=\zeta\lambda^{i+3r}t j^3$，$i=0,1,2$，$r\ge0$，$j$ 为主生成元。$j^3\equiv1\bmod9$。固定 $i,r,\zeta,t$，记
$$
      K=\left(\frac{Np_1Np_2 M}{X'\cdot 3^i Nt}\right)^{1/3}.
$$
立方格点计数和[有符号核第 2 节](../cubic_dense/kernel.md)相同，仍有 $(j,p_1p_2)=1$ 的密度 $\Phi(p_1)\Phi(p_2)$。现在尺度平方为 $3^{5/3}K3^{-r}$，主元密度 $1/9$，立方积分 $9C_W$。所以在 (6) 乘回前因子、提出 (4) 的 $1/9$ 和原核标量后，余下的数值权恰为
$$
                  3^{-(1+i)/3}3^{-r}.
$$
令 $H\equiv cdt/(mp_1p_2)\bmod9$ 为主类，写 $g=\omega^k\lambda^{i+1}$，其中 $\zeta=s\omega^k,\ s=\pm1$。待合并的部分是
$$
   3^{-(1+i)/3}3^{-r}
   e_9\big(b_2(s\omega^k\lambda^{i+3r}H)\big)
                    \chi_{p_1}(g)\overline{\chi_{p_2}(g)} .               \tag{7}
$$
此处用了 $\operatorname{Tr}(z/\lambda)=b_2(z)$ 和 $-1$ 为立方。

## 4. 合并九类

令 $h=cdt/m$，遇到 3 上的特征时把分母按模 9 逆元理解。把 (7) 的加性相位写成常数乘 $\chi_H(\tau)$。那么左右列的特征参数由 $(g,g)$ 换成 $(g/\tau,g\tau)$，另有共同因子 $\chi_h(\tau)$。

- $i=r=0$ 时，(5) 给 $\tau=(\omega^{-k}\lambda^{-1})^s$，常数为 $e_9(s b_2(\omega^k))$。$s=1$ 时左右为 $(\eta_{-k},1)$，系数为 $A_{\eta_{-k}}(h)$。$s=-1$ 取反向共轭项。
- $i=1,r=0$ 时，$\tau=\omega^s$，常数为 $e_9(s\operatorname{Tr}(\omega^k))$，左右为 $(\eta_{k-s},\eta_{k+s})$。这恰给 $A_{\eta_{k-s}}(h)\overline{A_{\eta_{k+s}}(h)}$，因为 $b_2(\omega^{-k+s})-b_2(\omega^{-k-s})=s\operatorname{Tr}(\omega^k)$。六对异指标各一次。
- 其余项 $\tau=1$。在 $i=0,r\ge1$ 时，按两个符号合计，$r=1$ 的相位和为 $-1$，以后均为 2。乘 $3^{-r}$ 后合计为零。在 $i=1,r\ge1$ 时相位均为一，得到三项对角权 $3^{-2/3}$。在 $i=2$ 时，$r=0$ 的符号和是 $2\cos(2\pi b_2(\omega^k)/3)$，$r\ge1$ 的带权和再加一。乘 $3^{-1}$ 后恰只留 $k=0$ 的对角权 1。

所以所得四阶矩阵正好是 $A(h)A(h)^*$。因 $p_i=b_i/f$，在第 $i$ 列将 $\chi_{p_i}(\eta)$ 换成 $\chi_{b_i}(\eta)$ 时要乘 $\overline{\chi_f(\eta)}$，故 $A_\eta(h)$ 换成 $A_\eta(cz)$。这一步用 $z\equiv dt/(fm)$ 模立方，而非只取 $t$。两个原列的互素条件反演为 $l$，即得 (4)。

## 5. 误差的一致性

为明确 (4) 的适用范围，逐项对照[原核上界证明](../cubic_dense/upper.md)与[原核截断证明](../cubic_dense/kernel.md)。

1. 大行平方因子的原变量尾是非负加权平方和的上界，可丢去行同余限制。小 $d$ 只将 $X$ 换为 $X'$，取 $\theta$ 充分小仍保留 $\delta/2$ 的间隔。对角与大公因子处，反演后同样只需行子集上的平方和或其对角，扩大到所有行有效。
2. 小公因子处，先按 $p_1,p_2$ 的模 9 主类分别分列，至多 81 种。这样 (6) 中额外的相位是行标量，$9\lambda$ 的特征是模一列标量。所有包含 Mellin 分离、两绝对值平方取平均、混合导子或加权 Bessel 的上界可原样使用，长度只变固定比例。该分列仅用于界误差。求主项时保留全部相位。
3. 立方格点误差仍为 $O((K3^{-r})^{1/2}\tau(p_1p_2))$，故原证明中的固定幂节省不变。最后各秩一项的截断用[原核式 (11)](../cubic_dense/kernel.md)分别作用于四个 $D_\eta y$，取四项平方和的四倍即可。$A_\eta$ 有界。取 $\theta$ 及误差幂为各处允许值的充分小公共值，得到 (4)。

