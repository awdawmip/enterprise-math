# 系数帽 2 的次项随整数位预算怎样振荡

固定 $w=0,\ M=2$，这里只限制两分母的实际二进制位长之和 $\mathcal B\le B$，$B$ 取整数。用[有限 Pell 公式](pell.md)。令
$$
    \lambda=1+\sqrt2,\qquad a=\log_2\lambda,\qquad
    S_B=\frac23 B^2\ln2
      \left(C_{B,\infty}-f(\eta/2)-\frac{3}{2B\ln2}\right).
$$
其中 $C_{B,\infty}$ 是 $\mu/\ln10$ 的最低值。[式 (7)](rational.md)在此只给 $S_B=o(B)$。

**定理 6。** $S_B$ 有界，全部实聚点恰为
$$
                   \boxed{\ [3a/2-2,\ 3a+1/2]\ }.                    \tag{14}
$$
而且对任意有界连续函数 $F$，从 $B=5$ 起取平均，有
$$
 \lim_{X\to\infty}\frac1X\sum_{5\le B\le X}F(S_B)
       =\frac1{3a}\int_0^1\sum_{j=0}^{G(t)-1}F(U(t)+j)\,dt,            \tag{15}
$$
其中
$$
    U(t)=1+3a/2+\lfloor2t-a\rfloor-3t,\qquad
    G(t)=\lfloor t+a\rfloor+\lfloor2t+a\rfloor-\lfloor2t-a\rfloor.
$$
因此余项没有一个统一的二阶常数。

**证明。** Pell 递推直接给
$$
       b_n=\frac{\lambda^{n+1}-(1-\sqrt2)^{n+1}}{2\sqrt2},
       \qquad D_n=\frac{\lambda^{2n+1}-\lambda^{-(2n+1)}}{2}.
$$
设 $l_n=(n+1)a-3/2$，$h_n=(2n+1)a-1=2l_n+2-a$。有
$$
 \log_2 b_n=l_n+O(\lambda^{-2n}),\qquad
 \log_2 D_n=h_n+O(\lambda^{-4n}).
$$
第 $n$ 层首次可用的总位数为
$$
 B_n=\lfloor\log_2 b_n\rfloor+\lfloor\log_2 D_n\rfloor+2.
$$
若 $B_n\le B<B_{n+1}$，定理 5 给的最优基角距 $\eta/2$ 至多 $1/(2D_n)$，不论该层是否还能用另一方向。于是
$$
        C_{B,\infty}=f(\eta/2)+\frac1{h_n\ln2}
                                        +O(\lambda^{-2n}).
$$
由于 $B=3na+O(1)$，
$$
             S_B=B-\tfrac32 h_n+o(1)
                 =(B_n-\tfrac32 h_n)+(B-B_n)+o(1).                  \tag{16}
$$

取 $t_n=\{l_n\}$。当 $t_n$ 不在以下有限分点的 $O(\lambda^{-2n})$ 邻域时，
$$
        B_n-\tfrac32 h_n=U(t_n),\qquad B_{n+1}-B_n=G(t_n).
$$
分点按顺序为
$$
       0,\quad(a-1)/2,\quad(2-a)/2,\quad a/2,\quad
                  2-a,\quad(3-a)/2,\quad1 .
$$
取 $127/100<a<128/100$ 即可比较，亦可直接检验 $\lambda^{100}$ 与二的整数次幂。$a$ 无理，否则 $\lambda^v=2^u$ 对某整数 $u,v>0$ 成立，取二次共轭即矛盾。因此 $t_n$ 按单位区间等分布。靠近分点的例外 $n$ 密度为零，每个例外的 $B_{n+1}-B_n$ 仍一致有界。对上述分段 Riemann 可积函数用等分布定理，并以 $B_n/n\to3a$ 换元，就得到 (15)。

聚点结论还要处理可能只在例外子列出现的点。在一个周期内，四个取整对象 $l_n,h_n,l_{n+1},h_{n+1}$ 的跳点互异。在任何充分小的分点邻域中，只有其中一个取整可能受误差扰动，只会选择两侧原有的分支。在周期端点把 $t_n$ 平移一个整数并相应调整 $\lfloor l_n\rfloor$ 即可。因此例外聚点也都落在六个开段产生的闭区间并集内。反向由等分布，每个开段的每个允许 $j$ 对应的值域闭包均为聚点。

在这六段上，$\lfloor2t-a\rfloor$ 依次为 $-2,-1,-1,0,0,0$，$G(t)$ 依次为 $4,3,4,3,4,5$。对端点 $t_i,t_{i+1}$、上述整数 $r_i$ 和 $0\le j<G_i$，值域闭包是
$$
  [1+3a/2+r_i+j-3t_{i+1},\ 1+3a/2+r_i+j-3t_i].
$$
共 23 个区间。按左端排序后首端为 $3a/2-2$，连续合并至 $3a+1/2$，没有中间空档。[程序](check.py)以 $a$ 的仿射式作有理区间验证。由此得到 (14)。
