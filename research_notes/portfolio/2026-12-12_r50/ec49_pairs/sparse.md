# 稀疏二阶常数和三素数余项

## 1. 两种计算局部系数的方法

沿用[局部式 (5)](local.md)，这里取 $H=110$。给定 $v$，$\alpha$ 在 $D_v$ 上均匀，允许比例 $r_v(\alpha)$ 是模 10 和模 11 两个比例之积，两个因子在这个平均下独立。

- 若 $5\mid v$，则两种可能奇偶分支上模 5 允许比例都为 $3/5$。若 $5\nmid v$，写 $u=\alpha/v\bmod5$，则 $h/p\bmod5$ 只排除 $u$，其余四值等重。在奇偶 $e$ 上允许比例为 $(3-[u\in A_e])/4$。若 $v$ 奇，则 $e=\alpha+1\bmod2$ 固定。若 $v$ 偶，两个 $e$ 等重，先平均比例再平方。因此
$$
\begin{array}{c|ccc}
 &5\mid v &5\nmid v,\ 2\nmid v &5\nmid v,\ 2\mid v\\ \hline
 \mathbb E_\alpha r_{10}^2 &9/25&3/8&59/160
\end{array}
$$
最后一格中 $u$ 以 $2/5,2/5,1/5$ 的比例给出 $1/2,5/8,3/4$。
- 若 $11\mid v$，则 $r_{11}=10/11$。否则 $u=\alpha/v\bmod11$ 在 11 个值上均匀。当 $u=10$ 时 $r_{11}=1$，其余时为 $9/10$，故平方平均为 $91/110$。

现在对 $v$ 均匀平均，恢复 $t_v$，每个整除 $v$ 的素数 $p\mid110$ 多乘 $p/(p-1)$。模 10 和模 11 的平均分别为
$$
 \begin{aligned}
     &\frac45\left(\frac12\frac38+\frac12\cdot2\cdot\frac{59}{160}\right)
          +\frac15\frac54\frac32\frac9{25}=\frac{29}{50},\\
     &\frac{10}{11}\frac{91}{110}
          +\frac1{11}\frac{11}{10}\frac{100}{121}=\frac{101}{121}.
 \end{aligned}
$$
因此由[式 (9)](local.md)，
$$
 \sum\delta^2=\mu_0\log2+O(B^{-1+o(1)}),\qquad
 \mu_0=\frac{29}{50}\frac{101}{121}\mathfrak S_{110}.                  \tag{14}
$$

也可直接对有限个可能的 $k$ 计数。沿用[联合计数](pairs.md)的 $D(y)$，记 $R_j=\sum\binom Nj$。有
$$
 R_2=\sum_{1\le k<K}
      \frac{w_{10}(k)w_{11}(k)}{\varphi(k)}
        \int_{kB}^{2kB} D(y)\,dy
       +O_A(\Pi^2 L^{-A}),                                             \tag{15}
$$
其中
$$
 \begin{array}{c|rrrr}
 \gcd(k,10) &1&2&5&10\\\hline
 w_{10} & 7/20&3/10&2/5&3/5
 \end{array}
 \qquad
 \begin{array}{c|rr}
 \gcd(k,11)&1&11\\\hline
 w_{11}&9/11&10/11
 \end{array}
$$

事实上，在[式 (12)](pairs.md)中两个独立均匀的模 $110k$ 单位，模 $k$ 相等的比例为 $1/\varphi(k)$。给定这一事件，记两单位为 $p,q$。模 $110$ 上
$$
              h'/q=h/p+\Delta,\qquad \Delta=k/(pq).
$$
在 $2,5,11$ 各分量上，若素数整除 $k$，则 $\Delta$ 为零，否则 $\Delta$ 是独立均匀的非零元。$h/p$ 在模 $110$ 上均匀，因此只须求 $|S\cap(S-\Delta)|/110$ 的平均。在模 5 上若两次奇偶相同，可取的有序对数为同值 3、异值 6。奇偶不同时对应数为 2、7。按每个奇偶下同值总数 5、异值总数 20 除即得 $w_{10}$。模 11 则按缺失值是否相同立得 $w_{11}$。按 $k$ 平均 $(k/\varphi(k))w_{10}w_{11}$ 也恢复 (14) 中的 $\mu_0$。

## 2. 不指定掩码时的三素数上界

我们证明
$$
                              R_3\ll B^2\lambda^3.                    \tag{16}
$$
若同锚三枚素数依次为 $p,p+kb,p+jb$，则 $1\le k<j<K$。固定 $p,k,j$，放宽 $b$ 的限制只要求 $B<b\le2B$ 和两个线性式为素数。每个 $b$ 至多给一锚。置
$$
       D_0=2kj(j-k),\qquad z=B^{1/12},\qquad
       \mathcal D=\{d\le z:\mu^2(d)=1,\ (d,D_0)=1\}.
