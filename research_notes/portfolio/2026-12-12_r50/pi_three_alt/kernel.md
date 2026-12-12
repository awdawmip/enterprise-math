# 公共核的一次收缩

沿用[转移](transfer.md)的 $\mathcal T,\Phi,x_r,c_j,\mathcal K$。以下全部估计针对系数。

**引理。** 有 $\mathcal T\mathcal K\subseteq 3^6\mathcal K$。

取 $f\in\mathcal K$，将 $\Phi$ 暂移出，
$$
 u(X,Y)=\Phi(X,Y)^{-1}\mathcal T f(X,Y)
       =\sum_{k\ge0}\sum_{j=0}^{k} u_{kj}(2X)^{k-j}Y^j .
$$
内和由先平移 $Y\mapsto Y+i$ 再代入 $3X,3Y$ 得到。每个 $c_i(3X,3Y)$ 的总次数 $k$ 系数也被 $3^k$ 整除。2 为单位，所以 $\nu(u_{kj})\ge k$。另一方面，$\mathcal T f\in\mathcal K$，将 $\Phi$ 移到泛函的权上再用[整块式 (5)](transfer.md)，得精确条件
$$
 \sum_{\ell=0}^r c_{3\ell}(3x_r)\,u(x_r,\ell)=0\qquad(r\ge0).
\tag{9}
$$
以下仅取 $0\le r\le24$。每行的权先乘所有分母的最小公倍数，再除去所得整数的正最大公因数，记为 $a_{r\ell}$。这两步只整行伸缩，且之后全行都是整数。

## 1. 矩阵与整数证书

对列 $(k,j)$ 按 $k=0,\ldots,11$，再按 $j=0,\ldots,k$ 排列，共 78 列。定义 $25\times78$ 整数矩阵
$$
 A_{r,(k,j)}=
 3^{\max(0,k-6)}(2r+1)^{k-j}\sum_{\ell=0}^r a_{r\ell}\ell^j .
$$
记其前 21 列（$k\le5$）为 $A_0$，其余为 $A_1$。给定[整数矩阵 $B$](witness.json)，尺寸 $21\times25$，可逐项验得
$$
 BA_0\equiv3^6 I_{21}\pmod{3^7},\qquad
 BA_1\equiv0\pmod{3^6}.
\tag{10}
$$
[程序](verify.py)中的 `check_kernel` 直接按整数内积核验这两式。生成 $B$ 时，从 $A$ 取编号 $0,\ldots,22,24,25$ 的列（首列编号 0），先把逐个元素取模 $3^7$ 的最小非负代表，再取有理逆矩阵。乘 $3^6$ 后的前 21 行是 3 整的，将它们约化模 $3^7$ 就得到附件。证明只需 (10)。

为使短积可单独复算，取 $m=3r+1,\ a=2m+1$。从 $t_0=1$ 出发计算
$$
 \frac{t_{j+1}}{t_j}
 =\frac{(2j+1-a)^2(2j+1+a)^3(2j+1+3a)^2}
 {16(j+1)^2(2j+2+a)^3(j+1+a)^2}\qquad(0\le j<m).
$$
由[权的定义](transfer.md)，$t_{3\ell}=c_{3\ell}(3x_r)$。

## 2. 截断高次项

若 $\nu(u)=e<6$，令
$$
 v_{kj}=\frac{u_{kj}}{3^{e+\max(0,k-6)}} .
$$
所有 $v_{kj}$ 都整，且 $k\ge6$ 时都被 3 整除。$k\le5$ 中至少有一个单位，因为更高次数的原系数赋值大于 $e$。令 $v_0,v_1$ 分别为与 $A_0,A_1$ 对应的坐标。将 (9) 整行伸缩后除去 $3^e$。因略去的 $k\ge12$ 项在每个整数点的赋值至少 $12-e\ge7$，得到
$$
 A_0 v_0+A_1 v_1\equiv0\bmod3^7.
$$
左乘 $B$，用 (10) 及 $3\mid v_1$，得 $3^6v_0\equiv0\bmod3^7$，矛盾。因此 $u\in3^6\mathscr A$。将单位 $\Phi$ 乘回，且每个 $\Lambda_r$ 的值恰为零，故 $\mathcal T f/3^6\in\mathcal K$。引理得证。
