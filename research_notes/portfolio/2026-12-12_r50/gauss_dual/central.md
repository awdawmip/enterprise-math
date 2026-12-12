# 中央参数的二重极点与逐层同余

设 $p\ge5$ 为素数，$N$ 为任意正的 $p$ 倍数，$d=v_p(N),\ M=N/p$，记
$$
 C_n=\frac{(1/2)_n^2}{(n!)^2}=\frac{\binom{2n}n^2}{16^n},
 \qquad B_m=\sum_{n=0}^{m-1}\frac{C_n}{2n+1}.
$$
$B_m$ 允许有 $p$ 分母。令 $H,J$ 为 [调和原函数](../jt2_gamma/limit.md) 的式 (12)，即从零起分别对单位倒数与单位对数求离散原函数。定义
$$
 \mathcal H_p=H''(0).
$$

**定理。** 对以上每个 $N$ 都有
$
 \boxed{\displaystyle B_N-p^{-1}B_M\equiv 7\mathcal H_p\, N^2 C_N
                   \pmod{p^{3d}}.}
 \tag{1a}
$

当 $N=p^d$ 时 $C_N$ 为单位，因而在 $\mathbf Q_p$ 中有
$$
 \boxed{\displaystyle
 \lim_{d\to\infty}\frac{B_N-p^{-1}B_M}{N^2 C_N}
        =H''(-1/2)=7\mathcal H_p.}
 \tag{1b}
$$
这里的上一层因子是 $p^{-1}$。不能直接将非中央参数公式中的 $1-2a$ 约去再代 $a=1/2$。

## 1　精确极点配对

沿用 [Legendre 节点插值](../jt2_gamma/interpolation.md) 中的 $R_{N,j},\mathcal B_{N,\sigma}$。对 $a=b=1/2$，该篇 (6) 中第二种权在部分分式分解之前的分母就是 $(j+1/2)^2$，故
$$
 \frac{B_N}{N C_N}
    =\mathcal B_{N,-}\left(\frac{1}{(x+1/2)^2}\right).
$$
写
$$
 c=-1/2,\quad V_N=C_N/C_M,\qquad
 U_N(j)=\prod_{\substack{1\le i\le j\\p\nmid i}}
              \frac{1-N/i}{1+N/i}.
$$
二者均属于 $1+p\mathbf Z_p$，因为半参数经过整块提取后仍为半参数，剩余的每条单位积遍历全部非零剩余类。

当 $j=pk+i$，$0\le i<p$，有 $(-1)^jR_{N,j}=(-1)^kR_{M,k} U_N(j)$。在 $p\mid j-c$ 的下标上 $j-c=p(k-c)$，因此上一层项可逐项配对，得到
$$
 \begin{aligned}
 \frac{B_N-p^{-1}B_M}{N^2 C_N}
 &=\frac1N \mathcal B_{N,-}\left(
             \frac{\mathbf1_{p\nmid x-c}}{(x-c)^2}\right)\\
 &\quad+\sum_{\substack{0\le j<N\\p\mid j-c}}
 (-1)^j R_{N,j}\frac{1-(V_N U_N(j))^{-1}}{N(j-c)^2}.
 \end{aligned}
 \tag{2}
$$
单位支外的指示分式按零解读。两边随后均乘 $C_N$。这样 [任意参数的分层计数](general.md) 保证所有权 $C_N R_{N,j}$ 整。分母的二次幂使单纯的对数三阶截断不够用，下面保留精确反射因子。

设 $\Delta_N J(x)=J(x+N)-J(x-N)$。由于单位对数 $l$ 为偶函数，式 (12) 给出 $J(-1-x)=-J(x)$，故 $\Delta_N J(-1-x)=\Delta_N J(x)$。又 $J(-N)=-J(N)$，因为 $p\mid N$。于是
$$
 \begin{aligned}
 \log_p V_N &= 2[J(c+N)-J(c)]-2J(N),\\
 \log_p U_N(j)&=J(j-N)-J(-N)-J(j+N)+J(N),\\
 -\log_p(V_N U_N(j))&=\Delta_N J(j)-\Delta_N J(c).
 \end{aligned}
 \tag{3}
$$
右边关于 $j-c$ 是偶函数，常数项为零。

## 2　整枝上的二重消去

