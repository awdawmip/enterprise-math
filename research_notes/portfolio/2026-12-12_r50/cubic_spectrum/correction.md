# 任意输入的校正和成批投影

沿用[正文](README.md)。本节先处理区间 (I) 的任意复输入，再保留角度权版本。设 $u$ 为平方自由主生成元，$U=Nu\le B^r$，$r$ 将取得足够小。记
$$
 g_u(a)=c_*\overline{G(au)}(N(au))^{-1/6},\quad
 S_u(b)=B^{-1/6}\langle b,b_u\rangle,\qquad M_u(b)=g_u S_u(b).
$$
因为 $g_u$ 只支撑在平方自由行上，含它的内积在两种行集完全相同。总有 $|S_u(b)|\ll B^{1/3}\sqrt{D(b)}$。

## 1. 输出向量

[冻结稿的平方自由计数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L549-L566)和分部求和给出
$$
 \|g_u\|^2=C_W A^{2/3}d_*(u)+O_\epsilon(A^{1/6}B^\epsilon).
$$
确实局部限制为 $\mu^2(a)=1,(a,u)=1$，在平方自由密度上每个 $\rho\mid u$ 再乘 $(1+1/N\rho)^{-1}$。

若 $u\ne v$，则 $g_u(a)\overline{g_v(a)}$ 的非径向部分除固定相位外是 $\mu^2(a)\chi_u(a)\overline{\chi_v(a)}$。同[前稿小导子向量](../cubic_prime/obstruction.md)式 (5)，反演平方因子 $d^2$ 后，按模 $3uv$ 的剩余类计数，面积主项因非主特征消失。若 $d$ 击中模因子，整个内和为零。否则每个 $d$ 在尺度 $A/(Nd)^2$ 的格点误差和为 $O(B^{2r}+B^r\sqrt A/Nd)$。故
$$
    |\langle g_u,g_v\rangle|\ll A^{1/6} B^{2r}\log B.
$$
乘两个 $S$ 并对 $O(B^{2r})$ 对求和，非对角总代价至多 $O(RA^{-1/2}B^{4r}(\log B)D(b))$。

## 2. 从有界坐标到单位球

需要对部分和一致证明存在 $\gamma>0$ 使
$$
 \langle F(b),g_u\rangle
    =\|g_u\|^2 S_u(b)+O\big(A^{2/3}B^{1/3-\gamma}\sqrt{D(b)}\big).          \tag{10}
$$

先限于 $\|b\|_\infty\le B^{-1/2+\xi}$，$\xi=1/200$，$D(b)\le1$。由扭曲乘法
$$
 G(\pi)\overline{\chi_\pi(a)}G(au)
                  =\chi_\pi(u)G(a\pi u).
$$
非互素时两边同为零，$\pi\nmid u$ 由长度给出。故可在[冻结稿 Type I 比较](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L498-L512)取层变量 $\pi u$，长度 $BU$，光滑变量 $a$，权 $W_A(a)(Na/A)^{-1/6}$。先把外系数 $b_\pi\chi_\pi(u)$ 除以 $B^{-1/2+\xi}$ 再补回。只要 $r\le1/100$ 就有 $BU\le(ABU)^{0.51}$。Type I 给出的误差为
$$
 \ll B^{-1/2+\xi}(AU)^{-1/6}(ABU)^{5/6-1/100}.
$$
相对 $A^{2/3}B^{1/3}$ 至多 $O(B^{\xi+2r/3-1/50})$。主项中以 $\mu^2(au)$ 替代 $\mu^2(a\pi u)$ 只多出 $\pi\mid a$ 的项，每列至多 $O(A/B)$ 个。由 Cauchy，总代价 $\ll A^{2/3}B^{-2/3}$。于是得 (10) 的单位球绝对误差。

对一般单位向量，在同一阈值截出大坐标部分 $b'$，其支撑至多 $B^{1-2\xi}$。此时用[已证平方自由式 (1)](squarefree.md)，将 $h$ 缩至 $h<\xi$。每个投影 $|\langle b',b_v\rangle|\le B^{1/2-\xi}$，共有 $O(B^h)$ 个，故
$$
 \|F(b')\|_*^2\ll R\big(B^{h-2\xi}+B^{-\kappa}\big),\qquad
 |S_u(b')|\le B^{1/3-\xi}.
$$
以 $\|g_u\|\ll A^{1/3}$ 作 Cauchy，(10) 在这一部分也成立。最后按齐次性放回 $\sqrt{D(b)}$。这一截断步骤避免把 Type I 的有界系数误差误作算子误差。

在 $B\le A\le B^{2-\delta}$ 的角度权 $b=\Gamma$ 情形，无需截出大坐标，直接对 $b/\sqrt B$ 用有界坐标论证，$D(b)$ 至多 $B$ 乘对数幂。于是 (10) 的 $\sqrt{D(b)}$ 可换成 $\sqrt B$，略缩 $\gamma$ 吸收对数。

## 3. 减去哪些模式

先定 $h,\kappa,\gamma$，再取 $0<r<\min(1/100,h,\gamma/3)$。展开校正后的平方，对每个 $u$ 的混合项用 (10)，输出向量之间用第 1 节，至多 $O(B^r)$ 个标签。于是对两种行集都有
$$
 \|F_{\mathcal U}(b)\|_s^2=
 \|F(b)\|_s^2-\frac{C_W R}{B}\sum_{u\in\mathcal U}
                 d_*(u)|\langle b,b_u\rangle|^2
            +O(R B^{-\kappa'}D').
$$
$D'$ 在任意输入与角度权情形分别为 $D(b)$ 与 $B$。$\kappa'>0$ 可统一选取。可见在平方自由行上，校正恰好删去相应权。**在全部行上，删去的仍为 $d_*(u)$，原来的 $d_0(u)$ 留下 $d_0(u)-d_*(u)$。** 模型在非平方自由行上恒为零，该差额不能删去。
