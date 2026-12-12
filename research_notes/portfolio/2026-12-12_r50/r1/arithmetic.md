# 同一整数的整除义务与显式尾段

沿用[冻结定义](README.md)。本页证明 $d\ge5000,\ q\in J_d$ 时 $C(q,d)\ne0$，不需要任何实根渐近式。

## 1. 双边卷积恰好闭合的负整数段

固定 $1\le r\le n=\lfloor d/3\rfloor$。本节暂把预算变量置为 $q=-r$，并定义

$$
a=u+1,\quad b=m+1,\quad S=a+b=3q+2d+2,\quad J=d+2,
\quad D=S+J,\quad H=S-J+1,\quad L=S-1,\quad R=S(2S-1).
$$

此时 $u=d-r\ge1,\ m=d-2r\ge1$，且 $H=d-3r+1\ge1$。全部原分母非零。$R_u(d)$ 的分子含零因子，故 $E=0$。

按通常约定，下标越界的二项式系数取零。写 $j=k+1$。阶乘相消给出

$$
(k+1)R_u(k)=j\frac{\binom{2a}{a+j}}{\binom{2a}{a-1}} .
$$

第一支 $a_k$ 中另一因子的相应下标为 $J-j$，第二支 $b_k$ 中为 $J-1-j$。对 $h=J,J-1$，考虑

$$
\mathcal V(a,b,h)=
\sum_{j\in\mathbb Z}j(h-j)\binom{2a}{a+j}\binom{2b}{b+h-j}.
$$

若 $j\le0$，则 $h-j\ge d+1>b$。若 $h-j\le0$，则 $j\ge d+1>a$。故全部非零项都在原来的正下标范围，双边求和不增加任何项。这对 $a$ 换为 $a-1$ 同样成立。