$$
对 $\mathcal D$ 中任何两个数的最小公倍数 $s$，条件 $s\mid(p+kb)(p+jb)$ 在每个素因子上恰有两个根。因为素因子小于 $p$，且不整除 $kj(j-k)$。故共有 $\rho(s)=2^{\omega(s)}$ 个类，$\omega(s)$ 记不同素因子的个数。令
$$
 g(s)=\rho(s)/s,\quad H_0(s)=\prod_{\ell'\mid s,\ \ell'\ {\rm prime}}
                  \frac2{\ell'-2},\quad
 \mathcal G=\sum_{r\in\mathcal D}H_0(r),\qquad y_r=\mu(r)H_0(r)/\mathcal G.
$$
在 $\mathcal D$ 上定义实权
$$
   \lambda_d g(d)=\sum_{r\in\mathcal D,\ d\mid r}\mu(r/d)y_r .
$$
$\lambda_1=1,\ |\lambda_d|\le d$。所筛的两个线性式均大于 $z$。因此素数对指示函数至多为 $\big(\sum_{d\in\mathcal D,\ d\mid(p+kb)(p+jb)}\lambda_d\big)^2$，对 $b$ 求和得
$$
 B\sum_{d,e\in\mathcal D}\lambda_d\lambda_e g([d,e])+O(z^6)
       =B/\mathcal G+O(\sqrt B).
$$
误差按 $\rho([d,e])\le de$ 粗计。主项中
$g([d,e])=g(d)g(e)\sum_{r\mid(d,e)}1/H_0(r)$，反演后即 $\sum_r y_r^2/H_0(r)=1/\mathcal G$。

为给 $\mathcal G$ 下界，取 $u,v\le\sqrt z,\ (uv,D_0)=1,\ (u,v)=1$。按 $uv$ 的不同素因子之积 $r$ 分组，$r\in\mathcal D$。一个素数 $\ell'$ 的所有正指数只能在一边出现，故每组 $1/(uv)$ 之和至多为
$\prod_{\ell'\mid r,\ \ell'\ {\rm prime}}2/(\ell'-1)\le H_0(r)$。另一方面设
$$
           S_0=\sum_{u\le\sqrt z,\ (u,D_0)=1}\frac1u
                 \gg\frac{\varphi(D_0)}{D_0}\log z.
$$
该界由把每个整数唯一分成仅含 $D_0$ 素因子的部分与其互素部分得到。共同含有某素数 $\ell'$ 的对至多损失 $S_0^2/(\ell')^2$，全部素数的倒平方和小于 1。因此
$$
          \mathcal G\gg S_0^2,\qquad
          \#b\ll \frac{B}{L^2}\left(\frac{D_0}{\varphi(D_0)}\right)^2 .
$$
这里 $\log B\asymp L$。

令 $f(n)=n/\varphi(n)$。由 $f(D_0)\le 2 f(k)f(j)f(j-k)$，三因子 Hölder 和 $\sum_{n\le K}f(n)^6\ll K$ 得
$\sum_{k<j<K} f(D_0)^2\ll K^2$。所用六次矩直接展开局部因子，平均值上界为
$\prod_p(1+((1-1/p)^{-6}-1)/p)<\infty$。再乘 $p$ 的 $O(\ell/L)$ 种选择，得到 (16)。$K\le2$ 时三素数数目为零。

## 3. 从计数到覆盖率

恒有
$$
                 T-R_2\le C_B\le T-R_2+R_3.
$$
由[式 (8)](local.md)、(15)、(16)，当 $1<K\ll1$ 时就得到保留有限倍数、余项为 $o(M\lambda^2)$ 的二阶公式。$K\le1$ 时则精确有 $C_B=T$。在 $K$ 有界的范围，$T$ 的主项应保留 $(6/11)B\Pi$，否则替换 $\log p$ 的误差可能和第二项同阶。

若 $K\to\infty,\ \lambda\to0$，因 $\Pi=2\ell/L+O(\ell/L^2)$，$M=9B^2/\pi^2+O(BL)$，得 $T/M=c_1\lambda+o(\lambda^2)$，这里用到了 $1/L=o(\lambda)$。再由[式 (3)](README.md)、(14) 得 $R_2/M\sim c_2\lambda^2$。式 (16) 为 $o(M\lambda^2)$，故[式 (1)](README.md)成立。

系数比较可不依靠小数。直接化简有
$$
         \frac{2c_2}{c_1^2}
           =\frac{2929\log2}{200\pi^2}\mathfrak S_{110}>1 ,
$$
只需 $\log2>2(1/3+1/81)>0.69,\ \pi^2<10,\ \mathfrak S_{110}>1$。故本问题的覆盖率不能用同参数 $1-e^{-c_1\lambda}$ 精确到二阶。