我们需要 [有限精度界](../jt2_gamma/finite.md) 第 2 节的两条细化。对每个 $z\in\mathbf Z_p$，
$$
 \begin{array}{c|cc}
        & [y^k] H(z+py) &[y^k] J(z+py)\\\hline
 k\ge0 &p^{\min(k,3)}\mathbf Z_p &p^{\min(k,3)}\mathbf Z_p\\
 k\ge5 &p^4\mathbf Z_p &\\
 k\ge6 && p^4\mathbf Z_p
 \end{array}
 \tag{4}
$$
只需解释后两行。末尾部分块的逐项展开直接满足。完整块先展开 [原函数构造](../jt2_gamma/limit.md) 中 $h(i+pj),l(i+pj)$ 的 $j^\ell$ 项，再对 $j$ 求和。所得次数至多 $\ell+1$，赋值分别至少
$$
 \ell-\lfloor\log_p(\ell+1)\rfloor,\qquad
 \ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor\qquad(\ell\ge1).
$$
从 $\ell=4,5$ 分别起算，低于四的只有 $p=5$ 时第一式 $\ell=4$ 与第二式 $\ell=5$。两处整块系数都含 $\sum_{i=1}^4 i^{-5}\equiv0\bmod 5$，补回一位。平移 $y$ 即得任意中心 $z$ 的情形。

定义
$$
 K(x)=\begin{cases}
 (H(x)-H(c))/(x-c)^2 & p\mid x-c,\\
 0 & p\nmid x-c .
 \end{cases}
$$
反射给出 $H'(c)=0$，补 $K(c)=H''(c)/2$。我们证明对 $x=c+py$ 有限制幂级数同余
$$
 \frac{\Delta_N J(x)-\Delta_N J(c)}{2N(x-c)^2}
            \equiv K(x)\pmod{p^d}.
 \tag{5}
$$
写 $J(c+py)=\sum_{k\text{ 奇}}u_k y^k$，由反射只有奇次项。在 $y\mapsto y\pm N/p$ 的差中，减去常数项，除去 $2N p^2y^2$。取 $(N/p)$ 一次项就得到
$(J'(x)-J'(c))/(x-c)^2=K(x)$。其余项形如
$$
 p^{-3}u_k\binom{k}{r}(N/p)^{r-1}y^{k-r-2},
 \qquad 3\le r\le k-2,\quad r\text{ 奇}.
$$
当 $k\ge7$，赋值至少 $1+2(d-1)\ge d$。当 $k=5$，只有 $r=3$。除 $p=5$ 外，$u_5\in p^4\mathbf Z_p$，由上面完整块估计中 $\ell\ge4$ 的第二式得到。$p=5$ 时 $\binom53=10$ 正好补足一位。由此 (5) 已在除去消失因子后整体成立，$j-c$ 可以带任意多的 $p$ 因子。

由 (3)、(5) 及 $K$ 的整性，
$$
 \frac{1-(V_N U_N(j))^{-1}}{N(j-c)^2}
                  \equiv -2K(j)\pmod{p^d}
             \qquad(p\mid j-c).
 \tag{6}
$$
这里指数展开中次数 $r\ge2$ 的余项除后赋值至少 $(r-1)d-v_p(r!)\ge d$。

## 3　一次求和分部

置
$$
 V(x)=H'(x+c),\qquad U(x)=V(x)/x,\qquad U(0)=H''(c).
$$
$V$ 为奇函数，且 $V(x)-V(x+1)=\mathbf1_{p\nmid x-c}/(x-c)^2$。将 (2) 乘 $C_N$，由 [式 (9)](../jt2_gamma/interpolation.md) 与 (6) 得
$$
 \begin{aligned}
 \frac{B_N-p^{-1}B_M}{N^2}
 &\equiv C_N H''(c)-C_N\mathcal B_{N,-}(F)\pmod{p^d},\\
 F(x)&=U(x)+U(x+1)+2K(x).
 \end{aligned}
 \tag{7}
$$
由 (4)，$F$ 在每支 $x=i+py$ 上系数整，模 $p$ 为常数，模 $p^2$ 次数至多二。对 $K$ 的相关支，在中心 $c$ 除去 $p^2 y^2$ 可见此点。对 $U$ 在零支，先求导再除以 $py$，总计也只损失两位，次数减少二。其他支上的 $1/x$ 直接展开即可。允许二次项是为了覆盖 $p=5$。

