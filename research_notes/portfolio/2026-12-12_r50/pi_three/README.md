# 七阶三进同余的短证与含参转移

取 $p=3$。沿用[七个半参数](../pi_seven/wz.md)的 $b_n(X),w(X,Y)$，写
$$
 W_N(X)=\sum_{n<N} b_n(X)w(X,n),\qquad
 W_N=W_N(0)=\sum_{n<N}\frac{\binom{2n}n^7}{2^{20n}}(168n^3+76n^2+14n+1).
$$
**结论。** 对一切正整数 $a,N$，
$$
 \boxed{W_{3^aN}+27W_{3^{a-1}N}\in3^{7a}\mathbf Z_3.} \tag{1}
$$
与[所有 $p\ge5$ 的证明](../pi_seven/powers.md)合并，得到所有奇素数、所有幂次及全部整倍截断的秩七同余，特别包含 [Zudilin (31)](https://arxiv.org/pdf/0805.2788) 的单层问题。

本文证明较强的**两变量系数同余**。证明使用 63 个终止泛函，不计算商空间特征值。关键是认出模三时最多还剩的三个低次方向，并验证它们均来自一个相邻差分。

## 1　整块转移和单位

置 $R=\mathbf Z_3\langle X,Y\rangle$，即系数随总次数趋于零的整幂级数，$\nu$ 表示系数的最低三进赋值。令
$$
 z=1/64,\quad \lambda=(-1,-1,1,1,1,3,3),\quad \mu=(0,0,1,1,1,2,2),
$$
$$
 A(X,Y)=z\prod_{i=1}^7(Y+1/2+\lambda_i X),\qquad
 B(X,Y)=\prod_{i=1}^7(Y+\mu_i X),\qquad
 b_n(X,Y)=\prod_{j=0}^{n-1}\frac{A(X,Y+j)}{B(X,Y+1+j)}.
$$
于是 $b_n(X)=b_n(X,0)$。先把一般 $n$ 的等式视为有理函数恒等式。定义
$$
 Q_f=\sum_{i=0}^2 b_i(3X,3Y)f(3X,3Y+i).
$$
这些短积的分母常数项都是单位。对所有 $f\in R$，
$$
 Q_f\in R,\qquad \nu([Q_f]_j)\ge j\qquad(j\ge0), \tag{2}
$$
其中下标 $j$ 取总次数恰为 $j$ 的齐次部分。先在 $f$ 为多项式时展开，再按连续性通过极限即可。

使用[单位对数原函数](../jt2_gamma/limit.md)第 1 节的构造。这里只需 $J(n)=\sum_{1\le i\le n,\,3\nmid i}\log_3 i$ 的三进连续延拓，不用该文关于 $p>3$ 的逆平方和估计。$\log_3$ 杀去单位的符号。写
$$
 J_0(t)=J(3t),\quad J_h(t)=J(-1/2+3t),\qquad
 P_\ell(t)=\sum_{0\le k<t}k^\ell
$$
（最后一式用求和多项式）。按长三的块分组，有
$$
\begin{aligned}
 J_0(t)&=\tfrac12 t\log_3 4+
 \sum_{\ell\ge1}\frac{(-1)^{\ell+1}3^\ell(1+2^{-\ell})}{\ell} P_\ell(t),\\
 J_h(t)&=J_0(t-1/2)+\log_3(1+3(t-1/2)).
\end{aligned} \tag{3}
$$
由[求和多项式界](../pi_power/block.md)第 2 节，首式第 $\ell$ 项的赋值至少为
$\ell-v_3(\ell)-\lfloor\log_3(\ell+1)\rfloor$。它总是至少为一且趋于无穷，故两式都在 $3\mathbf Z_3\langle t\rangle$ 中。反射 $J(-1-x)=-J(x)$ 来自差分方程及 $J(0)=J(-1)=0$，又 $J(3t-1)=J(3t)$。所以两支均为奇函数。

取 $\Phi,G$ 为下列对数的指数，$C=\Phi/G$，
$$
\begin{aligned}
 \log\Phi={}&2Y\log_3 z+
 \sum_{i=1}^7\big[J_h(Y+\lambda_i X)-J_h(\lambda_i X)
          -J_0(Y+\mu_i X)+J_0(\mu_i X)\big],\\
 \log G={}&5J_0(2X)-4J_h(X)-2J_h(3X).
\end{aligned} \tag{4}
$$
三者均在 $1+3R$ 中，$\Phi(X,0)=G(0)=1$。逐块抽出每行积中唯一的三倍因子，其余部分的单位比模三等于一，对数由 (4) 插值，故
$$
 b_{3q}(3X)=b_q(X)\Phi(X,q),\qquad
 b_3(3X,3Y)=\frac{A(X,Y)}{B(X,Y+1)}
                   \frac{\Phi(X,Y+1)}{\Phi(X,Y)}. \tag{5}
$$
第二式也可直接对 (4) 作 $Y$ 方向差分。这里 $z\equiv1\bmod3$，不丢失符号。

写 $x_m=m+1/2$，$\Lambda_m(f)=\sum_{q=0}^m b_q(x_m)f(x_m,q)$，
$K=\bigcap_{m\ge0}\ker\Lambda_m\subset R$，$\mathcal L f=C Q_f$。
$\Lambda_m$ 取值于 $\mathbf Q_3$，故只要除后仍在 $R$ 中，除去公共三因子就保持 $K$。由 $3x_m=x_{3m+1}$，分块末项恰好终止，得
$$
 \Lambda_m(\mathcal L f)=\Lambda_{3m+1}(f)/G(x_m).
$$
由[有限求和](../pi_seven/wz.md)的式 (3)，置 $U(n)=\prod_{1\le j\le n,\,3\nmid j}j$，得到
$$
 \frac{\Lambda_{3m+1}(w)}{\Lambda_m(w)}=
 27\frac{U(6m+2)^5}{U(3m+1)^4 U(9m+4)^2}=-27G(x_m).
$$
最后一步使用 (4) 并计入单位比的负号，因分子恰有奇数个完整单位块而分母是平方。因此
$$
 \mathcal L K\subset K,\qquad g=\mathcal Lw+27w\in K. \tag{6}
$$

## 2　低次方向的精确描述

定义 $\mathcal D h=A(X,Y)h(X,Y+1)-B(X,Y)h(X,Y)$。相邻项相消，给出
$$
 \sum_{q=0}^{N-1}b_q(X)(\mathcal D h)(X,q)
  =B(X,N)b_N(X)h(X,N).
$$
因 $b_{m+1}(x_m)=0$，$\mathcal D R\subset K$。在长度三的短和上同样相消，并用 (5) 及 $B$ 的七次齐次性，得到
$$
 \mathcal L\mathcal D h=3^7\mathcal D\big(C(X,Y)h(3X,3Y)\big). \tag{7}
$$

**引理。** 对 $K$ 的元素逐系数模三约化，若总次数至多 $5,6,7$，相应的像空间依次为
$$
 0,\qquad\langle\mathcal D1\rangle,\qquad
 \langle\mathcal D1,\mathcal D X,\mathcal D Y\rangle
 \quad\text{（模三）}.\tag{8}
$$

**上界。** 取 $m=0,\ldots,62$。先对每行 $\Lambda_m$ 的权向量按行清分母并除以最大公因数。将这些泛函作用于下降阶乘基
$$
 (X-1/2)^{\underline i}Y^{\underline j},\qquad
 0\le i,j<63,\qquad t^{\underline i}=\prod_{k=0}^{i-1}(t-k).
$$
共 $3969$ 列，按总次数再按 $i$ 递增，从零起编号。其他下降阶乘基元在所取节点处全为零。基变换按次数三角且双向整，因此一行有理组合只要在全部 $3969$ 列上取三进整值，就将全部多项式乃至 $R$ 映入 $\mathbf Z_3$。这里用到每个组合都是有限个连续泛函之和。

按行顺序，依次减掉已保存行的整数倍，使已保存的主元列模三为零。若所有列都被三整除，就整行除三后再次消元。否则取最左侧模三非零的坐标为主元，乘一或二使它模三等于一，保存这一行。整个过程只使用在 $R$ 上取整值的泛函，且均在 $K$ 上为零。所得各行在按保存顺序排列的主元子矩阵上模三为上三角且对角元均为一。

[整数证书](low.py)给出[逐行结果](low.json)，前 36 列中只有
$$
 26\ (5,1),\quad 33\ (5,2),\quad 34\ (6,1)
$$
未成为主元，括号内是 $(i,j)$。故前 $21,28,36$ 列的秩至少是 $21,27,33$，对应约化像的维数至多为 $0,1,3$。这一步不能只保存低次列再除三。

**下界。** 模三时 $\lambda,\mu$ 相同到重排，因此 $A\equiv B(X,Y-1)$，$\mathcal D1$ 总次数恰为六，最高齐次部分为 $-\partial_Y B$。$X^5Y$ 的系数为一，常数项为负一。$\mathcal D X=X\mathcal D1$ 和 $\mathcal D Y=Y\mathcal D1+A$ 的七次部分在 $X^6Y,X^5Y^2$ 两列的系数分别为 $(1,0),(0,-1)$。故上界都达到，(8) 得证。

## 3　保留可迭代的整除性

定义 $K_{\le7}=\{f\in K:\deg(f\bmod3)\le7\}$，零多项式也包括在内。先证
$$
 \mathcal L K\subset 3^6 K,\qquad
 \mathcal L K_{\le7}\subset 3^7 K_{\le7}. \tag{9}
$$
若 $f\in K$ 且 $d=\nu(\mathcal Lf)<6$，则 $\mathcal Lf/3^d\in K$。因 $C\equiv1\bmod3$，其模三约化等于 $Q_f/3^d$ 的约化。由 (2) 次数至多 $d$，与 (8) 矛盾，得第一式。

对 $f\in K_{\le7}$，由 (8) 可写 $f=\mathcal D h+3u$，其中 $h$ 为整系数仿射式而 $u\in K$。将 (7) 和刚证的第一式用于两项，得 $\mathcal L f\in3^7 K$。由 (2)，除以 $3^7$ 后的模三次数至多七，故第二式成立。事实上该次数至多六，因为 (7) 除后模三只留下 $h(0,0)\mathcal D1$，余项使用第一式和 (2)。

## 4　第一次转移

处理 (6) 的 $g$。需要的单位计算很小。按 (3)，模 $3^5=243$ 只保留 $\ell\le8$ 即足够，因 $\ell\ge9$ 时 $\ell-2\lfloor\log_3(\ell+1)\rfloor\ge5$。两支为
$$
 J_0(t)\equiv90t+15t^3+162t^5,\qquad
 J_h(t)\equiv237t+105t^3+162t^5\pmod{243}.
$$
代入 (4)，令 $u=X+Y$，得到
$$
 \log C^{-1}\equiv231u+99(X^3+Y^3)+54XYu\pmod{243}.
$$
取指数至第八次，因 $k-v_3(k!)\ge(k+1)/2$，更高项皆可略。直接乘 $w$ 给出
$$
 \boxed{\deg(C^{-1}w\bmod243)\le3.} \tag{10}
$$
[程序](low.py)逐项给出 (10) 的十个系数。对数按模 $243$ 算出的误差在取指数后仍被 $243$ 整除，因为 $\exp(H)-1\in243R$ 对 $H\in243R$ 成立。

由 (2)、(10)，
$$
 C^{-1}g=Q_w+27C^{-1}w
$$
模 $3^7$ 次数至多六，模 $3^8$ 次数至多七。若 $\nu(g)\le6$，则 $g/3^{\nu(g)}\bmod3$ 属于 (8) 的第二个空间，且非零。这迫使其常数项非零。可是
$$
 g(0,0)=W_3+27=\frac{240793417359}{8589934592}\equiv3^9\bmod3^{10}.
$$
故 $\nu(g)\ge7$。再用模 $3^8$ 的次数界，$g/3^7\in K_{\le7}$。由 (9) 递推，对每个 $a\ge1$ 均有
$$
 \boxed{\mathcal L^a w+27\mathcal L^{a-1}w\in 3^{7a} K_{\le7}.} \tag{11}
$$

## 5　回到截断

写 $M_{X,N}(f)=\sum_{n<N} b_n(X)f(X,n)$。由 (5)，
$$
 M_{X,N}(\mathcal L f)=M_{3X,3N}(f)/G(X).
$$
对 (11) 分块，存在 $f_a\in K_{\le7}$，对一切 $N\ge1$ 同时有
$$
 \frac{W_{3^aN}(3^aX)}{\prod_{j=0}^{a-1}G(3^jX)}+
 \frac{27 W_{3^{a-1}N}(3^{a-1}X)}{\prod_{j=0}^{a-2}G(3^jX)}
    =3^{7a} M_{X,N}(f_a).
$$
此处空积为一。分母可能为零的含参式先通分理解。若 $X=0$，每个 $b_n(0)$ 都是三进整数且 $G(0)=1$，得 (1)。没有假定所有 $b_n(X)$ 在整圆盘上一致取整值。

## 复算

Python 3.10 以上版本，保留断言，在本目录运行

```sh
python3 -BI low.py | cmp low.json -
```

程序直接调用[秩七的行生成器](../pi_seven/powers.py)，保留全部低次之外的列，精确有理计算与逐行整数除三互相独立。所有结论为 `EM-PI-POWER-SPECTRAL-SELECTOR` 线的知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究。未作独立审查或正式准入，不主张文献优先权。
