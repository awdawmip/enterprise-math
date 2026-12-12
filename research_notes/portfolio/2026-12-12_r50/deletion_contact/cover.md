# 贯穿两边界的接触参数与连续延拓核验

沿用[条件代价](dual.md)。本证明包括[区间运算](interval.py)与[复核程序](verify.py)的有限检查。全部证书只用整数和分数。

## 1. 用三个方程处理五个约束

给 $0\le d\le1$，待求 $X=(r,k,h)$。两个条件分量取 $F_{rd},F_h$，分别以 0、1 编号。各自观察量记为 $(\theta_i,U_i,A_i,B_i)$。要求
$$
49/100<r<21/25,\quad -1/100<k<41/50,\quad k<r,\quad rd<h<1 .
$$
第一份分量正值段恰为 $0\le t<d$。置
$$
v=1/6,\qquad m=1-2\theta_0>v,\qquad
w=v/(m^2+v),\qquad s=(1+v/m)/2.
$$
以 $w,1-w$ 混合两分量，记三个观察量的平均为 $U,A,B$。求
$$
\mathcal F(X,d)=\left(\theta_1-s,\ A+5U/4-5/6,\ B-A-U+1/2\right)=0. \tag{2}
$$
第一式保证中心化面积 $x$ 在 $-m,v/m$ 两点上均值为零、二阶矩为 $v$。记 $e=5-12U$，后两式给 $A=(15+5e)/48,\ B=(11+e)/48$。故[六词反演](../deletion_face/conditional.md)给出完整表 $\mu_e$。

**延拓结论。** 整个 $d\in[0,1]$ 上有一条连续解，满足上述严格不等式。在 $d=1$ 取 $(1/2,0,11/12)$，在 $d=0$ 满足 $h<r,\ k>0,\ 0<e<2/5$。解的局部唯一性在下述逐段盒内成立。

## 2. 积分与偏导

分量 $F_H$ 在 $0\le t\le b=\min(1,H/r)$ 上写为
$$
F_H(t)=a+c f_z(t/b),\qquad
a=\max(0,(H-r)/(1-k)),\quad c=H-a,\quad z=kb,\quad
f_z(u)=\frac{1-u}{1-zu}.
$$
其余为零，$b=0$ 时各积分取零。令 $I=\int f_z,\ J=\int f_z^2=2\int u f_z,\ K=\int u f_z^2$ 为单位区间积分，恒等式由下文级数核对。于是
$$
\begin{aligned}
\theta&=b(a+cI), & U&=b^2(a+cJ),\\
A&=b(a^2+2acI+c^2J), & B&=b^2(a^2+2acJ+2c^2K).
\end{aligned}
$$
自由区间内 $\mathrm d F=(\mathrm d H-t\,\mathrm dr+t F\,\mathrm dk)/(1-kt)$。右端移动时 $F$ 在该端为零，一阶边界项消失。即使 $H=r$，两侧一阶导仍连续。令 $W_{ij}=\int_0^b t^i F^j/(1-kt)\,dt$，对 $(r,k,H)$ 的偏导依次为
$$
\begin{aligned}
\partial\theta&=(-W_{10},W_{11},W_{00}),&
\partial U&=(-2W_{20},2W_{21},2W_{10}),\\
\partial A&=(-2W_{11},2W_{12},2W_{01}),&
\partial B&=(-4W_{21},4W_{22},4W_{11}).
\end{aligned}
$$
再代入 $H=rd$ 或 $H=h$。按 $(1-kt)F=H-rt$ 还有
$$
\mathrm d A=2H\,\mathrm d\theta-r\,\mathrm d U+(k/2)\,\mathrm d B . \tag{3}
$$

定义 $L_{ij}=\int_0^1 u^i(1-u)^j/(1-zu)^{j+1}\,du$。代换 $u\mapsto f_z(u)$ 给 $L_{ij}=L_{ji}$。故
$$
W_{ij}=b^{i+1}\sum_{\ell=0}^j\binom j\ell a^{j-\ell}c^\ell L_{i\ell}.
$$

## 3. 外舍入

$I,J,K,L_{ij}$ 都关于 $z$ 单调递增，区间取两端即可。$|z|\le41/50$，允许端点额外向上舍入一个 $2^{-144}$ 格。下表给 $z^\ell$ 的系数，记 $j=\ell+1$。

| 积分 | 系数 |
|---|---|
| $I$ | $1/[j(j+1)]$ |
| $J$ | $2/[(j+1)(j+2)]$ |
| $K$ | $2j/[(j+1)(j+2)(j+3)]$ |
| $L_{00},L_{10},L_{20}$ | $1/j,\ 1/(j+1),\ 1/(j+2)$ |
| $L_{11},L_{12},L_{22}$ | $j/[(j+1)(j+2)],\ j/[(j+2)(j+3)],\ j(j+1)/[(j+2)(j+3)(j+4)]$ |

几何级数和 $\int_0^1u^i(1-u)^jdu=i!j!/(i+j+1)!$ 给出这些系数。程序取 $S_0=2^{144}$，选 $N\le512$ 使 $|z|^N\le1/S_0$，各系数绝对值至多 1。Horner 递推保留前 $N$ 项，系数量化及乘积下取整每步合计误差至多 $2/S_0$。连同尾项，总绝对误差至多 $3/(S_0(1-|z|))<17/S_0$，负 $z$ 也成立。

