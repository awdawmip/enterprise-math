# 任意互补参数与任意整倍截断

设素数 $p\ge5$，$a\in\mathbf Z_p,\ b=1-a$。令 $0\le i_\alpha<p$ 为 $-\alpha$ 的最小非负剩余，定义 $\alpha'=(\alpha+i_\alpha)/p$。于是 $a'+b'=1$，$i_b=p-1-i_a$。设 $N>0,\ d=v_p(N)\ge1,\ M=N/p$。记
$$
 \begin{aligned}
 C_n(a)&=\frac{(a)_n(b)_n}{(n!)^2},\\
 S_N^+(a)&=\sum_{0\le n<N} C_n(a),\\
 S_N^-(a)&=(1-2a)\sum_{0\le n<N}\frac{C_n(a)}{2n+1}.
 \end{aligned}
$$
$S_N^-$ 中保留 $1-2a$。设 $H,J,h,l$ 为 [单位倒数和单位对数的离散原函数及其差分](../jt2_gamma/limit.md) 式 (12)，令
$$
 \begin{aligned}
 \chi_+&=(-1)^{i_a},\quad \chi_-=1,\\
 L_+(a)&=-\tfrac12[H'(a/2-1)+H'(b/2-1)],\\
 L_-(a)&=2H'(-a).
 \end{aligned}
$$
由于 $H'$ 保持同余，要取 $H'(z)$ 模 $p^d$，可至 $z$ 的模 $p^d$ 最小非负剩余为止，求所有单位的逆平方和并取负。

