# 低次首位的有限域公式

取 $p\ge7$。这里仅需 $0\le k\le p-6$。由[式 (1)](README.md)，$B_p(k)=k$ 且 $B_p(k+1)=k+1$。仍用[式 (7)、(8)、(13)](growth.md)的 $F,P_n,P$。

## 1. 主公式

定义总次数小于 $p-1$ 的截断级数
$$
 \Omega=\exp\!\left(
 20q\, y+\sum_{\substack{3\le n\le p-2\\ n\ \mathrm{odd}}}
       \frac{u_n P_n}{n(n-1)}\right)
         \pmod{(p,\ \text{总次数}\ge p-1)},
 \qquad
 u_n=\frac1p\sum_{j=1}^{p-1}j^{1-n}\pmod p .
$$
$u_n$ 先求逆幂和模 $p^2$，整除 $p$ 后再取模 $p$。指数展开至多除以 $(p-2)!$。由[式 (8)、(9)](growth.md)，
$p^{-j}[\phi^{-1}]_j\equiv [\Omega]_j\bmod p$ 对 $0\le j\le p-2$ 成立。

**低次公式。**
$$
 \boxed{\displaystyle
 P\,\frac{L_k}{p^k}
   \equiv [F]_{k+7}-\chi [w]_3[\Omega]_{k+4}\pmod p.}
\tag{17}
$$
因此右端能被 $P$ 整除，即使 $P$ 的纯 $y$ 项在 $p=7$ 消失，仍可由多项式除法恢复每个系数。

把[式 (7)](growth.md) 两边除以 $p^7\phi$，写为
$$
 A\Lambda(x,y)L(x,y+1)-B L(x,y)
     =p^{-7}\big(F(px,py)-\chi p^3 w\phi^{-1}\big),\qquad
 \Lambda=\frac{\phi(x,y+1)}{\phi(x,y)}.
$$
由单位积的相邻比，$\Lambda$ 为
$$
 z^{p-1}\prod_{i=1}^7
 \frac{\prod_{0\le j<p,\ j\ne(p-1)/2}
              (j+1/2+p(y+\eta_i x))}
      {\prod_{1\le j<p}(j+p(y+\theta_i x))}.
$$
故其第 $a$ 次系数赋值至少 $a$。把 $x,y$ 换成 $x/p,y/p$ 再约化，每个分子或分母常数项提出后的乘积分别是
$1-(y+\eta_i x)^{p-1}$ 或 $1-(y+\theta_i x)^{p-1}$。常数项之比模 $p$ 为一。因此 $\Lambda(0,0)\equiv1\bmod p$，且 $1\le a<p-1$ 时第 $a$ 次系数至少有 $a+1$ 位。

在总次数 $k+7$ 上模 $p^{k+1}$ 比较。$L$ 高于 $k$ 次的部分由 (1) 消失。$\Lambda$ 的次数 $a>k$ 时不贡献。$1\le a\le k$ 时需配合 $L$ 中至少 $k-a$ 次的部分，故也至少有 $k+1$ 位。保留下来的左侧就是 $P L_k$。右侧来自 $w$ 的二次及以下部分，需要 $\phi^{-1}$ 的次数至少为 $k+5$，由[式 (10)](growth.md)赋值至少 $k+5$，因 $k+5\le p-1$。所以除以 $p^k$ 再取模即给 (17)。

## 2. $c_p$ 的简式

当 $p\ge11$，可以置 $x=0$。记
$$
 a=20q,\quad b=7u_3,\quad c=\frac{21}2 u_5 .
$$
于是 $[\Omega(0,y)]_5=(a^5/120+a^2b/2+c)y^5$，由 (17)
$$
 c_p\equiv
 \frac{[y^8]F(0,y)-168\chi(a^5/120+a^2 b/2+c)}{z-1}\pmod p.
$$
$[y^8]F(0,y)$ 直接将 $p$ 个短积截到八次，逐步乘以 $z(y+j+1/2)^7/(y+j+1)^7$。所有分母的常数项都为单位。$p=7$ 时用 $x=y=t$ 取 $t^8$ 的系数，$P(1,1)=9z$ 是单位，且 $L_1$ 关于 $x$ 偶，故仍给 $c_7$。

[复算](verify.py)采用 (17) 的统一形式，令 $y=t,\ x^2=b_0t^2$。当 $P\ne0$ 沿该方向成立时可逐次除去，$P=0$ 时检查右端必须为零。$p=1601$ 用 $b_0=0,1$ 得到 $L_2/p^2$ 的值分别为 $306,832$，故 $x^2$ 项为 $526$。另有[原和、水平和检验](exception.md)。
