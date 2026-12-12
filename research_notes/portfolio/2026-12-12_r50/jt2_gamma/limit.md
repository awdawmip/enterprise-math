# 去掉含 $p$ 的分母并计算两个极限

采用 [有理插值](interpolation.md) 的 $a,b,C_N,v_\sigma,\lambda_{\sigma,\alpha},\mathcal B_{N,\sigma}$。在本篇令 $N=p^d,\ M=N/p,\ d\to\infty$，$p>3$ 固定。定义
$$
 H_d=\sum_{\substack{1\le j\le\lfloor p^d/3\rfloor\\ p\nmid j}}j^{-2},
 \qquad \varepsilon=(\tfrac p3).
$$
要证明
$$
 \boxed{
 \lim_{d\to\infty}
 \frac{S_N(v_\sigma)-\varepsilon S_M(v_\sigma)}{N^2 C_N}
   =\begin{cases}
     -3H_* & \sigma=1,\\
     -6H_* & \sigma=-1,
    \end{cases}
 \quad H_*=\lim_{d\to\infty}\varepsilon^d H_d .}
 \tag{11}
$$
全篇极限和误差都在 $\mathbf Q_p$ 中。估计 $O(N^k)$ 指赋值至少为 $kd-O_p(1)$。出现在求和内时，隐常数对各项一致。

## 1　两个离散原函数

对 $x\in\mathbf Z_p$，置
$$
 h(x)=\begin{cases}1/x & p\nmid x,\\0&p\mid x,\end{cases}
 \qquad
 l(x)=\begin{cases}
 \log_p(x^{p-1})/(p-1)&p\nmid x,\\
 0&p\mid x .
 \end{cases}
$$
右边只用 $1+p\mathbf Z_p$ 上的幂级数对数。对单位，$l$ 将乘法变成加法，且 $l'=h$。取局部解析的函数 $H,J$，由
$$
 H(0)=J(0)=0,\qquad
 H(x)-H(x-1)=h(x),\qquad J(x)-J(x-1)=l(x)
 \tag{12}
$$
确定。它们在正整数处就是从一开始的单位倒数和与单位对数和。

存在性可直接验证。对 $0\le c<p$，在 $x=py+c$ 处，给 $h$ 或 $l$ 记号 $u$。原函数应为
$$
 \sum_{i=1}^{p-1}\sum_{0\le j<y} u(i+pj)+
 \sum_{i=1}^c u(i+py)
$$
在非负整数 $y$ 上的插值。$u(i+pj)$ 展开为 $j$ 的幂级数，次数 $r\ge1$ 的系数赋值至少为 $r-v_p(r)$。内和中将 $j^r$ 换成求和多项式 $\sum_{0\le j<y}j^r$ 时至多再损失 $\lfloor\log_p(r+1)\rfloor$ 位，见 [整块转移第 2 节](../pi_power/block.md)。于是各支得到收敛的限制幂级数。由连续性 (12) 成立，且周期一的连续函数只能是常数，故原函数唯一。

对 (12) 求导并用反射，得到
$$
 J'(x)=H(x)+\text{常数},\qquad
 H(-1-x)=H(x),\qquad H'(-1-x)=-H'(x).
 \tag{13}
$$
第二式由 $h$ 为奇函数及 $H(-1)=H(0)$ 得到。在 $x\in p\mathbf Z_p$ 有 $H(x-1)=H(x)$，故 $H'(0)=0$。于是对非负整数 $n$，
$$
 H'(n)=-\sum_{\substack{1\le j\le n\\p\nmid j}} j^{-2}.
$$
当 $x\equiv y\bmod p^d$，有 $H'(x)\equiv H'(y)\bmod p^d$。只需先考虑非负整数。长 $p^d$ 的整段单位逆平方和模 $p^d$ 为零，因为乘二置换全部单位而 $4-1$ 可逆。再用连续性即得一般情形。

