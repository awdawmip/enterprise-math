# 特征 383 的四次椭圆商与额外对合

在[上界证明](upper.md)最后一行的域中取 $j^2=5$、$r=220+82j$。令
$$
 X=x-r,\qquad B=3r-6,\quad C=3r^2-12r,
 \qquad a=-r-65,\quad b=-r+65 .
$$
因为 $65^2=12$，原始曲线 $\mathcal C$ 可写为
$$
 y^2=X(X^2+BX+C),\qquad
 w^2=y(X-a)(X-b).
$$
在这个域内有以下完整平方证书，直接展开亦可用[复算器](verify.py)核验。
$$
 \begin{aligned}
 L&=4+115j,\qquad H=X^2+(97+339j)X+(18+190j),\\
 (X^2+BX+C)(X-b)^2-LX(X-a)^2&=H^2 .
 \end{aligned}\tag{1}
$$
两项没有公共根，按四次齐次化后在无穷点也不同时为零。取 $\ell_0^4=L$，则
$$
 z=\frac{(X^2+BX+C)(X-b)^2}{H^2},\qquad
 W=\frac{\ell_0 w}{H}
$$
满足 $W^4=z(z-1)$。这给出光滑射影模型之间的映射
$$
 F:\mathcal C\longrightarrow E_0:\ W^4=z(z-1).
$$
后者是椭圆曲线，四次循环映射到 $z$ 线的分歧指数在 $0,1$ 为四，在无穷点有两个二。以 $z=0$ 上的点 $D_0$ 为原点，$J_0:(z,W)\mapsto(z,iW)$ 是四阶群自同构，平方为负恒等。$\mathcal C$ 到 $X$ 线为四次，$X\mapsto z$ 为四次，$E_0$ 到 $z$ 线也是四次，因此 $F$ 次数为四。显然 $FJ=J_0F$。

## 1　拉回的二等分点正是商核

记 $z=1$ 上的点为 $D_1$。$z/W^2$ 的除子为 $2D_0-2D_1$，故 $e=[D_0-D_1]$ 是非零二等分点。$F^*D_1$ 包含 $X=0,\infty$ 上各一点以及 $X=a$ 上两点，均为 $\pi$ 的分歧点。次数四已用尽，故全为单点。同理 $F^*D_0$ 是另外四个分歧点，来自 $X^2+BX+C=0$ 和 $X=b$。设 $S$ 是 $F^*D_1$ 的四点在 $E$ 上的像，则其点和为 $\delta$。由所有分歧点之和的线丛为 $\pi^*\eta$，其中 $\eta=\mathcal O_E(4O)$，有
$$
 F^*e=\pi^*(\eta\otimes\mathcal O_E(-S))=\pi^*\delta.
 \tag{2}
$$

$F^*:E_0\to J(\mathcal C)$ 的像落在 $P$，因为二覆对合 $J^2$ 在此像上为负恒等，取范数后只能落入有限二扭，连通性使其为零。由 (2)，$qF^*$ 通过 $\nu:E_0\to D=E_0/\langle e\rangle$ 分解成 $qF^*=b_0\nu$，其中 $b_0:D\to A$。

## 2　反射给出保极化对合

以椭圆曲线的标准主极化和 $\lambda$ 定义伴随 $\dagger$。$q$ 将 $\lambda$ 拉回到 $J(\mathcal C)$ 主极化在 $P$ 上的限制。故 $qF^*$ 的极化拉回为四倍椭圆主极化，因为 $F_*F^*=[4]$。$\nu$ 次数二，得到
$$
 b_0^\dagger b_0=[2]\quad\text{在 }D\text{ 上}.
$$
于是
$$
 S_0=1-b_0b_0^\dagger,\qquad
 S_0^2=1,\qquad S_0^\dagger S_0=1 .
$$
它在 $b_0(D)$ 上为负恒等，在 $b_0^\dagger$ 的核的单位分量上为恒等。所以它既不等于恒等也不等于负恒等。由于 $J_0$ 固定 $e$，它在 $D$ 上诱导保极化自同构，$b_0$ 对两边的四阶作用等变。取伴随可知 $S_0$ 与 $J$ 可交换。

现在 $\langle J,S_0\rangle\simeq C_4\times C_2$，已经达到[八阶上界](upper.md)。$\mathbf F_{383}$ 上的 Frobenius 把整个证明传给共轭根 $220-82j$。余下的根 332 处结式非零，仍只有 $C_4$。
