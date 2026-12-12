# 双项的次阶预算与非主值例外需要的逼近精度

沿[归一化](records.md)，$C=\mu/\ln10$，$R=|b+ia|$，$U=\ln R$，$D=|kj-mp|$，$h=\operatorname{bitlen}H_0$。把两斜率中较大的写为 $e^{-X}$，较小的写为 $e^{-Y}$，故 $0<X\le Y$ 且 $C=1/X+1/Y$。本页所有渐近均限于双项。自然对数用 $\ln$，二进制用 $\log_2$。

## 1. 在每个足够大的预算下的主值见证

设
$$
       s=\operatorname{bitlen}h,\qquad A=h\ln2,\qquad L=\ln A .
$$
以下定量式取 $s\ge1024$，故 $L>700$。生成见证时遍历全部整数 $\lceil s^2/2\rceil\le t\le s^2$。设
$$
            Q=2^t,\qquad n=\left\lfloor\frac{h-t-3}{t+1}\right\rfloor.
$$
取最大的整数 $0<a'<Q$，使 $(Q+ia')^n$ 的展开八分圆标号为 0。只用高斯整数乘法和每步的八分圆穿越计数即可二分。$a'=1$ 可用，$n\ge2$。记 $\vartheta=\arg(Q+ia')$。两原子为该方向与 $(1+i)(Q-ia')^n$ 的本原化，角为 $\vartheta$ 和 $\eta-n\vartheta$，系数为 $n,1$。两原子均严格，且自由列非零、倍数不同，故互异。带符号乘积精确为正比例的 $1+i$，展开标号保证无额外整圈。两分母分别小于 $2^{t+1}, 2^{(t+1)n+1}$，总位数至多 $h-1$，最高分母严格小于 $2^{h-1}$。

生成过程不用实数目标拟合。为估算已有见证的成本，分析其中 $t=\lceil L^2/\ln2\rceil$ 的成员。这在上述区间内，由 $0.68s<L<0.7s$ 和 $0.69<\ln2<0.7$ 可验。下式保留足够的余量，
$$
       \ln n\ge L-2\ln L-0.01,\qquad n\le A.
$$
确实 $n\ge (A-(2t+4)\ln2)/((t+1)\ln2)$，分母至多 $L^2+2$，分子至少 $A-2L^2-6$。由标号最大性，$0<\eta-n\vartheta\le n/Q$。第一斜率不超过 $\tan(\eta/n)\le(1+0.001)\eta/n$，第二斜率不超过 $2n/Q$。这是由 $\sin v\le v,\ \cos v\ge 1-v^2/2$ 即得。因而两个对数至少分别为
$$
       X_0=L-2\ln L-\ln\eta-0.02,\qquad Y_0=L^2-L-1 .
$$
取两倒数和的倒数，至少为 $X_0-X_0^2/Y_0$。于是对于高度上限不小于 $H_0$ 的任一前沿候选，以上见证预算更低，迫使
$$
                  C^{-1}\ge L-2\ln L-\ln\eta-1.1=:\mathcal L.        \tag{7}
$$
用 $o(1)$ 替代估计中对 $\ln n$ 和第一斜率的固定松弛，还给出
$$
                C^{-1}\ge L-2\ln L-\ln\eta-1-o(1).                   \tag{8}
$$
这些结论同时适用于端点及主值前沿。若直接给定总位数上限 $h$，或总分母对数预算 $\sum\log_2 B_i\le h$，同一批见证也可用。

## 2. 行列式决定所需的高度精度

(7) 给 $X\ge\mathcal L$ 和 $Y\ge2\mathcal L$。由 (2)，$mU\le A+\tfrac12\ln2$，$U\ge\ln\sqrt5>0.8$，故 $m\le2A$。又由 $\eta D\le m(e^{-X}+e^{-Y})$ 及 $2Ae^{-2\mathcal L}<10^{-3}$，
$$
               X\le L-\ln(D U\eta)+0.01.
$$
而 $XY/(X+Y)\ge\mathcal L$ 蕴含 $X-\mathcal L\ge \mathcal L^2/(Y-\mathcal L)>\mathcal L^2/Y$。因 $\mathcal L\ge0.97 L$，令 $w=DU/L^2$ 得
$$
          \boxed{\displaystyle
          \ln w+\frac{0.94 L^2}{Y}\le1.11.}                           \tag{9}
$$
由此
$$
             DU<4L^2,\qquad
             Y\ge 0.94e^{-0.11}DU>0.8 D U,\qquad
             Y\ge\frac{0.94L^2}{2+2\ln L}.                          \tag{10}
$$
第二个不等式用 $x-\ln x\ge1$ 取 $x=0.94 L^2/Y$，第三个用 $DU>0.8$。若取 $L\to\infty$ 的形式，(8) 给出
$$
           \ln w+\frac{(1-o(1))L^2}{Y}\le1+o(1),
                \qquad Y\ge(1-o(1))D U .                             \tag{11}
$$
这一步用到两项倒数和，单独估计最大的斜率得不到 $Y$ 与 $D$ 的这种比较。

分两种情形。

* 若 $D\ge3$，则 $Y>2.4U$。若 $D=1$ 且 $w\le1/10$，也有 $Y>2.4U$，因为 $w(1.11-\ln w)\le (1.11+\ln10)/10<0.94/2.4$。
* 剩余情形必为主值，$U>L^2/10$，$m<11 A/L^2$。

在第一种情形，用 $(r,j')$ 记对应较小斜率的标号。$1\le r\le m$，$\gcd(r,j')=1$ 来自[标号约分](records.md)。有
$$
  \left|\frac ab-\tan\frac{j'\eta}{r}\right|
       \le \frac{2e^{-Y}}r < \frac1{4b^{7/3}} .                       \tag{12}
$$
第一步用 $[0,\eta]$ 上 $\tan$ 的导数不超过 2，第二步用 $U\ge\ln b$、$Y>2.4U$ 及 $Y\ge2\mathcal L>1300$，从而 $Y-(7/3)\ln b>Y/36>\ln 8$。$j'$ 不可能为 0 或 $r$，因严格本原斜率距 0 和 1 至少为 $1/b$。故 $a/b$ 必是一个**常规连分数收敛分数**，由 Legendre 的 $1/(2b^2)$ 判据。目标无理源于严格有理斜率不可能为整八分圆角的有理倍。

若是两资源联合前沿的非主值例外，[式 (6)](records.md)又迫使 $m$ 本身刷新余角纪录，即 (12) 中 $r=m,\ j'=j$。所以要出现一次非主值入列，既需最邻近的高层跳过低层，还需高斯根自身给出异常精确的有理逼近。这些都是必要条件。

## 3. 无系数上限时的次阶夹逼

本节另用 Baker–Wüstholz 的线性对数下界。只需其固定次数、固定项数形式。若 $\xi\in\mathbb Q(i)\setminus\{0,1\}$ 且 $|\xi|=1$，取主对数，$a_1,a_2$ 为绝对值至多 $n$ 的整数，$a_1\log\xi+a_2\log i\ne0$，则
$$
       -\ln |a_1\log\xi+a_2\log i|
                 \ll (1+h_{\rm abs}(\xi))\ln(2n).
$$
这里 $h_{\rm abs}$ 是绝对对数高度，主对数的模本身有绝对上界。若一个整数系数为零，可另用单项界。出处见 [Baker 与 Wüstholz, *Logarithmic forms and group varieties*, 1993](https://doi.org/10.1515/crll.1993.442.19)。算法和 (7)–(12) 不需要这条输入。

取 $\xi=(b+ia)/(b-ia)$，它满足
$$
             (a^2+b^2)X^2-2(b^2-a^2)X+(a^2+b^2)=0 ,
$$
两个共轭均模 1，故 $h_{\rm abs}(\xi)\le U$。$r\log\xi-j'\log i=2i(r\arg z-j'\eta)$ 非零，对应的斜率至少为后者模的一半。于是
$$
                          Y\ll U\ln(2m).                            \tag{13}
$$

取下列任一资源帽，记其可用的自然对数预算为 $A$。

| 资源限制 | $A$ |
|---|---|
| $\mathcal B\le B$ | $B\ln2$ |
| $\sum\log_2 B_i\le B$ | $B\ln2$ |
| $\max B_i\le H$ | $\ln H$ |

令 $L=\ln A$。也可同时限制上述条件，取 $A$ 的最小值。对端点、主值、正系数主值三种可行集合，分别令 $C_{\min}$ 为最小值。则
$$
 \boxed{\displaystyle
 \frac1L+\frac{\ln L-O(1)}{L^2}
       \ \le\ C_{\min}\ \le\
 \frac1L+\frac{2\ln L+\ln\eta+1+o(1)}{L^2}.}                         \tag{14}
$$
这里论证适用于实数预算趋于无穷。上界在第 1 节取 $h=\lfloor A/\ln 2\rfloor$ 即可，$L$ 只改变 $O(1/A)$。下界对所有可行对都成立。$mU\le A+\frac12\ln2$，故
$$
         X\le\ln(2m/(D\eta))\le L-\ln(DU)+O(1),\qquad
         Y\le C_1 U L ,
$$
第二式来自 (13)。用 $1/X\ge1/L+(L-X)/L^2$，
$$
   C\ge \frac1L+\frac{\ln(D U)-O(1)+L/(C_1 U)}{L^2}
       \ge \frac1L+\frac{\ln L+\ln D-O(1)}{L^2}.
$$
末步取 $t=L/(C_1 U)$ 用 $t-\ln t\ge1$。这证明了 (14)。在 (14) 的任一类真正最优解上，或在以自身最大位数作参数的双资源前沿上，还可读出
$$
      D\ll L,\qquad
      L/\ln L\ll U\ll L^2,\qquad
      A/L^2\ll m\ll A\ln L/L.                                       \tag{15}
$$
第一式直接比较上、下界，$U$ 的下界来自 $U>0.8$ 与 $\ln(DU)+L/(C_1 U)\le2\ln L+O(1)$，上界由同式得。$m$ 的下界来自 (8) 和 $X\le\ln(2m/(D\eta))$，上界来自 $mU\le A+O(1)$。

[前件](../../../portable_direct/20261118_fair_queue_6b0fba/eleventh/machin.md)已证明任意固定支撑数的首项，双项即 $C_{\min}\sim1/L$。(14) 确定双项的下一阶误差量级为 $\ln L/L^2$，系数仍有 $[1,2]$ 的空档。此处不推广到三项以上。
