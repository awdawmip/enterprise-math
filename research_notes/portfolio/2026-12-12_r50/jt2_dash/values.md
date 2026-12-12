# 密集参数上的极限和中央分支的所有导数

沿用[主文](README.md)和[整块插值](block.md)记号。已有[精确余差定理](division.md)，所以只需在每一支的稠密参数上计算 $L_\sigma(A,0)$。第二个权在 $a=1/2$ 的读数将由整枝解析性延拓得到。

## 1. 将有理参数送入插值式

先取 $a\in(0,1)\cap\mathbf Q$，分母不含 $p$，$a\ne1/2$，并满足 $a\equiv-i\bmod p$。此时 $A=(a+i)/p$ 也在 $(0,1)$。先再略去 $A=1/2$，使两层的两个极点都可以分开。这些点在该分支稠密，因为可以固定任意模 $p^k$ 的剩余类，再增大与 $p$ 互素的分母，使开区间内有任意多个可选分子。下文取 $N=p^d,\ M=N/p$。记
$$
 R_{N,j}=\prod_{\ell=1}^j\frac{N-\ell}{N+\ell},\qquad
 \mathcal B_{N,\sigma}(f)=\sum_{j=0}^{N-1}\sigma^j R_{N,j} f(j),
$$
把 $\sigma$ 读为 $+1,-1$。定义
$$
 \mu_{+,a}=\mu_{+,b}=1,\qquad
 \mu_{-,a}=-\mu_{-,b}=\frac1{b-a}.
$$
由[有理插值式 (6)](../jt2_gamma/interpolation.md) 中的节点证明，任意这样的 $a,b$ 都有
$$
 \frac{S_{N,\sigma}(a)}{NC_N(a)}
    =\mathcal B_{N,\sigma}\left(
            \sum_{\alpha=a,b}\frac{\mu_{\sigma,\alpha}}{x+\alpha}\right).
\tag{18}
$$
事实上节点多项式只用到 $a+b=1$。插值分式分子依次为 $2x+1$ 和 $1$，分母同为 $(x+a)(x+b)$，再分解即可。

设 $V_N=\Phi(A,M)$，
$$
 U_N(j)=\prod_{\substack{1\le\ell\le j\\p\nmid\ell}}
                   \frac{1-N/\ell}{1+N/\ell}.
