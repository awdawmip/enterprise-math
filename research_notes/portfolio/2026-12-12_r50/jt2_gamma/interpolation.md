# 两种权的有理插值和中心二项系数求和

保持 [双向差分](dual.md) 的 $a=1/3,\ b=2/3,\ C_k$。本篇的变量 $x$ 既可取整数，也可用于 $p$ 进连续函数。对符号 $\sigma\in\{+1,-1\}$ 置
$$
 \begin{array}{c|c|rr}
 \sigma & v_\sigma(x) &\lambda_{\sigma,a}&\lambda_{\sigma,b}\\ \hline
 +1&1&1&1\\
 -1&(2x+1)^{-1}&3&-3
 \end{array}
$$
令 $S_N(v)=\sum_{k<N}C_kv(k)$，并记
$$
 R_{N,j}=\frac{(N-1)!\,N!}{(N-1-j)!(N+j)!}
         =\prod_{l=1}^j\frac{N-l}{N+l},\qquad
 \mathcal B_{N,\sigma}(h)=\sum_{j=0}^{N-1}\sigma^j R_{N,j}h(j).
$$
下标 $N,j$ 的 $R_{N,j}$ 与 [双向差分](dual.md) 中的 $R_i(X)$ 用途不同。

## 1　精确插值公式

对任何整数 $N\ge1$，
$$
 \frac{S_N(v_\sigma)}{N C_N}
 =\mathcal B_{N,\sigma}
   \left(\sum_{\alpha=a,b}\frac{\lambda_{\sigma,\alpha}}{x+\alpha}\right).
 \tag{6}
$$
这是有理数等式。证明时引入变量 $u$，把 $C_k$ 替换为
$$
 c_k(u)=\frac1{(k!)^2}\prod_{i<k}(u+i(i+1)).
$$
$u=ab$ 时恢复原来的 $C_k$。和式是次数至多 $N-1$ 的多项式。取节点 $u_j=-j(j+1)$，$0\le j<N$。其生成多项式为
$$
 F_j(t)=\sum_{k=0}^j c_k(u_j)t^k
       =\frac1{j!}\left(\frac d{dt}\right)^j
                 [t^j(1-t)^j].
$$

由 Leibniz 公式 $F_j(1)=(-1)^j$。第二种权的节点值为
$$
 \frac12\int_0^1 F_j(t)t^{-1/2}dt
  =\frac{(1/2)_j}{2j!}\int_0^1 t^{-1/2}(1-t)^j dt
  =\frac1{2j+1}.
$$
分部积分时 $t=0$ 的端项至少有 $t^{1/2}$ 因子，$t=1$ 的端项也为零。

写 $D_N(u)=\prod_{i<N}(u-u_i)$。有
$$
 D_N(ab)=(N!)^2 C_N,\qquad
 D'_N(u_j)=(-1)^j\frac{(N-1-j)!(N+j)!}{2j+1}.
$$
所以 Lagrange 插值给出第一种权在 (6) 的分式为
$(2j+1)/((j+a)(j+b))$，第二种权为 $1/((j+a)(j+b))$，后一种保留 $(-1)^j$。按 $b-a=1/3$ 做部分分式即得 (6)。

## 2　连续函数的消失引理

固定 $p>3$，下文按 $N=p^d,\ d\to\infty$ 取极限。因为 $1\le l<N$ 时 $v_p(l)<d$，各 $R_{N,j}$ 都是 $p$ 单位。于是 $\mathcal B_{N,\sigma}$ 对一致范数的算子范数至多一，**不随项数增长**。

若连续函数 $h\colon\mathbf Z_p\to\mathbf Q_p$ 满足
$$
 h(-1-x)=-\sigma h(x),
 \tag{7}
$$
则
$$
 \mathcal B_{N,\sigma}(h)\longrightarrow0 .
 \tag{8}
$$
证明用到如下精确求和分部公式。对任一连续函数 $U$，置 $V(x)=xU(x)$，则
$$
 \mathcal B_{N,\sigma}(V(x)+\sigma V(x+1))
 =N U(0)-N\mathcal B_{N,\sigma}(U(x)-\sigma U(x+1)).
 \tag{9}
$$

将右边第二项移到左边，括号变为 $(N+x)U(x)-\sigma (N-x-1)U(x+1)$，由 $(N+j+1)R_{N,j+1}=(N-j-1)R_{N,j}$ 逐项相消。

先设 $h$ 是多项式。它可写成 $V(x)+\sigma V(x+1)$，其中 $V$ 是奇多项式。$\sigma=1$ 时，比较首项系数逐次求解得到唯一多项式。$\sigma=-1$ 时，差分对多项式满射，指定 $V(0)=0$ 后解唯一。由 (7)，$-V(-x)$ 在两种情形下均为同一方程的解，故 $V$ 为奇函数，$U=V/x$ 是偶多项式。用 (9) 及一致范数界就得 (8)。

一般情形用多项式一致逼近再按 (7) 对称化。为说明稠密性，先把连续函数一致逼近为模 $p^k$ 的局部常值函数，乘固定 $p$ 幂可令其整。对这种周期函数，平移记为 $E$，$(E-1)^{p^k}$ 作用后值被 $p$ 整除，因为 $E^{p^k}=1$。迭代可见 Newton 系数 $(E-1)^j h(0)$ 趋于零，故 Newton 展开在 $\mathbf Z_p$ 上一致收敛。它在非负整数上一致于原函数，因而处处一致。这完成 (8) 的证明。

**提取首项。** 若 $V$ 是奇函数且 $U=V/x$ 能在零点连续补为 $V'(0)$，则
$$
 \boxed{\lim_{d\to\infty}
 \frac{\mathcal B_{p^d,\sigma}(V(x)+\sigma V(x+1))}{p^d}
       = V'(0).}
 \tag{10}
$$
此处假定 $V$ 在 $\mathbf Z_p$ 连续。因 $U$ 是偶函数，(9) 右边的 $U(x)-\sigma U(x+1)$ 满足 (7)，由 (8) 立即得到 (10)。