$z\ge1/8$ 时只先求 $L_{00}$，其余用恒等式作区间四则运算，
$$
\begin{aligned}
L_{10}&=(L_{00}-1)/z,&L_{20}&=(L_{10}-1/2)/z,\\
I&=L_{00}-L_{10},&J&=2(L_{10}-L_{20}),\\
K&=(3J/2-I)/z,&L_{11}&=(L_{10}-I)/z,\\
L_{12}&=(L_{11}-J/2)/z,&L_{22}&=(L_{12}-K)/z.
\end{aligned}
$$
每个等式都可逐项对表。程序在除法前核对分母下界正，后续区间运算都在 $1/S_0$ 网格上向外取整。

## 4. 逐段压缩自映射

对每段 $d_0\le d\le d_1$ 记长度为 $\ell$。左右近似解为 $x_0,x_1$，其线性插值为 $c(d)$。对每个 $d$ 取闭盒 $\|X-c(d)\|_\infty\le\rho=\ell/2$。用较大盒覆盖所有这些小盒，即各坐标取两端范围再向外扩 $\rho$。逐段核验大盒中的参数范围和 $m>v$。

用左端导数区间中点矩阵的近似逆取三阶有理矩阵 $P$。迭代求出的近似根和近似逆只用于选择盒和压缩映射。令 $Z=P[\mathcal F_X,\mathcal F_d]$，在大盒及整段 $d$ 上求 $Z$ 的区间。`interval.py` 的 `jacobian` 用 (3) 合并部分系数。若 $P$ 的一行为 $(\alpha,\beta,\gamma)$，令 $R=\beta-\gamma,\ V=5\beta/4-\gamma$，记 $\overline{\mathrm d U}=w\,\mathrm d U_0+(1-w)\,\mathrm d U_1$，$B$ 同理。该行乘 $\mathrm d\mathcal F$ 为
$$
\begin{aligned}
&\alpha(\mathrm d\theta_1-\mathrm ds)
 +2R\{wrd\,\mathrm d\theta_0+(1-w)h\,\mathrm d\theta_1\}\\
&+(V-rR)\overline{\mathrm d U}
 +(\gamma+kR/2)\overline{\mathrm d B}\\
&+\{R(A_0-A_1)+V(U_0-U_1)+\gamma(B_0-B_1)\}\,\mathrm dw ,
\end{aligned}
$$
其中 $\mathrm ds=v\,\mathrm d\theta_0/m^2,\ \mathrm dw=4vm\,\mathrm d\theta_0/(m^2+v)^2$。

记 $\Delta$ 为前三坐标 $x_1-x_0$、末坐标 $\ell$ 的列。用区间绝对值上界计算
$$
\lambda_i=\sum_{j=1}^3|\delta_{ij}-Z_{ij}|,\qquad
b_i=\max_{a=0,1}|(P\mathcal F(x_a,d_a))_i|+\tfrac12|(Z\Delta)_i|.
$$
沿中心线从较近的端点走不超过半段，得到 $|(P\mathcal F(c(d),d))_i|\le b_i$。逐段验证
$$
\max_i\lambda_i<1,\qquad
\max_i (b_i+\lambda_i\rho)/\rho<1 . \tag{4}
$$
故 $X\mapsto X-P\mathcal F(X,d)$ 在对应闭盒内为压缩自映射。第一式说明 $P\mathcal F_X$ 可逆，故 $P$ 可逆。唯一不动点即方程组的解。解随 $d$ 连续，由闭盒的有界性和极限点唯一性即得。公共端点处相邻两段的盒同心，较小盒内解也是较大盒内解，因而可以连续接合。

实际[复算](result.json)如下。两列上界单位为 $10^{-6}$，节点分母为 8192。

| 起止分子 | 步长分子 | 段数 | 最大压缩常数 | 最大像半径与盒半径之比 |
|---|---:|---:|---:|---:|
| 0 到 2048 | 4 | 512 | 376877 | 427798 |
| 2048 到 3072 | 2 | 512 | 434857 | 584820 |
| 3072 到 6656 | 1 | 3584 | 354862 | 722040 |
| 6656 到 8192 | 2 | 768 | 452650 | 807160 |

首盒检验 $d=0$ 时 $h<r,\ k>0,\ 0<e<2/5$。末盒在 $d=1$ 含精确解 $(1/2,0,11/12)$。此时 $\theta_0=1/4,\theta_1=2/3,w=2/5$，两分量均为斜率 $-1/2$ 的仿射函数，故 $e=0$。延拓结论得证。

## 5. 指定有理输入

[主证明](README.md)证明 $e$ 沿分支严格递减。`verify.py` 对 $e=1/336,1/10$ 各二分 $d$ 共 96 次。每个比较点用 (4) 的局部形式，在原已证盒内验证半径 $2^{-114}$ 的小盒。最终 $d$ 夹区间整体落在同一段，用半径 $2^{-93}$ 的固定小盒覆盖，中心残量另加 $|P\mathcal F_d|$ 乘 $d$ 的最大偏移。过程核对小盒包含于原插值盒，保证解仍在已证分支。面积区间在中点用[有限根函数](../deletion/verify.py)取值，凭中心化字符导数模至多一外扩相应误差，最后按权重作区间混合并向外取整。
