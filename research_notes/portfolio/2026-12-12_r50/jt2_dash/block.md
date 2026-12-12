# 整块插值和半点的精确反射

下文 $\nu=v_p$。沿用[主文](README.md)的 $a=-i+pA,\ b=1-a,\ h=(p-1)/2$。总次数按 $A,X$ 两个变量计。

## 1. 离散原函数与平均值

写
$$
 l(x)=\begin{cases}
 \log(x^{p-1})/(p-1)&p\nmid x,\\
 0&p\mid x,
 \end{cases}
 \qquad
 u(x)=\begin{cases}1/x&p\nmid x,\\0&p\mid x.\end{cases}
$$
取 $H,J$ 满足
$$
 H(0)=J(0)=0,\qquad H(x)-H(x-1)=u(x),\qquad J(x)-J(x-1)=l(x).
$$
由[离散原函数的构造](../jt2_gamma/limit.md)，它们在每一支 $c+p\mathbf Z_p$ 上由变量 $y=(x-c)/p$ 的限制幂级数给出。为回顾收敛性，令 $0\le c<p$，把正整数段分成长度 $p$ 的完整块与最后 $c$ 个单位。对 $1\le j<p$，$u(j+py),l(j+py)$ 的 $r\ge1$ 次系数赋值至少为 $r-\nu(r)$。将每一块中的 $y^r$ 换为 $\sum_{0\le j<y}j^r$ 的多项式至多损失 $\lfloor\log_p(r+1)\rfloor$ 位，因其是 $d!\binom y{d+1}$（$0\le d\le r$）的整线性组合。因此各支的级数都收敛，整平移后也成立。唯一性来自周期一的连续函数必为常数。

由奇偶性及求导，
$$
 J(-1-x)=-J(x),\quad H(-1-x)=H(x),\quad J'(x)=H(x)+J'(0).
\tag{5}
$$
特别在 $p\mathbf Z_p$ 上有 $J(-x)=-J(x), H(-x)=H(x)$。

对 $k\ge1$ 以及 $c\in\mathbf Z_p$，记
$$
 I_k(c)=\lim_{r\to\infty}\frac1{p^r}
       \sum_{\substack{1\le j\le p^r\\p\nmid c+j}}\frac1{(c+j)^k}.
$$
该极限存在，且
$$
 H^{(k)}(c)=J^{(k+1)}(c)=(-1)^{k-1}(k-1)!\,I_k(c).
\tag{6}
$$
事实上，对 $J(x+p^r)-J(x)=\sum_{j=1}^{p^r}l(x+j)$ 求 $k$ 阶导数，在 $x=c$ 取值，除以 $p^r$ 后令 $r\to\infty$ 即可。这里各次导数来自固定支上的收敛幂级数。

记 $I_k=I_k(0)$。有
$$
 \nu(I_k)\ge-\mathbf1_{p-1\mid k}.
\tag{7}
$$
模 $p$ 的非零剩余类逆 $k$ 次幂和在 $p-1\nmid k$ 时为零。由第 $r$ 层升到 $r+1$ 层，未除 $p^r$ 的和变为原来的 $p$ 倍模 $p^{r+1}$。这是将每个单位 $j$ 换成 $j+t p^r$（$0\le t<p$）后展开，一次项含 $\sum t$，其余至少二次。从第一层归纳并取极限即得。

## 2. 整块函数的系数

定义
$$
 \Phi(A,X)=\exp\!\left[
 J(i-pA+pX)-J(i-pA-pX)-2J(pX)\right] .
\tag{8}
$$
对任意 $m\ge0$ 有整块恒等式
$$
 C_{pm}(a)= C_m(A)\Phi(A,m).
