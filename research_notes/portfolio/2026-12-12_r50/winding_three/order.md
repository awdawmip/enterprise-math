# 成本的严格次序

沿用[两类参数](atoms.md)。本页只比较成本，精确原子已由整数式给出。记 $\theta(V)=\arg(b+ia)$。

## 1. 单侧单调性

记 $v=\ln\cot x$，则 $f'(x)=2\cosh v/v^2$，故 $f'>1+2/\sqrt6>1.8$，只须展开到 $v^4$ 项。它先减后增，在 $v\tanh v=2$ 对应的 $x_0$ 处取最小值，$x_0<e^{-2}<0.14$。由
$$
 f'(\arctan(3/11))=\frac{130}{33\ln^2(11/3)}<2.4
$$
知在 $[x_0,\arctan(3/11)]$ 上 $f'<2.4$。并且 $\arctan(1/7)>0.14$。

当 $x_0\le\theta<z$，$F_I'=f'(\theta)-3f'(\eta-3\theta)<0$。若 $0<\theta<x_0$，用 $v>2$ 及 $\sin2\theta\ge4\theta/\pi$，得 $f'(\theta)\le\pi/(8\theta)$。又
$$
 \ln\cot(\eta-3\theta)=2\operatorname{artanh}(\tan3\theta)
 \le\tan6\theta\le6\theta/(1-18\theta^2)<10\theta.
$$
因此 $3f'(\eta-3\theta)>0.06/\theta^2>\pi/(8\theta)$。这就证完下侧的递减性。下侧 $II$ 的第一角比 $I$ 大。上侧 $F_I$ 递增是显然的。

当 $z<\theta\le\arctan(1/3)$，有 $\arctan(1/7)\le x=\eta-2\theta<z$，故
$$
           F_{II}'=3 f'(3\theta-\eta)-2 f'(x)>3\cdot1.8-2\cdot2.4>0.
$$
从 $\arctan(1/3)$ 到 $\eta/2$，变量 $x$ 减到 0，$y=\eta/2-3x/2$，且 $x<y$、$y\ge\arctan(2/11)>x_0$。以下证明 $f(x)+f(y)$ 的内部驻点全是严格极大。