由 [加权消失引理](general.md)，只需再证
$$
 \sum_{i=0}^{p-1}F(i)\equiv0\bmod p.
$$

## 4　有限域二阶和

本节先在 $\mathbf F_p$ 计算。用 $0\le s<p$ 代表剩余类，记
$$
 E_s=\sum_{0\le j<p,\ j\ne s}\frac{H(j)}{(j-s)^2}.
$$
整体平移一格，利用 $H(j)-H(j-1)=h(j)$ 和 $H(p-1)=H(0)$ 模 $p$，得
$$
 E_{s+1}-E_s
 =\sum_{u\ne0,s+1}\frac{1}{u(u-s-1)^2}
 =-\frac3{(s+1)^3}\qquad(0\le s<p-1).
$$
末式由部分分式及整段单位逆幂和在次数一、二时为零得到。两次求导可知 $H''(s+1)-H''(s)=2/(s+1)^3$。因而
$$
 E_s=E_0-\tfrac32(H''(s)-\mathcal H_p).
 \tag{8}
$$

下面回到 $\mathbf Z_p$ 确定常数。写 $A_r=\sum_{j=1}^{p-1}j^{-r}$。用 $j\leftrightarrow p-j$ 配对并用 $A_3\equiv0\bmod p$，可得 $2A_1\equiv-p A_2\bmod p^3$，特别 $A_1\in p^2\mathbf Z_p$。由 $H(x)$ 在零支为偶函数及 (4)，
$$
 \mathcal H_p\equiv 2H(p)/p^2=2A_1/p^2\pmod p .
$$
对精确恒等式
$$
 A_1=\sum_{j=1}^{p-1}\frac{(-1)^{j+1}}j\binom{p-1}j
     =-\sum_{j=1}^{p-1}\frac1j\prod_{k=1}^j(1-p/k)
$$
展开至二次。首个等号由积分 $(1-(1-x)^{p-1})/x$ 得到。一次项为 $p(A_1^2+A_2)/2$。二次项除去 $-p^2$ 后为
$$
 \sum_{k<l<j}\frac1{klj}+\sum_{k<j}\frac1{kj^2}
 \equiv E_0\bmod p
$$
其中所有下标在 $1,\ldots,p-1$。第一项为零模 $p$ 可由换元 $u\mapsto p-u$ 见到，第二项与 $E_0$ 只差 $A_3$。于是
$$
 2A_1\equiv p A_2/2-p^2E_0\equiv-A_1-p^2E_0\bmod p^3 .
$$
带回 (8) 便有 $E_s=-3H''(s)/2$ 模 $p$。

现在取 $s=(p-1)/2$，则 $s\equiv c\bmod p$。由 (4)，$H''(s)\equiv H''(c)\bmod p$。对 $1\le i<p$ 用
$$
 U(i)=-\frac1i\sum_{\substack{0\le j<i\\j\ne s}}\frac1{(j-c)^2}.
$$
交换求和次序并用 $\sum_{i=j+1}^{p-1}1/i\equiv-H(j)$，得到
$$
 \sum_{i=0}^{p-1} U(i)\equiv H''(c)+E_s=-H''(c)/2\pmod p.
$$
另一方面 $\sum_i K(i)\equiv K(c)=H''(c)/2$，故 $\sum_i F(i)\equiv0$。这样 (7) 的最后一项已消去。

最后对 [二倍公式 (20)](../jt2_gamma/limit.md) 求二阶导数并取 $t=0$，有 $H''(-1)+H''(-1/2)=8H''(-1)$，而 $H''(-1)=\mathcal H_p$。这完成 (1a)。由 $C_N/C_M\equiv1\bmod p$ 和 $C_1=1/4$，(1b) 也成立。

**复算常数。** 对每个 $r\ge1$，同样用零支偶性及 (4) 的四次以上界，
$$
 \boxed{\displaystyle
 \mathcal H_p\equiv\frac{2}{p^{2r}}
         \sum_{\substack{1\le j<p^r\\ p\nmid j}}\frac1j
                  \pmod{p^{2r-1}}.}
 \tag{9}
$$
若只需要 $d$ 位，取 $r=\lceil(d+1)/2\rceil$ 即可。先累加到 $p^{2r+d}$ 再做整除，不可直接在模 $p^d$ 下除 $p^{2r}$。