**定理。** 两种和对每个正整数截断均属于 $\mathbf Z_p$。对上面的 $N$ 有
$$
 \boxed{\displaystyle
 S_N^\sigma(a)-\chi_\sigma S_M^\sigma(a')
       \equiv N^2 C_N(a)L_\sigma(a)\pmod{p^{3d}},
       \qquad \sigma\in\{+,-\}.}
 \tag{10}
$$
允许 $a$ 为使级数提前终止的整数，允许两个极点在同一剩余支上，且 $N/p^d$ 没有上界。$a=1/3$ 且 $N=p^d$ 时恢复 [两种对偶权](../jt2_gamma/finite.md) 的结果。$a=1/2$ 时第二式两边为零，约掉参数因子的加强另见 [二重极点](central.md)。

## 1　整权及加权消失引理

沿用 [插值公式](../jt2_gamma/interpolation.md) 中的
$$
 R_{N,j}=\frac{(N-1)!\,N!}{(N-1-j)!(N+j)!},\qquad
 \mathcal B_{N,\sigma}(F)=\sum_{0\le j<N}\sigma^j R_{N,j}F(j).
$$
单独的 $R_{N,j}$ 在一般截断下可能有分母。为对全部截断统一处理，始终将其与 $C_N(a)$ 组合使用。

对任意正整数 $N$，任取 $0\le j<N$，有
$$
 C_N(a)R_{N,j}
   =\frac{(a)_N(b)_N}{N(N-1-j)!(N+j)!}\in\mathbf Z_p.
 \tag{11}
$$
以 $q=p^\ell,\ \ell\ge1$ 逐层计数。取 $n,t,r$ 分别为 $N,j,-a$ 的模 $q$ 最小非负剩余。$n=0$ 时该层分子分母次数相等。$n>0$ 时分子减分母的次数为
$$
 [r<n]+[q-1-r<n]+[t\ge n]-[t\ge q-n].
$$
若 $n\le q/2$，末两项之和非负。若 $n>q/2$，首两项之和至少为一。故 (11) 成立。更且 $n>0$ 时若 $t=r$ 或 $t=q-1-r$，该层恰贡献一。于是对 $\alpha=a,b$ 均有
$$
 v_p(C_N(a)R_{N,j})\ge
        \max\{0,v_p(j+\alpha)-v_p(N)\}.
 \tag{12}
$$
有零因子时按赋值为正无穷处理。这一计数避免了对 $j+\alpha$ 本身的赋值上界假设。

取 $\lambda_{+,a}=\lambda_{+,b}=1,\ \lambda_{-,a}=1,\ \lambda_{-,b}=-1$，两参数按标签区分。由 [式 (6) 的部分分式分解前一步](../jt2_gamma/interpolation.md)，
$$
 S_N^\sigma(a)=N C_N(a)\mathcal B_{N,\sigma}
       \left(\sum_{\alpha=a,b}\frac{\lambda_{\sigma,\alpha}}{x+\alpha}\right).
 \tag{13}
$$
先取 $a\in\mathbf Z_p\setminus\mathbf Z$，由 (12) 即见每项整。对任一固定 $N$，原来的两个和都是关于 $a$ 的多项式，故由连续性对所有 $a$ 都整。

为陈述加权消失引理，假设 $F(i+py)$ 在每条剩余支上是整系数限制幂级数，模 $p$ 为常数，模 $p^2$ 次数至多二。再按符号要求
$$
 \begin{cases}
 F(-1-x)=-F(x), &\sigma=+,\\
 \sum_{i=0}^{p-1}F(i)\equiv0\bmod p, &\sigma=- .
 \end{cases}
$$
则对任意 $N>0$，
$$
 \boxed{C_N(a)\mathcal B_{N,\sigma}(F)\in p^{v_p(N)}\mathbf Z_p.}
 \tag{14}
$$
当 $d=0$，即为 (11)。当 $d\ge1$，提取全部 $p$ 倍数后
$$
 C_N(a)=V_N C_M(a'),\quad
 R_{N,pk+i}=(-1)^{pk+i-k}R_{M,k} U_N(pk+i),
$$
其中 $V_N$ 为去掉 $p$ 倍数后的剩余单位积比，$V_N\equiv1\bmod p$，且
$$
 U_N(j)=\prod_{\substack{1\le u\le j\\p\nmid u}}\frac{1-N/u}{1+N/u}
                    \equiv1\bmod p^d .
$$
故由 (11)，
$$
 C_N(a)\mathcal B_{N,\sigma}(F)
 \equiv p V_N C_M(a')\mathcal B_{M,\sigma}(F_1)\bmod p^d,\qquad
 F_1(y)=\frac1p\sum_{i=0}^{p-1}(-\sigma)^iF(i+py).
$$
在正号时，常数和模 $p$ 消失由 $i\mapsto p-1-i$ 及反射可见，且 $F_1$ 保持反射。负号时直接用假设。于是 $F_1$ 为整系数限制幂级数，模 $p$ 次数至多二。故它在每条新支上仍满足上述系数条件。负号时又因 $2<p-1$，$F_1$ 在全部剩余类的和为零模 $p$。这就完成归纳。

## 2　精确消去一重极点

继续先取 $a\notin\mathbf Z$。两种符号都满足 $(-\sigma)^{i_\alpha}=\chi_\sigma$。当 $p\mid j+\alpha$ 时 $j=pk+i_\alpha$，故 $j+\alpha=p(k+\alpha')$。由 (13) 逐项配对，
$$
 \begin{aligned}
 \frac{S_N^\sigma(a)-\chi_\sigma S_M^\sigma(a')}{N^2}
 &=\frac{C_N(a)}N
    \mathcal B_{N,\sigma}\left(\sum_\alpha\lambda_{\sigma,\alpha}h(x+\alpha)\right)\\
 &\quad+C_N(a)\sum_\alpha \lambda_{\sigma,\alpha}
     \sum_{\substack{0\le j<N\\ p\mid j+\alpha}}
        \sigma^jR_{N,j}\frac{1-(V_NU_N(j))^{-1}}{N(j+\alpha)} .
 \end{aligned}
 \tag{15}
$$
写 $\Delta_N J(x)=J(x+N)-J(x-N)$。由 $J(-1-x)=-J(x)$ 及 $J(-N)=-J(N)$，
$$
 \begin{aligned}
 \log_p V_N
  &=\sum_{\alpha=a,b}(J(N+\alpha-1)-J(\alpha-1))-2J(N)
    =\Delta_N J(-a)-2J(N),\\
 \log_p U_N(j)&=-\Delta_N J(j)+2J(N).
 \end{aligned}
$$
$\Delta_N J(-a)=\Delta_N J(-b)$，所以两条极点支都可用同一公式。定义
$$
 K_\alpha(x)=\begin{cases}
   (H(x)-H(-\alpha))/(x+\alpha)&p\mid x+\alpha,\\
   0 & p\nmid x+\alpha ,
 \end{cases}
 \qquad K_\alpha(-\alpha)=H'(-\alpha).
$$
在 $x=-\alpha+py$ 一支上，
$$
 \frac{\Delta_N J(x)-\Delta_N J(-\alpha)}{2N(x+\alpha)}
                  \equiv K_\alpha(x)\pmod{p^d}.
 \tag{16}
$$
确实，展开 $J(-\alpha+py)=\sum u_k y^k$。在 $y\mapsto y\pm N/p$ 之差中取 $(N/p)$ 一次项，减常数并除以 $2N(x+\alpha)$，即为 $K_\alpha$。其余项为
$$
 p^{-2}u_k\binom{k}{r}(N/p)^{r-1} y^{k-r-1},
 \qquad r\ge3\text{ 为奇数},\quad k\ge r+1 .
$$
由 [原函数的系数界](../jt2_gamma/finite.md) 第 2 节，$v_p(u_k)\ge3$，故每项赋值至少 $1+2(d-1)\ge d$。这样 (16) 在限制幂级数环内成立。

指数展开及 (11) 可将 (15) 第二行直接换成
$$
 -2 C_N(a)\mathcal B_{N,\sigma}
     \left(\sum_\alpha\lambda_{\sigma,\alpha} K_\alpha(x)\right)
     \pmod{p^d}.
$$
这里整除 $x+\alpha$ 发生在求值之前。因此即使 $j+\alpha$ 有任意深的 $p$ 因子，误差仍可逐项使用。

## 3　单位支与剩余类和

由 [两种单位原函数](../jt2_gamma/limit.md) 第 3 节，取
$$
 \begin{aligned}
 V_-(x)&=-H(x+a-1)+H(x+b-1),\\
 V_+(x)&=G(x+a)+G(x+b),\\
 G(t)&=H(t-1)-H(t/2-1)+c_0/2 .
 \end{aligned}
$$
常数 $c_0$ 由 $H(t/2-1)+H((t+1)/2-1)=2H(t-1)+c_0$ 确定。两种 $V_\sigma$ 都是奇函数，且
$$
 V_\sigma(x)+\sigma V_\sigma(x+1)
      =\sum_\alpha\lambda_{\sigma,\alpha}h(x+\alpha),\qquad
 V_\sigma'(0)=L_\sigma(a).
$$
正号的奇性只用 $a+b=1$，因为 $-V_+(-x)$ 满足同一个和分方程，两解之差周期为二且反周期为一，故在 $\mathbf Z_p$ 上恒为零。

令 $U(x)=V_\sigma(x)/x,\ U(0)=V_\sigma'(0)$。由 [求和分部式 (9)](../jt2_gamma/interpolation.md)，(15) 模 $p^d$ 同余于
$$
 C_N(a)\{ L_\sigma(a)-\mathcal B_{N,\sigma}(F)\},\qquad
 F(x)=U(x)-\sigma U(x+1)+2\sum_\alpha\lambda_{\sigma,\alpha}K_\alpha(x).
$$
各支均满足 (14) 的系数条件，因 $H(z+py)$ 的 $y^k$ 系数赋值至少 $\min(k,3)$，除去支内零点只损失一阶和一位。正号情形 $U$ 偶且 $K_a(-1-x)=-K_b(x)$，故 $F$ 反射变号。

负号情形直接用 [有限域一阶和](../jt2_gamma/finite.md) 第 3 节对任意剩余 $s$ 成立的
$$
 D_s=\sum_{0\le j<p,\ j\ne s}\frac{H(j)}{j-s}\equiv-2H'(s)\bmod p.
$$
展开 $U(i)=-\sum_{j<i}(h(j+a)-h(j+b))/i$，其中 $1\le i<p$，交换求和得
$$
 \sum_i U(i)\equiv2H'(-a)+D_{i_a}-D_{i_b}=-2H'(-a)\pmod p .
$$
同时 $\sum_i (K_a(i)-K_b(i))\equiv2H'(-a)$，故 $\sum_i F(i)\equiv0$。这里也允许 $i_a=i_b$。应用 (14) 得 (10)。最后由连续性覆盖 $a\in\mathbf Z$，因为参数在每个剩余支上的 $i_a$ 不变，且 $a'$ 连续。
