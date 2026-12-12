# 模二次幂时的 Legendre 递推

本页沿用[主文](README.md)记号。先建立有理函数恒等式，最后才对 $Y+p$ 选定 Laurent 展开。

## 1. 两个整数参数

置
$$
 a_{xj}=\frac{(-x)_j(x+1)_j}{(j!)^2},\qquad
 f_j(Y)=\frac{(1/2+Y)_j(j!)^2}
 {(1+Y)(1+Y)_j(1+Y/2)_j(3/2+Y/2)_j},
 \qquad g_j=(2j+1+Y)f_j .
$$
$g_j$ 仅在本页使用，$g_0=1$。取 $x=r-p/3$，则 $x=-1/3$ 或 $-2/3$。主文 (1) 等于
$$
 Y\sum_{j\ge0}a_{xj}\big[3g_j+(1+3Y)f_j\big].
$$
由[二位证明](digits.md)第 3 节，模 $p^2$ 可截在 $j\le R$。这些 $j$ 均小于 $p$，故 $a_{xj}$ 是 $x$ 的 $p$ 整系数多项式，且 $a_{xj}=a_{-1-x,j}$。在 $r$ 处展开到一阶，
$$
 a_{xj}\equiv(2a_{rj}+a_{r-p,j})/3
 =(2a_{rj}+a_{Rj})/3\pmod{p^2}.
$$
$f_j,g_j$ 在内层 Laurent 环中系数全整，因此可以逐项代入该同余。

对非负整数 $n$，定义
$$
 \langle f\rangle_n=\sum_{j=0}^n a_{nj} f_j,\qquad
 a_{nj}=(-1)^j\binom nj\binom{n+j}j .
$$
令
$$
 U_n=\langle g\rangle_n,\quad
 V_n=\langle f\rangle_n,\quad W'_n=(2n+1+Y)V_n,\quad
 Z_n=3U_n+(1+3Y)V_n .
$$
于是
$$
 T_3\equiv \tfrac13[Y^2]\big(2Z_r+Z_R\big)\pmod{p^2}.
\tag{13}
$$
$W'_n$ 与原始加权和 $W_n$ 分开记。

## 2. 两个状态的精确递推

从 $U_0=W'_0=1$ 出发，每步只用下式，
$$
\begin{aligned}
 q_n&=\frac{2n-1-Y}{2n-1+Y},&
 B_n&=\frac{2nY}{(2n+Y)(n+Y)},&
 C_n&=\frac{2Y^2}{(2n+Y)(n+Y)},\\
 Q_n&=q_n W'_{n-1},&
 t_n&=B_n(2U_{n-1}-Q_n)+C_n,\\
 U_n&=-U_{n-1}+t_n,&
 W'_n&=Q_n+t_n .
\end{aligned}
\tag{14}
$$
证明在 $\mathbb Q(Y)$ 内进行。写 $\Delta f_j=f_j-f_{j-1}$，约定 $j\Delta f_j$ 在零处为零。用[差分式 (14)](../jt2_harmonic/transform.md)，
$$
\begin{aligned}
 \langle j f\rangle_n+\langle j f\rangle_{n-1}
 &=n(\langle f\rangle_n-\langle f\rangle_{n-1}),\\
 \langle j\Delta g\rangle_n-\langle j\Delta g\rangle_{n-1}
 &=n(U_n+U_{n-1}).
\end{aligned}
$$
两式由
$a_{n-1,j}/a_{nj}=(n-j)/(n+j)$ 和
$j(a_{nj}-a_{n-1,j})=2(j-1-n)a_{n,j-1}$（$1\le j\le n$）立得。第一式给出
$U_n+U_{n-1}=W'_n-Q_n$。

另一方面，
$$
 \frac{g_j}{g_{j-1}}
 =\frac{j^2(2j-1+2Y)}{(j+Y)(j+Y/2)(2j-1+Y)}
$$
直接给出，对 $j\ge1$，
$$
 j\Delta g_j=Y j f_{j-1}-\tfrac32Y g_j-\frac{Y^2}{2j}g_j.
$$
取 $j f_{j-1}$ 和 $g_j/j$ 在零处为零，余下的常数差在相邻两行作差时消去。用上面两个系数关系，
$$
\begin{aligned}
 \langle j f_{j-1}\rangle_n-\langle j f_{j-1}\rangle_{n-1}
 &=2\langle(j-n) f_j\rangle_n=U_n-W'_n,\\
 n(\langle g_j/j\rangle_n-\langle g_j/j\rangle_{n-1})
 &=U_n+U_{n-1}-2 .
\end{aligned}
$$
从而
$$
 n(U_n+U_{n-1})=
 Y(U_n-W'_n)-\tfrac32 Y(U_n-U_{n-1})
 -\frac{Y^2}{2n}(U_n+U_{n-1}-2).
$$
令 $t_n=U_n+U_{n-1}$，代入 $W'_n=Q_n+t_n$ 即解得 (14)。

## 3. 中点的反射与精度

用列向量 $v_n=(U_n,W'_n)^{\mathsf T}$，记 $D_n=\operatorname{diag}(1,q_n)$，$J=\operatorname{diag}(1,-1)$。则 $v_n=M_n(Y)D_n v_{n-1}$，其中仿射映射
$$
 M_n(Y)v=
 \begin{pmatrix}-1+2B_n&-B_n\\2B_n&1-B_n\end{pmatrix}v
 + C_n\binom11
$$
满足
$$
 M_n(Y)^{-1}=J M_n(-Y)J .
$$
直接相乘可验，线性部分行列式为 $-(2n-Y)(n-Y)/((2n+Y)(n+Y))$。将 $n=p-i$ 倒走，在 $\mathbb F_p(Y)$ 中有
$M_{p-i}(Y)=J M_i(Y)^{-1}J$ 且 $D_{p-i}=D_{i+1}^{-1}$。因 $D_{h+1}=J$，从 $i=h$ 到 $i=r+1$ 逐步抵消得到
$$
 v_R=J D_{r+1}v_r\qquad\text{在 }\mathbb F_p(Y)\text{ 中}.
$$
在第二位，除了各普通步的参数修正，中点处还有
$$
 q_{h+1}=-1+\frac{2p}{p+Y}\equiv-1+\frac{2p}{Y}\pmod{p^2}.
$$
这是 (14) 在 $1\le n\le R$ 中唯一常数分母被 $p$ 整除的地方。只在 $n=r,R$ 两处还原 $V_n$，此时 $2n+1$ 均为单位。故中点前只需保留次数 $0,\ldots,3$，过中点后保留 $-1,\ldots,2$ 即可。[程序](verify.py)的 `legendre` 统一使用包含这五个次数的数组，越过中点后不再读取三次项。

单独按 $f_j$ 连乘也可算同一系数。$j=h$ 时分母首次含 $p+Y$，$j>h$ 时分子又含 $p+2Y$（将该半整数因子先乘 2）。这两类项均有 $p\mid a_{xj}$，因此抽出非常数项占优的因子后，模 $p^2$ 只需分别乘 $1/Y$ 和 $2$。其余部分在 $j=h$ 要保留到三次，其余各项只需到二次。这给出 `rising_laurent` 的另一条计算路径。两条路径均在 $O(p)$ 次模运算及单位求逆内完成。