令 $t=a+j,\ t'=b+h-j,\ M=S+h$，则 $t+t'=M$。以 $\binom{2a}{t}\binom{2b}{t'}$ 为权，Vandermonde 恒等式给出总和 $\binom{2S}{M}$。加权平均的 $t,t',tt'$ 依次为

$$
\frac{2aM}{2S},\qquad\frac{2bM}{2S},\qquad
\frac{4abM(M-1)}{2S(2S-1)}.
$$

这是把 $t\binom{2a}{t}$ 换成 $2a\binom{2a-1}{t-1}$ 后再次卷积。展开 $(t-a)(t'-b)$ 得

$$
\mathcal V(a,b,h)=ab\binom{2S}{S+h}
                     \frac{2h^2-S}{S(2S-1)} .
$$

若总和为零，也可从未归一化的二项式恒等式直接得到同一式。这个边界在 $3r=d$ 且把 $a$ 换为 $a-1$ 时会出现。

权重中 $(u-k)(u+k+2)=a^2-j^2$。因此

$$
\frac{a^2-j^2}{2(a-1)(2a-1)}\binom{2a}{a+j}
=\frac a{a-1}\binom{2a-2}{a-1+j}.
$$

故 $A$ 的两项也用同一卷积，参数换为 $a-1,b$，额外系数 $a/(a-1)$ 恰抵消归一化中的 $a-1$。

## 2. 固定次数的共同多项式

令

$$
B=\frac{ab\binom{2S}{D}}{\binom{2a}{a-1}\binom{2b}{b-1}},
\quad V_0=2J^2-S,\quad Q_0=D(2(J-1)^2-S),
\quad A_0=D(2d^2+4d+3-3q).
$$

则在上述每个 $q=-r$ 上，

$$
V=B\frac{V_0}{R},\qquad Q=B\frac{Q_0}{HR},\qquad
W=A=B\frac{A_0}{2LR}.
$$

其中 $Q$ 用到 $\binom{2S}{D-1}/\binom{2S}{D}=D/H$。$A$ 所需两个比值是

$$
\frac{\binom{2S-2}{D-1}}{\binom{2S}{D}}=\frac{D(S-J)}{2R},\qquad
\frac{\binom{2S-2}{D-2}}{\binom{2S}{D}}=\frac{D(D-1)}{2R}.
$$

余下的化简为

$$
(2J^2-S+1)(S-J)+(2(J-1)^2-S+1)(D-1)
=(2S-3)(2d^2+4d+3-3q).
$$

现在把 $S,J,D,H,L,R,V_0,Q_0,A_0$ 视为 $q,d$ 的整数多项式，定义

$$
\begin{aligned}
Z_0&=qH A_0+2L(Q_0+HV_0),\\
N(q,d)&=3q(4q+3d+1)^2 L A_0 Q_0-16 Z_0^2 .
\end{aligned}
$$

**只在 $q=-r$ 的上述负整数段**有

$$
C(-r,d)=\left.\frac{B^2 N(q,d)}{2H L^2R^2}\right|_{q=-r}.
$$

$B$ 在该段为正，因为 $D\le2S$。正预算处的 $C$ 仍用原始表达式，特别是 $E$ 必须保留。

## 3. 全段合并

恢复正整数预算 $q$。设 $C(q,d)=0$，取 $p>Y=4d+4$ 为素数，$p^e\mid q+r$。原始 $C$ 在 $-r$ 处的所有分母因子均为正且小于 $p$，由同余在 $q$ 处也都是单位，故

$$
0=C(q,d)\equiv C(-r,d)\pmod{p^e}.
$$

上一节系数 $B^2/(2H L^2R^2)$ 在 $-r$ 处也是单位。其涉及的所有阶乘上标至多 $2S\le4d-2$，其余线性因子逐个小于 $p$，包括 $2S-1$。所以 $p^e\mid N(-r,d)$，再由整数多项式同余，$p^e\mid N(q,d)$。

记 $v_p$ 为素数赋值。因 $p>n$，同一 $p$ 只在 $q+1,\ldots,q+n$ 中出现至多一次位置，且不整除 $n!$。因此得到

$$
\boxed{\,\prod_{p>Y}p^{v_p(\binom{q+n}{n})}\ \bigm|\ N(q,d)\,}.
$$

这里保留每个位置的全部重数。把不同 $r$ 的条件合并到同一正预算处，依赖的是其模 $p^e$ 余数都能用同一个 $N$ 表示。

## 4. 排除 $N$ 自身为零

令 $\alpha=q/d^2\in[4/5,4/3]$。在 $q,d$ 上赋权 2、1，$N$ 展开后恰有 55 个非零单项式，权次至多 15，最高部分为

$$
648q^5d(3q-2d^2)(13q-6d^2).
$$

写 $N(\alpha d^2,d)=\sum_{j=0}^{15}b_j(\alpha)d^j$。最高系数为 $648\alpha^5(3\alpha-2)(13\alpha-6)>370$。把单项式 $c\alpha^i$ 的绝对值逐一放大至 $|c|(4/3)^i$，最高系数的总上界小于 383000，$j=14$ 的负项绝对值总上界小于 1100000，$j\le14$ 的每个全系数绝对值总上界小于 8000000。故 $d\ge5000$ 时

$$
140d^{15}<N(q,d)<400000d^{15}.
$$

[arithmetic.py](arithmetic.py) 的 `polynomial` 从上节定义整系数展开并以分数核验各界。另对 $3\le d\le80$ 的 1053 个 $(-r,d)$ 独立核对原式和闭式的 $V,Q,A,E,C$，包括 $3r=d$ 边界。

## 5. 中段的九个素数

当 $5000\le d\le800000$，有 $20000000\le q\le853333333333$。[cover.cpp](cover.cpp) 给出[连续区间证书](certificates.md)，每个这样的整数 $q$ 在

$$
q<p\le q+\lfloor\sqrt{q/12}\rfloor
$$

内有九个不同素数。由 $q\le4d^2/3$，区间长度至多 $n$。由 $q\ge4d^2/5>Y$，九素数都进入第 3 节的整除式。它们的乘积超过 $(4/5)^9d^{18}>400000d^{15}$，与第 4 节矛盾。

## 6. 大范围的素因子质量

本节均为自然对数。先证明所用的两个初等界

$$
\theta(x)=\sum_{p\le x}\log p\le1.11x,\qquad
\theta(x)\le1.01x\quad(0\le x\le20000004).
$$

小范围只需在跳点检验。[arithmetic.py](arithmetic.py) 的 `theta` 用埃氏筛找到 1270608 个跳点，在每个前缀用
$\log p<\operatorname{bitlength}(p^{16})\cdot0.69315/16$
作上界，全部通过整数比较。$\log2\in(0.69314,0.69315)$ 用 $2\operatorname{artanh}(1/3)$ 的前十项与几何尾和核验。

为覆盖其余范围，记 $\psi(x)=\sum_{p^j\le x,\ j\ge1}\log p$，$F(x)=\log(\lfloor x\rfloor!)$。取

$$
T(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30).
$$

在阶乘赋值展开中，每个 $p^j$ 的系数为

$$
f(t)=\lfloor t\rfloor-\lfloor t/2\rfloor-\lfloor t/3\rfloor
-\lfloor t/5\rfloor+\lfloor t/30\rfloor,\qquad t=x/p^j.
$$

$f$ 是 30 周期函数，在整数 $0,\ldots,29$ 上直接代入可见值均为 0 或 1，且 $1\le t<6$ 时为 1。因此 $\psi(x)-\psi(x/6)\le T(x)$。

由积分比较，$|F(t)-(t\log t-t)|\le1+\max(0,\log t)$。所以 $x\ge1$ 时

$$
T(x)\le ax+5(1+\log x),\qquad
a=\frac{\log2}{2}+\frac{\log3}{3}+\frac{\log5}{5}-\frac{\log30}{30}<0.922 .
$$

在 $x,x/6,\ldots$ 上相加得

$$
\theta(x)\le\psi(x)\le\frac65 ax+
5(1+\log x)(1+\log_6 x).
$$

从 $x=20000000$ 起，右端除以 $x$ 后递减且小于 1.11。上述数值和以下对数端点都用 `log_constants` 的整数幂位长和有理上下界核实。

现在 $d\ge800000$。记 $X=q+n\le1.334d^2$，$B_*=\binom Xn$。阶乘赋值相减，二项式在每个 $p^j$ 上的贡献只会是 0 或 1。故小素数部分的对数至多为

$$
\sum_{p\le Y}v_p(B_*)\log p
\le\theta(Y)+\theta(\sqrt X)+
\sum_{3\le j\le\log_2 X}\theta(X^{1/j}).
$$

尾和除以 $d$ 后小于

$$
1.11\left(1.11d^{-1/3}
 +1.08\log_2(1.334d^2)d^{-1/2}\right)<0.070.
$$

前一项界 $j=3$，后一项包住 $j\ge4$。两项均递减，在 $800000$ 处用 $d^{1/3}>92$、$\sqrt d>894$、$\log_2(1.334d^2)<40$ 即可。

当 $800000\le d\le5000000$ 取 $c=1.01$，更大时取 $c=1.11$。前一段 $Y,\sqrt X$ 均不超过 20000004。又 $\sqrt X\le d\sqrt\alpha+1$，故小素数部分的对数除以 $d$ 至多为

$$
c(4+\sqrt\alpha)+0.071.
$$

另一方面，$\log(n!)\le n\log n-n+1+\log n$ 给出

$$
\begin{aligned}
\log B_*&\ge n(\log(q/n)+1)-1-\log n\\
&\ge \frac d3(\log(3\alpha d)+1)-2\log(4d)-2 .
\end{aligned}
$$

后两项的损失小于 $0.001d$。对两种 $c$，函数
$(\log(3\alpha d)+1)/3-c(4+\sqrt\alpha)$
关于 $\alpha$ 递减，故只需在 $4/3$ 估计。在两段左端分别用 $\log3200000>14.95$、$\log20000000>16.8$ 和 $\sqrt{4/3}<1.16$，差均大于 0.1。合并后

$$
\sum_{p>Y}v_p(B_*)\log p
>(0.1-0.071-0.001)d
>\log(400000d^{15}).
$$

最后一式在 $d=800000$ 已成立，右端除以 $d$ 递减。这排除了第 3 节的必要整除式，也闭合了无界段。
