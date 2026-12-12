# 截在单个比值，允许保留的商口数任意慢地增加

## 1. 比值截断

在每个倍增块 $N\le n<2N$ 取一个实数 $q=q_N>1$，行内要求 $n/m<q$，即
$$
                  F_q(n)=G_{n/q}(n).
$$
用[定义与检验区间](extract.md)的记号。严格不等号使 $n/q$ 若为整数，该整数不纳入。以下各定理在把该端点改成纳入时也成立，一行至多只差 $O(\log(2N))$。

**定理 1。** 对任意 $q_N\to\infty$，没有速度或单调性限制，有
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac{\log(1+\Delta_N(F_{q_N};V)^2)}{\log N}
                         =2\Theta-1 .}                              \tag{11}
$$
$N$ 走遍整数。对任意固定 $0<\epsilon<1/2$，每块任取 $1+\epsilon\le q_N\le3/2$，结论也成立。两种情形的上界均为
$$
               \Delta_N(F_q;V)^2\ll N^{2\Theta-1}(1+\log N)^3,         \tag{12}
$$
此上界对全部 $q>1$ 一致。定理断言每个充分大块上的下界指数。没有从一次全局 Mellin 极点直接跳到这一点。

## 2. 连续行与端点

先记 $x=Ne^u$，$0\le u<L$，$n=\lfloor x\rfloor$。对任意 $0\le y\le n$，由[背景估计 (13)](../carry_ports/cutoff.md)和[原始计数误差 (3)](../carry_gram/identities.md)有
$$
        G_y(n)=\int_{(y,x]}(\kappa(x/z)-g)\,dE(z)+O(\sqrt N).            \tag{13}
$$
逐项看，换 $\alpha_n$ 为 $g$ 代价 $O(N^{1/3}\log(2N))$。补上素数幂的代价为 $O(\sqrt N)$，由 Chebyshev 界逐幂求和。整数背景换成 Lebesgue 测度在 $n$ 处用所引的背景估计，$y\le2$ 的小段可直接估计。整数 $\Lambda$ 质量在 $n$ 到 $x$ 的跳变只可能来自 $m\mid 2n+1$，总质量至多 $\log(2n+1)$。连续背景在 $z>1$ 的跳变按每个 $j/2$ 所涉长度至多 $2/j$ 求和，$z\le1$ 用总长度。这也说明将 $y=n/q$ 再换为 $x/q$ 只需增加 $O(\log(2N))$，即使最后端点超过 $n$ 也一样。

当 $q>N/2$，少掉的 $m$ 不超过 4。直接用
$$
             F_q(n)=bE(x)-E(2x)+O(\sqrt N)                            \tag{14}
$$
即可，见[全行式 (1)–(3)](../carry_gram/identities.md)。以下取 $q\le N/2$。设
$$
 Q_q(s)=-g+\sum_{3\le j<2q}(-1)^{j+1}(2/j)^s
                   -(\kappa(q-)-g)q^{-s}.
$$
这里 $\kappa(q-)$ 为左极限。将 (13) 的积分按 $x/z=j/2$ 分片，除去零测集得到
$$
       -gE(x)+\sum_{3\le j<2q}(-1)^{j+1} E(2x/j)
                   -(\kappa(q-)-g)E(x/q).                           \tag{15}
$$
注意 $j=3$ 项为正，$j=4$ 项为负。$(x/q,x]$ 的左端若正好有跳变，积分内靠近该端点的取值是 $\kappa(q-)$，所以 (15) 不再加 $j=2q$ 项。这里所有 $E$ 的自变量至少为 2。

按[显式公式的局部收敛](../rh_carry/shells.md)，
$$
 E(z)=-\sum_\rho m_\rho z^\rho/\rho
                    -\log(2\pi)-\tfrac12\log(1-z^{-2})
$$
在 $z\ge2$ 的对数变量按局部 $L^2$ 理解。将每个固定块上有限多个值代入 (15)，平滑项合计 $O(1)$，因为该修正在 $[2,\infty)$ 有界且单调，中间和的符号交错。因此 $F_q(n)$ 由[式 (6)](extract.md)和 $O(\sqrt N)$ 给出，零点系数为
$$
             A_N(\rho)=
        \begin{cases}
               -Q_q(\rho), &q\le N/2,\\
               2^\rho-b,&q>N/2 .
        \end{cases}                                                \tag{16}
$$

## 3. 对全部高度和任意比值的上界