$\lfloor p^d/3\rfloor$ 在 $\varepsilon^d=1$ 时同余于 $-a$，在 $\varepsilon^d=-1$ 时同余于 $-b$，模数为 $p^d$。结合 (13)，
$$
 \boxed{H_*=-H'(-a)\equiv\varepsilon^d H_d\bmod p^d .}
 \tag{14}
$$
这一步也给出 (11) 中调和极限的存在性。

## 2　含 $p$ 的极点

先控制
$$
 V_N=C_N/C_M.
$$
对 $\alpha\in\{a,b\}$ 设 $0\le i_\alpha<p$ 是使 $\alpha+i_\alpha\equiv0\bmod p$ 的唯一下标，$\alpha'=(\alpha+i_\alpha)/p$。当 $\varepsilon=1$ 时 $\alpha'=\alpha$，两下标皆偶。当 $\varepsilon=-1$ 时 $a',b'$ 互换，两下标皆奇。将 $(a)_N,(b)_N,N!$ 中的 $p$ 倍数连同单位部分一起抽出，正好得到 $C_M$。故 $V_N$ 是其余单位的积比，每 $p$ 项中的非零剩余类都相同，所以 $V_N\equiv1\bmod p$。由 (12)
$$
 \log_p V_N=
 \sum_{\alpha=a,b}\big[J(N+\alpha-1)-J(\alpha-1)\big]-2J(N).
$$
记 $H_0^*=H(-a)=H(-b)$。根据 (13)，右边的一次项是 $2N H_0^*$，二次项因 $H'(-a)+H'(-b)=0=H'(0)$ 而完全消失。各支在原点附近可作 Taylor 展开，因此
$$
 \log_p V_N=2N H_0^*+O(N^3).
 \tag{15}
$$

对 $j=pk+i$，$0\le j<N,\ 0\le i<p$，由 [插值权积式](interpolation.md) 可写成
$$
 R_{N,j}=(-1)^{j-k}R_{M,k}U_N(j),\qquad
 U_N(j)=\prod_{\substack{1\le l\le j\\p\nmid l}}
              \frac{1-N/l}{1+N/l}.
$$

对数展开给出
$$
 \log_p U_N(j)=-2N H(j)+O(N^3).
 \tag{16}
$$
这是对 $j$ 的一致估计，因为对数中只有奇次幂，次数 $k\ge3$ 的项赋值至少 $kd-v_p(k)\ge3d$，而非阿基米德求和不损失精度。

按 [插值公式 (6)](interpolation.md)，(11) 左边取极限前的量等于
$$
 \frac1N\left[
 \mathcal B_{N,\sigma}\left(\sum_{\alpha=a,b}
         \frac{\lambda_{\sigma,\alpha}}{x+\alpha}\right)
 -\frac{\varepsilon}{pV_N}
  \mathcal B_{M,\sigma}\left(\sum_{\alpha=a,b}
         \frac{\lambda_{\sigma,\alpha}}{x+\alpha}\right)
 \right].
 \tag{17}
$$
先将第一项中 $p\mid j+\alpha$ 的部分与第二项精确配对。此时 $i=i_\alpha,\ j+\alpha=p(k+\alpha')$。两种符号都满足
$$
 (-\sigma)^{i_\alpha}\lambda_{\sigma,\alpha}
       =\varepsilon \lambda_{\sigma,\alpha'}.
$$
所以配对后的贡献是
$$
 \sum_{\alpha=a,b}\lambda_{\sigma,\alpha}
   \sum_{\substack{0\le j<N\\p\mid j+\alpha}}
      \sigma^j R_{N,j}\frac{1-(V_N U_N(j))^{-1}}{N(j+\alpha)} .
 \tag{18}
$$
这是有理数等式中的重排。还不能直接忽略第二项，原因是 $j+\alpha$ 本身最多会带 $d$ 个 $p$ 因子。

令
$$
 K_\alpha(x)=
 \begin{cases}
 (H(x)-H(-\alpha))/(x+\alpha) & p\mid x+\alpha,\\
 0 & p\nmid x+\alpha,
 \end{cases}
$$
在 $x=-\alpha$ 处补为 $H'(-\alpha)$。它连续且有界。在 (18) 的下标上，令 $D_j=H(j)-H_0^*=(j+\alpha)K_\alpha(j)$。由 (15)–(16) 及指数展开，
$$
 1-(V_N U_N(j))^{-1}
       =-2N D_j + O(N^2 D_j^2)+O(N^3).
$$
除以 $N(j+\alpha)$，第二项为 $O(N)$，第三项也为 $O(N)$。后者用到 $0<3(j+\alpha)<3N<p^{d+1}$，故 $v_p(j+\alpha)\le d$。因此 (18) 等于
$$
 -2\mathcal B_{N,\sigma}\left(\sum_{\alpha=a,b}
                  \lambda_{\sigma,\alpha}K_\alpha(x)\right)+O(N).
$$
由反射 $K_a(-1-x)=-K_b(x)$，括号中的函数满足 [消失引理 (7)](interpolation.md)，故这整个部分趋于零。

## 3　单位部分的两个原函数

剩下的 (17) 恰为
$$
 \frac1N \mathcal B_{N,\sigma}
 \left(\sum_{\alpha=a,b}\lambda_{\sigma,\alpha} h(x+\alpha)\right).
 \tag{19}
$$
我们把括号写成 $V(x)+\sigma V(x+1)$，取奇函数 $V$，再用 [提取首项式 (10)](interpolation.md) 得到极限 $V'(0)$。

**$\sigma=-1$。** 直接取
$$
 V(x)=-3\big[H(x+a-1)-H(x+b-1)\big].
$$
由 (13) 它是奇函数，$V(x)-V(x+1)=3h(x+a)-3h(x+b)$。因此
$$
 V'(0)=-3\big[H'(-b)-H'(-a)\big]=6H'(-a).
$$

**$\sigma=1$。** 离散原函数有二倍公式
$$
 H(t/2-1)+H((t+1)/2-1)=2H(t-1)+c .
 \tag{20}
$$
两边在 $t$ 增一时的差都是 $2h(t)$，故相差常数。定义
$$
 G(t)=H(t-1)-H(t/2-1)+c/2 .
$$
则 $G(t)+G(t+1)=h(t)$。取 $V(x)=G(x+a)+G(x+b)$。

由于 $h(x+a)+h(x+b)$ 在 $x\mapsto -1-x$ 下反号，$-V(-x)$ 满足同一个方程。两解之差反周期为一、周期为二。奇素数下 $2\mathbf Z$ 在 $\mathbf Z_p$ 中稠密，所以该差只能为零，$V$ 确为奇函数。

对 (20) 求导并取 $t=a$，得到
$$
 H'(a/2-1)+H'(-a)=4H'(-b).
$$
这里用到了 $(a+1)/2=b$。另外 $b/2=a$，于是
$$
 \begin{aligned}
 V'(0)
 &=H'(-a)+H'(-b)-\frac{H'(a/2-1)+H'(b/2-1)}2\\
 &=3H'(-a).
 \end{aligned}
$$
两种情形都由 (14) 转为 (11) 的数值，证明完成。
