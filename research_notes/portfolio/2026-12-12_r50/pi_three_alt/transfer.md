# 把 $1/64$ 放进权中

以下 $\nu=v_3$，对限制幂级数取所有系数的最低赋值。写 $\mathscr A=\mathbf Z_3\langle X,Y\rangle$，$\mathscr B=\mathbf Z_3\langle Y\rangle$，$z=1/64\in 1+9\mathbf Z_3$。因 $\nu(\log z)=2$，$z^Y=\exp(Y\log z)\in1+9\mathscr B$，其 $Y^j$ 系数赋值至少 $2j-\nu(j!)\ge3j/2$。

取两个带重数的表
$$
 \lambda=(-1,-1,1,1,1,3,3),\qquad
 \mu=(0,0,1,1,1,2,2).
$$
令
$$
 \begin{aligned}
 c_n(X,Y)&=\prod_{i=1}^7
     \frac{(1/2+\lambda_i X+Y)_n}{(1+\mu_iX+Y)_n},\qquad
 c_n(X)=c_n(X,0),\\
 w^\circ(X,Y)&=z^Y\left[w_0(X+Y)-16X^2(6X+6Y+1)\right].
 \end{aligned}
$$
于是 $c_n(0)=c_n$，$\sum_{j<N}c_j w^\circ(0,j)=W_N$，定义见[主文](README.md)。换权没有改变任何一项。

## 1. 单位对数的离散原函数

记 $l(t)=\log(t^2)/2$（$t\in\mathbf Z_3^\times$），其余处为零。取 $J$ 满足
$$
 J(0)=0,\qquad J(t)-J(t-1)=l(t).
$$
对 $c=0,1,2$，$J(c+3y)$ 是 $3\mathbf Z_3\langle y\rangle$ 中的限制幂级数。具体地，把从 1 到 $c+3y$ 的和分为 $y$ 个整块及末尾 $c$ 项，先在非负整数 $y$ 上取值。在 $l(i+3u)$（$i=1,2$）中，常数项被 3 整除，$u^j$（$j\ge1$）的系数赋值至少 $j-\nu(j)$。将 $u^j$ 换成 $\sum_{u<y} u^j$ 的多项式时，至多损失 $\lfloor\log_3(j+1)\rfloor$ 位，因为这是 $d!\binom y{d+1}$（$0\le d\le j$）的整线性组合。对 $j\ge1$，
$$
 j-\nu(j)-\lfloor\log_3(j+1)\rfloor\ge1
$$
且趋于无穷。低次 $1,2,3$ 直接代入，$j\ge4$ 用 $2\lfloor\log_3(j+1)\rfloor\le j-1$。于是插值成立，整平移后适用于任意 $c\in\mathbf Z_3$。由稠密性得差分等式。连续周期一函数恒为常数，故解唯一。由 $l$ 偶得
$$
 J(-1-x)=-J(x),\qquad J(-1/2)=0,\qquad
 J(-x)=-J(x)\quad(x\in3\mathbf Z_3).
\tag{3}
$$

## 2. 三项分块

定义 $\Phi\in1+3\mathscr A$ 如下，
$$
 \begin{aligned}
 \log\Phi(X,Y)={}&\sum_{i=1}^7
   [J(-1/2+3\lambda_i X+3Y)-J(-1/2+3\lambda_i X)]\\
 &-\sum_{i=1}^7[J(3\mu_i X+3Y)-J(3\mu_i X)] .
 \end{aligned}
\tag{4}
$$
上式右侧系数均被 3 整除，可以取指数。对 $n\ge0$，
$$
 c_{3n}(3X)=c_n(X)\Phi(X,n).
\tag{5}
$$
事实上，在三项一块的乘积中，每个上参中间一项为 $3(1/2+\lambda_i X+j)$，每个下参末项为 $3(1+\mu_i X+j)$。抽走这些因子，所有显式的 3 消去，留下 $c_n(X)$。每组剩余常数模 3 都遍历 1、2，完整单位积比模 3 为 1，其对数为 (4)。这是分式恒等式，允许在分子有零因子时用未约去的乘积来读。

写 $x_r=r+1/2$，
$$
 \begin{aligned}
 \Lambda_r(f)&=\sum_{j=0}^r c_j(x_r) f(x_r,j),\qquad
 \mathcal K=\bigcap_{r\ge0}\ker\Lambda_r\quad\text{于 }\mathscr A,\\
 \mathcal T f&=\Phi(X,Y)\sum_{i=0}^2 c_i(3X,3Y) f(3X,3Y+i).
 \end{aligned}
$$
$\Lambda_r$ 取精确的 $\mathbf Q_3$ 值。$c_i(3X,3Y)$ 在所用的 $0\le i\le2$ 上分母常数都是单位。由 $3x_r=x_{3r+1}$ 和 (5)，
$$
 \Lambda_r(\mathcal T f)=\Lambda_{3r+1}(f).
\tag{6}
$$
最后一块中下标 $3r+2$ 处的 $(1/2-x_{3r+1})_{3r+2}$ 为零，分母各因子都非零，故该项可去。尤其 $\mathcal T$ 保持 $\mathcal K$。

## 3. 原差确在公共核内

[七参数 WZ 终止式 (3)](../pi_seven/wz.md) 给出
$$
 S_r:=\Lambda_r(w^\circ)=
 32(2r+1)^5\frac{(2r)!^5}{(r!)^4(3r+1)!^2}.
$$
令 $D(m)=\prod_{1\le j\le m,\ 3\nmid j}j$。用 $(3k+t)!=3^k k! D(3k+t)$（$0\le t<3$）逐组抽走 3 的倍数，
$$
 S_{3r+1}=3^3 S_r\,
      \frac{D(6r+2)^5}{D(3r+1)^4 D(9r+4)^2}.
$$
这里总次数为 $5+5(2r)-4r-2(3r+1)=3$。分母模 3 为 1，$D(6r+2)$ 中有 $2r+1$ 个同余于 2 的因子，故完整比值模 3 为 $-1$。取
$$
 G(X)=\exp\!\big[5J(6X-1)-4J(3X-1/2)-2J(9X-1/2)\big].
$$
由 (3) 得 $G(0)=1$，且 $G\in1+3\mathbf Z_3\langle X\rangle$。在 $X=x_r$ 处指数取上述单位比的对数，所以
$$
 S_{3r+1}=-27 G(x_r) S_r,\qquad
 \boxed{f_*:=\mathcal T w^\circ+27G(X)w^\circ\in\mathcal K.}
\tag{7}
$$

在 $X=0$ 限制 $\mathcal T$ 得一变量算子 $T$，置 $w^\circ_0(Y)=z^Y w_0(Y)$。由 (7) 有
$$
 g(Y)=f_*(0,Y)=T w^\circ_0+27 w^\circ_0,\qquad
 \sum_{j<M} c_j g(j)=W_{3M}+27W_M.
\tag{8}
$$
最后一个等号只需用 (5) 分块。下两篇用 (7) 确定此 $g$ 在一变量差分算子的像中。