下面核对[式 (7)](extract.md)。对第一式，交错求和或全变差界给
$|Q_q(\rho)|\ll 1+|\rho|\log N$，从 $(2/z)^\rho$ 的导数直接积分即可。对第二式，记 $R=1+|\gamma|$。中间和的 $j\le R$ 部分逐项用
$$
                (2N/j)^\beta\le (2N/j)^\Theta
                                      \ll N^\Theta j^{-1/2}
$$
得到 $O(N^\Theta\sqrt{\min(R,N)})$。若有 $j>R$，仍用交错变差，此段至多
$$
      C N^\Theta\left(R^{-1/2}
                   +|\rho|\int_R^\infty z^{-3/2}dz\right)
            \ll N^\Theta\sqrt R .
$$
在实际求导区间 $z\le N$ 才用 $(2N/z)^\beta\le (2N/z)^\Theta$，随后只把上界积分延长。另两个端点可直接估计。除以 $|\rho|\asymp R$ 即得 (7)。于是[局部平方估计](extract.md)给
$$
    \int_0^L |F_q(\lfloor Ne^u\rfloor)|^2du
                    \ll N^{2\Theta}(1+T)^3.
$$
取零拟合，并按整数格积分，即得 (12)。

## 4. 下界和任意慢的移动整口

固定一枚 $\rho_0$，由交错求和或[全核的 Mellin 变换 (5)](../carry_ports/moving.md)有
$$
 Q_q(\rho_0)=b-2^{\rho_0}+O_{\rho_0}(q^{-\beta_0}).
$$
直接算也可。$\sum_{j\ge1}(-1)^{j+1}j^{-s}=(1-2^{1-s})\zeta(s)$ 在 $\Re s>0$ 延拓，减去 $j=1,2$ 两项，乘以 $2^s$ 并减 $g$ 给出极限。尾部由交错变差估计。对固定 $\rho_0$，$|2^{\rho_0}|>1>b$，故 (16) 在 $q_N\to\infty$ 时模最终有正下界。对 $1+\epsilon\le q\le3/2$，$Q_q(s)=-g(1-q^{-s})$，也有同一结论。更一般地，只要对所选固定 $\rho_0$ 有 $\liminf_N |A_N(\rho_0)|>0$ 就可运行以下抽取。

设 $\Theta>1/2$。在一段固定正长度的分段内部用[抽取引理 (5)、(8)](extract.md)，取 $\ell=1,\ W=T$，于是 $B=o(T)$。由 (13)–(16)，
$$
 C T^C\sqrt N(1+\Delta_N(F_q;V))
   \ge c_{\rho_0}N^{\beta_0}e^{-C_{\rho_0,a} B}
          - C (1+T)^C(N^a+N^\Theta e^{-c_d T}).                       \tag{17}
$$
先定区间和 $c_d$，再取任意接近 $\Theta$ 且 $\Theta-\beta_0<c_d/2$ 的固定零点，最后定 $a$ 在 $1/2,\beta_0$ 之间。右端主项最终严格压过误差。因为 (17) 对所有充分大 $N$ 成立，所求下极限至少为 $2\beta_0-1$。依次取这些固定的零点，得 $2\Theta-1$。若 $\Theta=1/2$，下界直接来自非负性。结合 (12) 完成证明。

**推论。** 若 $q=q(n)>1$，在每个块上是至多固定 $M$ 段的常数，且 $\inf_{N\le n<2N}q(n)\to\infty$，则 (11) 仍成立，上界 (12) 的常数可依赖 $M$。上界按每段单独放大到全块即可。对下界，只需在 $V$ 的分割与 $q$ 的分段取共同细分后选最长一段，舍去两端整数格后的对数长度仍有统一正下界。抽取引理可在随 $N$ 移动的区间使用。相同证明适用于各段均在 $[1+\epsilon,3/2]$ 的情形。

特别地，取 $q(n)=\lfloor\tau\log n\rfloor$，$\tau>0$ 固定，或 $q(n)=\lfloor\log\log n\rfloor$，有限个 $q(n)\le1$ 的小行任意处理。每个大块中的分段数有界。原行只留 $j=\lfloor n/m\rfloor<q(n)$ 的**完整商口**，$1\le j<q(n)$ 的权没有过渡。也可在每个二进块预先指定任意慢地趋于无穷的整数口数，取 $q$ 为该数加一。

这些观察使用比值截点。若要求严格的 $n/m<\tau\log m$，相应的临界比值随 $n$ 连续漂移，通常不会在一整段上恒定。这里没有用取整来替代那个原命题。