$$
则 $R_{N,j}=(-1)^{j-k}R_{M,k}U_N(j)$，其中 $j=pk+s,\ 0\le s<p$。将两层的 (18) 相减，若 $p\mid j+\alpha$，则 $s$ 是使 $\alpha+s$ 被 $p$ 整除的指标 $i_\alpha$，取 $i_a=i,\ i_b=p-1-i$。令 $\alpha'=(\alpha+i_\alpha)/p$。于是 $a'=A,\ b'=1-A$，且
$$
 (-\sigma)^{i_\alpha}\mu_{\sigma,\alpha}
       =\lambda_\sigma \mu_{\sigma,\alpha'} .
$$
右侧按参数 $A,1-A$ 定义系数。

由此，[主文式 (1)](README.md) 中的 $L_\sigma(A,M)$ 分成单位部分和极点部分，
$$
\begin{aligned}
 &\frac1N\,\mathcal B_{N,\sigma}
              \left(\sum_{\alpha=a,b}\mu_{\sigma,\alpha}u(x+\alpha)\right),\\
 &\sum_{\alpha=a,b}\mu_{\sigma,\alpha}
 \sum_{\substack{0\le j<N\\p\mid j+\alpha}}
       \sigma^j R_{N,j}
       \frac{1-(V_N U_N(j))^{-1}}{N(j+\alpha)} .
\end{aligned}
\tag{19}
$$
全过程先在有理数中重排。取极限时隐常数可以依赖固定的 $a,p$。

## 2. 求两部分的极限

[双权消失引理和提取首项](../jt2_gamma/interpolation.md) 给出下述两条结论，正是此处需要的形式。

* 若 $f$ 连续且 $f(-1-x)=-\sigma f(x)$，则 $\mathcal B_{N,\sigma}(f)\to0$。
* 若 $V$ 连续、奇，$V(x)/x$ 在零处连续补为 $V'(0)$，则
  $N^{-1}\mathcal B_{N,\sigma}(V(x)+\sigma V(x+1))\to V'(0)$。

两条都用到 $N=p^d$ 时各 $R_{N,j}$ 为单位。此处只在求原点值的过程中选取纯幂截断，整倍截断已由 (1) 统一处理。

由[式 (8)](block.md) 在 $X=M$ 处展开，有
$$
 \log V_N=2N H(-a)+O(N^3),\qquad
 \log U_N(j)=-2N H(j)+O(N^3)
$$
其中 $O(N^3)$ 表示赋值至少 $3d-O_{a,p}(1)$，对 $j$ 一致。第一式用 $i-pA=-a$，第二式展开每个因子的对数，只出现奇次。由反射，$H(-a)=H(-b)$。设 $K_\alpha(x)$ 在 $p\mid x+\alpha$ 的分支上为 $(H(x)-H(-\alpha))/(x+\alpha)$，补值为 $H'(-\alpha)$，其余分支为零。各 $K_\alpha$ 连续有界。对 (19) 第二行的下标，
$$
 \frac{1-(V_N U_N(j))^{-1}}{N(j+\alpha)}
   =-2 K_\alpha(j)+O(N).
$$
因为指数一次项为 $-2N(j+\alpha)K_\alpha(j)$，余下的对数误差除后为 $O(N)$。这里 $v_p(j+\alpha)\le d+O_a(1)$ 来自固定分母乘 $j+\alpha$ 为不超过常数倍 $N$ 的正整数。指数展开的二次及以上项由相同估计控制。又 $K_a(-1-x)=-K_b(x)$，故由第一条引理，(19) 的极点部分趋于零。

对单位部分，若 $\sigma=-1$，取
$$
 V(x)=-\frac{H(x+a-1)-H(x+b-1)}{b-a}.
$$
它是奇函数，$V(x)-V(x+1)$ 正是所需的单位权，$V'(0)=2H'(-a)/(1-2a)$。

若 $\sigma=1$，用二倍公式
$$
 H(t/2-1)+H((t+1)/2-1)=2H(t-1)+c .
\tag{20}
$$
两侧在 $t$ 增一时的差均为 $2u(t)$，故只差一个常数。设
$G(t)=H(t-1)-H(t/2-1)+c/2$，则 $G(t)+G(t+1)=u(t)$。取 $V(x)=G(x+a)+G(x+b)$，其与 $-V(-x)$ 满足同一方程 $V(x)+V(x+1)=u(x+a)+u(x+b)$。两解之差为周期二的连续函数，由稠密性只能为常数，再由方程为零。因此 $V$ 是奇函数，且
$$
 V'(0)=-\frac{H'(a/2-1)+H'(b/2-1)}2 .
$$

两种 $V$ 在零点都局部解析。对 (19) 第一行应用第二条引理即得[主文式 (2)](README.md)。在 $a=1/2$，由 $H'(-1/2)=0$，负号右侧的奇点可去，值为 $H''(-1/2)$。两边都是相应分支上 $A$ 的限制幂级数，先按连续性得全部取值相同，再由解析唯一性得逐系数恒等。

## 3. 插值分支的约定

用 $\chi$ 表示导子为 1 的平凡特征，或导子为 4 的奇特征 $\chi_4$，导子记为 $f$。令 $k\ge1$，平凡特征取 $k$ 偶，$\chi_4$ 取 $k$ 奇。置
$$
 n_r=(p-1)p^r-k,\quad
 B_{n,\chi}=f^{n-1}\sum_{j=1}^f\chi(j)B_n(j/f),\quad
 Z_{p,\chi}(k+1)=
 \lim_{r\to\infty}-\frac{1-\chi(p)p^{n_r-1}}{n_r} B_{n_r,\chi}.
\tag{21}
$$
只用 $n_r\ge2$ 的尾段，$B_n(x)$ 为 Bernoulli 多项式。若用 Kubota–Leopoldt 记号，按在 $1-n$ 插值 $\chi\omega^{-k}\omega^{-n}$ 的约定，这是 $L_p(k+1,\chi\omega^{-k})$，$\omega$ 为 Teichmüller 特征。以下直接从 (21) 证明存在性，以免把不同分支的 $\zeta_p(3)$ 混用。

记
$$
 I_{k,\chi}=\lim_{s\to\infty}\frac1{f p^s}
     \sum_{\substack{1\le j\le f p^s\\p\nmid j}}\chi(j)j^{-k}.
$$
下式给出所需解释，
$$
 I_{k,\chi}=k Z_{p,\chi}(k+1).
\tag{22}
$$
验证时将负幂 $-k$ 暂换为任一整数 $m$。从第 $s$ 层升至 $s+1$ 层，每个 $j$ 的提升为 $j+t f p^s,\ 0\le t<p$，其特征值不变。按 $f p^s t$ 作二项式展开，一次项在新平均值中为
$$
 \frac{m(p-1)}2\sum_{\substack{1\le j\le fp^s\\p\nmid j}}\chi(j)j^{m-1}.
$$
未平均的和至少被 $p^{s-1}$ 整除，这同[式 (7)](block.md)的升层计算一致，对有特征权和任意整数幂也成立。二次及以上项直接有赋值下界 $2s-(s+1)=s-1$。故各平均值随 $s$ 一致收敛，误差界不依赖 $m$。固定 $s$ 后，因单位上 $j^{n_r}\to j^{-k}$，两种极限可交换。另一方面，固定 $m=n_r$ 时，先不删 $p$ 倍数，按模 $f$ 分组并对 Bernoulli 多项式作步长 $p^s$ 的差商，即得极限 $B_{m,\chi}$。删去 $p$ 倍数给出因子 $1-\chi(p)p^{m-1}$。再用 $n_r\to-k$，(22) 成立。

## 4. 半参数附近的系数

在 $i=h$ 这一支写 $a=1/2+z$，其中 $z=pT$。记 $c=-1/2$，由对称性 $H(c+z)$ 为偶级数。对 (20) 求 $2k$ 阶导数并取 $t=0$，得到
$$
 H^{(2k)}(c)=(2^{2k+1}-1) H^{(2k)}(0)
 =-(2^{2k+1}-1)(2k)!\, Z_{p,1}(2k+1)
 \qquad(k\ge1),
$$
末步由[式 (6)](block.md)及 (22)。于是 $L_-(A,0)=H'(c+z)/z$ 给出[主文式 (4)](README.md) 的第二行。

当 $k$ 为正奇数时，分 $\chi_4$ 的两个非零剩余类有
$$
 I_{k,\chi_4}=\frac{I_k(-3/4)-I_k(-1/4)}{4^{k+1}}
            =\frac{2 I_k(-3/4)}{4^{k+1}},
$$
末步由 $H$ 的反射及[式 (6)](block.md)。因此
$$
 H^{(k)}(-3/4)=\frac{4^{k+1}}2\, k!\, Z_{p,\chi_4}(k+1).
$$
将 (2) 第一行在 $-3/4$ 处以增量 $\pm z/2$ 展开，得 (4) 的第一行。两种展开都是在已证整系数限制幂级数的范围内进行。高阶 $Z$ 值本身允许有 $p$ 分母，式 (4) 已带上必要的乘数。