\tag{9}
$$
具体地，置
$$
 U(A,X)=
 \frac{\prod'_{j=0}^{p-1}(a+pX+j)(b+pX+j)}
      {\prod'_{j=0}^{p-1}(1+pX+j)^2}.
$$
撇号在分子两组分别略去 $j=i,p-1-i$，在分母略去 $j=p-1$。各完整单位组模 $p$ 遍历所有非零类，$U\equiv1\bmod p$。在 $p$ 项一块的连乘中，被略去的因子合起来恰好给出 $C_m(A)$。剩余乘积取对数，得到
$$
 J(a-1+pm)-J(a-1)+J(b-1+pm)-J(b-1)-2J(pm).
$$
由 (5) 即为 (8) 的指数。因此 $\Phi(A,0)=1,\ \Phi(A,X+1)=U(A,X)\Phi(A,X)$，后式可直接作差验证。取值在非单位的 $a$ 上也没有除去零值。

**系数界。** $\Phi,\Phi^{-1}\in 1+p\mathbf Z_p\langle A,X\rangle$。其总次数 $t$ 的所有系数赋值至少
$$
 t-\nu(t!).
\tag{10}
$$
先证指数内的级数满足同一界。将
$J(i+py)=J(py)+\sum_{j=1}^{i}l(j+py)$
代入。有限对数和的正次数 $t$ 系数赋值至少 $t-\nu(t)$。余下的部分为
$$
 J(p(X-A))+J(p(X+A))-2J(pX),
$$
因 $J$ 在零支为奇函数，只有奇次 $t$，且一次项与纯 $X$ 项消去。对 $t\ge3$，由 (6)、(7)，
$$
 \nu([y^t]J(py))\ \ge\
 t-\nu(t(t-1))-\mathbf1_{p-1\mid t-1}.
$$
若 $t\ne p$，最后一项即使为 1 也由 $\nu((t-2)!)$ 覆盖。唯一的例外 $t=p$ 只留下混合单项式，每项的二项式系数都被 $p$ 整除，故 (10) 仍成立。

最后，两个服从 (10) 的级数相乘仍服从该界，由二项式系数整性可知。对单个总次数 $t\ge1$ 的单项式取指数，次数 $kt$ 的分母估计用
$$
 \frac{(kt)!}{(t!)^k k!}\in\mathbf Z
$$
即可，因为它数出将 $kt$ 个不同对象分成 $k$ 个无序的 $t$ 元组的方式数。对所有单项式逐个处理，得到正负两个指数级数的界。$t-\nu(t!)$ 趋于无穷且 $t>0$ 时至少为 1，所以这些操作在限制幂级数环中均收敛。

## 3. 第二个权的奇点

令
$$
 B_j(A,X)=\frac{(a+pX)_j(b+pX)_j}{(1+pX)_j^2}\quad(0\le j<p).
$$
我们证明
$$
 \boxed{\displaystyle \Phi(A,-1/2) B_h(A,-1/2)=p\lambda_-.}
\tag{11}
$$
置 $T=a-1/2$，$s=h-i$，$P(T)=\prod_{r=1}^h(r^2-T^2)$，$D=\prod_{r=1}^h(r-1/2)^2$。直接整理，
$$
 B_h(A,-1/2)=P(T)/D,\quad p\lambda_-=(T-s)/T,\quad
 Q(T)=\frac{T P(T)}{(T-s)D}.
$$
当 $s=0$，第二式按恒等于 1 解读。$Q$ 是 $p$ 整系数多项式，因为 $s\in[-h,h]$。在 $X=-1/2$ 的完整分子积中，配对得 $-T^2 P(T)^2$，被略去的乘积为 $-(T-s)^2$。完整单位分母为 $D^2$，故 $U(A,-1/2)=Q(T)^2$。

又 $D\equiv(h!)^2$，$P(T)\equiv(h!)^2(1-T^{p-1})\bmod p$。代入 $T\equiv s\bmod p$ 时，$Q$ 模 $p$ 的值正是 $T-T^p$ 在 $s$ 的导数 1。这一步选定了平方根的符号。由 (8) 及 $J$ 的奇性，$\Phi(A,-X)\Phi(A,X)=1$。因而
$$
 1=\Phi(A,-1/2)^2 U(A,-1/2)
   =\big(\Phi(A,-1/2)Q(T)\big)^2 .
$$
两因子均为 1 模 $p$，所以乘积等于 1，(11) 得证。这是整枝上的恒等式，$T=s$ 处的消去也已包括。