驻点须有 $f'(x)=\tfrac32 f'(y)$，所以 $x<x_0$。令 $\psi=(\ln f')'$。由[前篇单变量判别，第 4 节](../winding_caps/angle.md)，在 $x_1<x_0<y$ 且 $f'(x_1)=f'(y)$ 时有 $|\psi(x_1)|>\psi(y)$。上述驻点 $x<x_1$，而在小角支上
$$
         |\psi|/f'=v^2\tanh v-2v
$$
随 $v$ 严格增加，因为 $v\tanh v>2$。所以 $|\psi(x)|>\tfrac32\psi(y)$。二阶导数为 $f'(x)(\psi(x)+\tfrac32\psi(y))<0$。故只须比较两端，$II(C_1)$ 的成本为
$$
           1/\ln7+1/\ln(11/2)<1/\ln(1+\sqrt2)=f(\eta/2).
$$
再往右两角都递增。这证明了[外段剪枝](atoms.md)所用的全部单调性质。

## 2. 两个变换

写 $D_n=P_n+C_n$，设
$$
     D=\begin{pmatrix}2&-1\\1&-2\end{pmatrix},\qquad J=I_2+D .
$$
对向量直接验证
$$
 D P_n=D_n,\quad D C_{n+1}=E_n,\qquad
 J P_n=C_{n+1},\quad J C_n=2P_n .
$$
用第一轴方向角为 $z$ 的正交基写 $D$，矩阵为
$\left(\begin{smallmatrix}\sqrt3&-2\\0&-\sqrt3\end{smallmatrix}\right)$。因此对于有向偏差 $s=\tan(\theta-z)$，两变换分别给
$$
       s\longmapsto-\frac{s}{1-2s/\sqrt3},\qquad
       s\longmapsto-\frac{\rho s}{1-(\sqrt3-1)s}.                    \tag{1}
$$
$0.2679<\rho<0.268$。从 $\tan\theta(P_1)=1/4$、$\tan\theta(C_2)=3/11$ 可知，$P_n$ 的偏差正切绝对值小于 $0.017$，$C_{n+1}$ 的小于 $0.0045$，$n\ge1$。由 (1)，$D_n,E_n$ 的也均小于 $0.017$。以下偏差均指正角距。

**第一种比较。** $D$ 联系的一上一下两根，令上侧角距为 $u$、下侧为 $v$。由 (1)
$$
       0<u<v<0.017,\qquad
       \frac{\tan v}{\tan u}=1+\frac2{\sqrt3}\tan v,\qquad v<2u .
$$
下侧第一角为 $z-v$，另一侧为 $z+u$，故前者少付大于 $1.8v$。下侧第二角增加的成本为
$$
 f(3v)-f(3u)
   <\frac{\ln(\tan(3v)/\tan(3u))}{(\ln\cot(3v))^2}
   <\frac{5v}{2.9^2}.
$$
末步用 $x(\ln\tan x)'=2x/\sin2x<2$、$\ln(v/u)\le\ln(\tan v/\tan u)$、$\tan v<2v$ 及 $3v<0.051$。故记 $\mathsf c$ 为对应成本，有
$$
 \mathsf c(I(P_n))<\mathsf c(I(D_n)),\qquad
 \mathsf c(I(E_n))<\mathsf c(I(C_{n+1})).
$$
又 $E_n$ 比 $C_{n+1}$ 的角距大且小于两倍，所以 $II(C_{n+1})$ 的两角均比 $I(E_n)$ 小。

**第二种比较。** 依次取根对
$$
   (P_n,C_{n+1}),\quad (D_n,C_{n+1}),\quad(C_{n+1},P_{n+1}).
$$
记第一根、第二根到 $z$ 的角距为 $u,v$。均有 $u<0.017,\ v<0.28u$。确实，由 (1) 三种正切比依次不超过
$$
 \rho,\qquad \rho(1+2\cdot0.017/\sqrt3),\qquad
 \rho/(1-(\sqrt3-1)\cdot0.0045).
$$
从正切比变成角距比，至多乘 $1/(1-0.017^2/2)$。

三对的第一根依次取 $I(P_n),II(D_n),II(C_{n+1})$。换成第二根的 $I$，第二角一项节省至少
$$
 f(3u)-f(3v)\ \ge
 \frac{c}{T(T+c)}>5.6u,\qquad c=\ln(25/7),\quad T=\ln(1/(3u)).
$$
因为 $\tan(3v)/\tan(3u)\le v/u$，且 $\ln\cot(3u)\le T$。最后一式只需验 $u=0.017$，因 $uT(T+c)$ 在该段递增。所选的第一角都在 $[z-0.034,\arctan(3/11)]$ 内，所需增加的成本至多 $2.4(2+0.28)u<5.6u$。故新对严格更省。

## 3. 排除两种 $D_n$ 项，接回低系数

$I(D_n)$ 已由 $I(P_n)$ 严格支配。两根异奇偶，$D_n$ 的两个坐标都更大。$II(D_n)$ 的成本则高于 $I(C_{n+1})$。给定 $P_n=(b,a),t=a/b$，$D_n=(2b-a,b-2a)$，$C_{n+1}=(3b-a,b-a)$。$X_b(D_n)>(2b-a)^2>3b$，且
$$
   Y_b(D_n)-Y_b(C_{n+1})
       = b^3(2-3t-18t^2+13t^3)>0
$$
由 $1/4\le t<0.27$ 即得。故最高分母、位长和、乘积三项同时改善或不增。综上每个 $n\ge1$ 都有严格成本顺序
$$
 I(P_n)\ >\ I(C_{n+1})\ >\ I(E_n)\ >\ II(C_{n+1})\ >\ I(P_{n+1}) .
$$

绝对系数不超过 2 的情况用[前篇定理 4、5](../winding_caps/pell.md)。为涵盖同时加位长和及乘积两种上限，也可直接看逐坐标支配。一个互补对由奇范数根 $P$ 和它的互补方向组成，取两角到 $\eta/2$ 的共同距离作为偏差。偏差不小于 $(2,1)$ 那一层时，互补成本由第一层最小，两分母也逐项容得下第一层选择。偏差严格更小时，两分母至少为下一层的 5 和 7，故可用主文第二对，成本低于互补成本的下界 $2f(\eta/2)$。

对 $2x\pm y=\eta$，基角 $x$ 可取互补对中的任一角，校正角 $y$ 不变。第一层的两种选择就是主文第二、三对。偏差严格更大时，前篇的两侧单调性给同侧第一层严格改善，基角分母至少为 3，校正分母大于 7，两方向都能容纳。偏差严格更小时，前篇的行列式比较给基角分母至少 5、校正分母至少 41。于是 $II(C_1)$ 在三个资源上均可用，并且严格便宜，因为全部系数 2 校正成本严格高于 $f(\eta/2)$。

主文前三项、$II(C_1)$ 及 $I(P_1)$ 的成本严格递减。所用有限根和常数均由[程序](verify.py)按定向对数界验证。结合[参数分类](atoms.md)即证主文选择律。
