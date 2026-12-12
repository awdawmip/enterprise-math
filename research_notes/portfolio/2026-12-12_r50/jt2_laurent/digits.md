# 二位精度和第四次项的抵消

符号沿用[主文](README.md)及[圆环恒等式](annulus.md)。本节在 $\mathbf Z_p$ 中处理系数同余。关于 $\phi,\ell$ 的式子按变量 $y$ 读，关于内层 Laurent 展开的式子按 $Y$ 读。比较同余时始终先写出各自可用的模数，再在两边采用 $Y=py$ 的系数关系。

## 1. 整块单位比的一次额外修正

定义有理函数 $V_0(Y)=v(Y/p)$。它在原点为整系数幂级数，
$$
 V_0(Y)=2^{1-p}
 \frac{\prod_{c=1/2,1/3,2/3}\prod'_{i=0}^{p-1}(c+i+Y)}
 {\prod'_{i=0}^{p-1}(1+i+Y)^3}.
$$
撇号跳过常数为 $p$ 倍数的项。各组剩余常数遍历所有非零剩余类，故 $V_0\equiv1\bmod p$。三条分子组合作 $u\leftrightarrow p-u$ 后不变，分母亦然，所以 $V_0(-Y-p)=V_0(Y)$。由 $V_0=1+pJ(Y)$，它在模 $p^2$ 下为偶函数。记
$$
 K=V_0(0),\qquad V_0(Y)\equiv K+p\gamma Y^2+O(Y^4)\pmod{p^2}.
$$
这里 $\gamma$ 仅在本篇表示二次修正。由[完整单位积](../jt2/fourth.md)第 1 节，
$K^{-1}\equiv216^{p-1}=1+p q\bmod p^3$。下面算出
$$
 p\gamma\equiv-15 S_{p-1}\pmod{p^2}.
\tag{9}
$$
写 $s_c=\sum_{i=0}^{p-1}{}'(c+i)^{-2}$。一阶对数导数在原点被 $p$ 整除，故
$p\gamma\equiv-(s_{1/2}+s_{1/3}+s_{2/3}-3s_1)/2$。对 $d=2,3$，按模 $d$ 分组有
$$
 \sum_{j=1}^d s_{j/d}
 =d^2\sum_{1\le i<dp,\ p\nmid i}i^{-2}
 \equiv d^3 S_{p-1}\pmod{p^2},
$$
因为每块的一次修正含 $\sum_{i=1}^{p-1}i^{-3}\equiv0\bmod p$。代回即得 (9)。

$V_0(-Y-p)=V_0(Y)$ 使 $v(y)=V_0(py)$ 中一次与二次项系数模 $p^4$ 相同，故
$$
 v(y)\equiv K\big(1+p^3\gamma(y^2+y)\big)\pmod{p^4}.
$$
作对数的离散原函数时，必须核算高次项的分母。因 $V_0/K\in1+pY\mathbf Z_p[[Y]]$，$\log(v/K)$ 的 $j$ 次项至少有 $j+1$ 个 $p$。$j\ge3$ 时再减 $\lfloor\log_p(j+1)\rfloor$ 仍至少 4。$j=1,2$ 的离散原函数没有分母损失。由 $\sum_{i<y}(i^2+i)=(y^3-y)/3$ 得整系数同余
$$
 \phi(y)^{-1}\equiv K^{-y}\left(1-p^3\gamma(y^3-y)/3\right)\pmod{p^4}.
\tag{10}
$$

## 2. 先合并三次和四次系数

写 $F(Y)=\sum C_iY^i$，其中 $F$ 见[式 (6)](annulus.md)。把[式 (8)](annulus.md)先除以 $\phi(y)$，
$$
 F(py)=\frac{\varepsilon p(1+6y)}{\phi(y)}
 +9p^3\Big[(y+1/2)(y+1/3)(y+2/3)v(y)\ell(y+1)-2y^3\ell(y)\Big].
\tag{11}
$$
因为 $p>3$，在模 $p^4$ 下 $K^{-y}$ 可用总次数三表示，次数 $j\ge4$ 的指数项满足 $j-\nu(j!)\ge4$。故 (11) 左边和右边第一项模 $p^5$ 均至多四次。$v\equiv K\bmod p^2$，而括号作为关于 $\ell$ 的算子，模 $p^2$ 的最高次系数乘数 $K-2$ 为单位，次数升三。于是 $\ell(y)\bmod p^2$ 至多一次。已知其模 $p$ 为常数，写成
$$
 \ell(y)\equiv c_\infty+p b y\pmod{p^2}.
$$
令 $t=\log(K^{-1})=p q-p^2q^2/2+O(p^3)$。由 (10)，$(1+6y)/\phi(y)$ 的三次和四次系数模 $p^4$ 分别为
$$
 3t^2+t^3/6-p^3\gamma/3,\qquad t^3-2p^3\gamma .
$$
并且 $(y+1/2)(y+1/3)(y+2/3)$ 的二次系数为 $3/2$。在 (11) 比较系数，分别除以 $p^3,p^4$，得
$$
\begin{aligned}
 C_3 &\equiv\varepsilon\big[3q^2+p(-17q^3/6-\gamma/3)\big]
 +9\left[-(1+pq)c_\infty+\tfrac52p b\right]\pmod{p^2},\\
 C_4 &\equiv\varepsilon(q^3-2\gamma)-9b\pmod p.
\end{aligned}
\tag{12}
$$
故 $C_3+(5p/2)C_4$ 已消去未知斜率。

## 3. 跨过 $Y+p$ 时保留极点

下面在 $\varprojlim_d (\mathbf Z/p^d\mathbf Z)((Y))$ 中计算。分母常数为单位的因子按普通幂级数展开，含 $Y+u,\ p\mid u$ 的倒数按 $Y^{-1}\sum_{j\ge0}(-u/Y)^j$ 展开，与内层圆环一致。每个固定精度只有有限个负次项。主文 (1) 每个 $j$ 的两个常数上升阶乘之积含至少 $2\lfloor j/p\rfloor$ 个 $p$。故系数同余下求和仍收敛。特别 $j>R$ 时两个常数上升阶乘都已有 $p$ 因子，模 $p^2$ 可将全部这类有理函数略去。模 $p$ 则只需 $j\le r$，均无负次且都带因子 $Y$。

从整块中抽走三个 $p$ 倍数，有
$$
 2b_p(0,Y)=V_0(Y)\frac{(Y+p/2)(Y+p/3)(Y+2p/3)}{(Y+p)^3}
 \equiv V_0(Y)\big(1-3p/(2Y)\big)\pmod{p^2}.
$$
记 $T=T_{\rm in}$，$T_j=[Y^j]T$。由[内层等式 (6)](annulus.md)，$T(Y+p)\equiv T(Y)+p T'(Y)\bmod p^2$，整数幂为负也适用。因此
$$
 F(Y)\equiv T(Y)-pT'(Y)+p\left(q+\frac3{2Y}-\gamma Y^2+O(Y^4)\right)T(Y)
 \pmod{p^2}.
$$
括号中 $O(Y^4)$ 是整系数高次幂级数，乘 $pT$ 后不影响三次项。$T_1\equiv C_1\equiv6\varepsilon\bmod p$ 由 (11) 得到，且 $T_4\equiv C_4\bmod p$。所以
$$
 C_3+\tfrac52p C_4\equiv(1+pq)T_3-6\varepsilon p\gamma\bmod p^2.
$$
系数 $5/2$ 由移位导数的 4 和极点比的 $-3/2$ 相加得到。在 (12) 用同一组合消去 $b$ 后，
$$
 (1+pq)(T_3+9c_\infty)
 \equiv\varepsilon\big(3q^2-pq^3/3+2p\gamma/3\big)\pmod{p^2}.
$$
除以单位 $1+pq$ 再用 (9) 即为主文 (3)。全过程没有使用 $\delta$ 或 $c_\infty$ 的已知首位值。

## 4. 候选值的二位化简

记 $J_r=\sum_{i=1}^r i^{-3}$。乘三置换模 $p$ 的非零代表，按最小正剩余类展开一次，
$$
 S_{p-1}=\sum_{i=1}^{p-1}(3i-p\lfloor 3i/p\rfloor)^{-2}
 \equiv S_{p-1}/9-4pJ_r/27\pmod{p^2}.
$$
中段的立方倒数和经反射为零，末段为 $-J_r$ 模 $p$。因此 $pJ_r\equiv-6S_{p-1}\bmod p^2$。

将 $H_2$ 按 $r$ 个完整单位块和末块分开，完整块每块贡献 $S_{p-1}$。若 $\varepsilon=1$，末块有 $r$ 个单位，贡献 $S_r-2rp J_r$。若 $\varepsilon=-1$，末块有 $R$ 个单位。由反射，
$S_R\equiv S_{p-1}-S_r-2pJ_r\bmod p^2$，$J_R\equiv J_r\bmod p$，故贡献 $S_{p-1}-S_r-2(r+1)pJ_r$。合并两类得
$$
 H_2\equiv\varepsilon(S_r-S_{p-1}/3+2pJ_r/3)
 \equiv\varepsilon(S_r-13 S_{p-1}/3)\pmod{p^2}.
$$
此处 $S_{p-1}\equiv0\bmod p$，因此其乘数只需模 $p$。代入 (3) 即得主文 (4) 的等价性。
