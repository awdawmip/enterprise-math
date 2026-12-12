# 每个素元的矩阵与全部极限权

用[有符号主项](kernel.md)的标签。先固定 $Z\ge4$，保留 (10) 中 $f,m,l,d,t$ 的全部素因子都属于
$$
                S=\{\rho:\rho\nmid3,\ \rho\text{ 为主素元},\ N\rho\le Z\}
$$
的项。这个有限集合不取决于 $B$，当 $B$ 充分大时全部落在 $\mathcal J(B^\theta)$ 内。由 (11)，归一化算子误差为 $O(Z^{-1/3}+B^{-\kappa})$。以下先令 $B$ 趋于无穷。最后再将有限素元限制移除。[定量证明](limit.md)另给出随 $B$ 一致的误差。

## 1. 由扭转指数分组

在 $\rho\in S$ 处，用小写 $f,m,l,d,t$ 暂记标签在该处的指数，输入 $b$ 的指数记作 $i$。有 $f,m,l,d,i\in\{0,1\}$，$t\in\{0,1,2\}$，$m\le f,\ f+l\le1$。因 $(d,f)\ne1$ 的项为零，另取 $f+d\le1$。由[式 (9)](kernel.md)知，输入坐标在该素元处可用的充要条件为
$$
         i\ge f+l,\qquad i>f\ \Rightarrow\ d=t=0.                         \tag{12}
$$
设有效指数 $z_\rho=(t+d-f-m)\bmod3$ 取值 $0,1,2$，并记全局有效标签
$$
                      z=\eta\prod_{\rho\in S}\rho^{z_\rho}.
$$

在 (12) 成立的坐标上，令 $b_z=\prod_{\rho\mid b,\ z_\rho\ne0}\rho$。若 $z_\rho\ne0$，(12) 迫使 $i=f$，故 $b_z$ 也就是 $f$ 中对应部分，对同一项固定。恢复全局标签记号，内和的特征因子分解为
$$
 \chi_p(v)\overline{\chi_p(fm)}\chi_b(d)
       =\chi_f(d)\chi_p(z)
       =\chi_f(d)\overline{\chi_{f/b_z}(z)}\,\chi_{b/b_z}(z).             \tag{13}
$$
这里 $p=b/f$。第一步使用 $(p,vfmd)=1$ 及指数模 3，第二步使用 $(f/b_z,z)=1$。前两个因子是固定模一标量，在这个线性泛函的绝对值平方中消去。即使 $t+d$ 恰为 3，也不能只按有效指数判断原式是否为零，仍须保留 (12)。

在 $S$ 上指定输入是否被各素元整除，记这个 $0,1$ 向量为 $I$。对每个 $z,I$ 取坐标向量
$$
 u_{z,I}(b)=\frac{w(b)}{\sqrt B}\,1_{I(b)=I}\,
   \prod_{\substack{\rho\mid b\\\rho\notin S}}(1-1/N\rho)\,
                                  \overline{\chi_{b/b_z}(z)} .
$$
由 (13)，每项 $B^{-1}|L_{fmlvd}|^2$ 中的向量等于这些向量在允许 $I$ 上的线性组合，忽略共同的模一标量。$\rho\in S$ 处的实系数是 $(1-1/N\rho)^{i-f}$。

## 2. 输入向量的极限内积

写 $\nu=2\pi/(9\sqrt3)$，$J_0=\int_1^2 s^{-1/3}ds$。令
$$
 \mathcal D=\prod_{\rho\nmid3}(1-(N\rho)^{-2}),\quad
 P_x(0)=\frac{x}{x+1},\quad P_x(1)=\frac1{x+1},\quad
 \Delta_S=\prod_{\rho\notin S,\ \rho\nmid3}
              \left(P_x(0)+P_x(1)(1-1/x)^2\right),\qquad x=N\rho .
$$
则
$$
 \langle u_{z,I},u_{z',I'}\rangle
       \longrightarrow [I=I'][z=z']\
        \nu J_0\mathcal D\,\Delta_S\prod_{\rho\in S}P_{N\rho}(i_\rho).     \tag{14}
$$
$\Delta_S\to1$，因为其每个因子为 $1+O(x^{-2})$。

不同 $I$ 的支撑不交。相同 $I$ 时写 $b=b_I n$，其中 $b_I$ 是 $S$ 中的指定部分，$n$ 与 $S$ 互素。不同 $z$ 的商不是立方，由[冻结稿的互反、补充律和 Kummer 判据](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L24-L64)，在 $n$ 上有非主有限特征。相同 $z$ 则只剩计数。主生成元基础密度为 $\nu$，平方自由密度为 $\mathcal D$，已知平方自由后每个 $\rho$ 恰有指数 $0,1$ 的局部比例为 $P_x(0),P_x(1)$。$S$ 外每个被选中的素元还乘 $(1-1/x)^2$，即得 (14)。带权计数和非主项消失的定量论证见[极限证明第 1 节](limit.md)，不需要在增长模数上使用素理想分布。

## 3. 逐个素元合并全部秩一项

在 (14) 的极限正交向量上归一化，取出公共因子 $\nu J_0\mathcal D\,\Delta_S$ 和分歧项 $(N\eta)^{-1/3}$。剩余的有限矩阵按有效标签分块。由于 (12) 和实系数逐素元相乘，对固定 $z$ 的块是各局部矩阵的张量积。

固定 $x=N\rho$，记 $a=1-1/x$。在加入 $P_x$ 权之前，矩阵的 $i,j$ 元为所有同时允许 $i,j$ 且有效指数相同的局部标签之和，每个贡献
$$
             (-1)^{m+l+d} x^{(f-2m-4d-t)/3}\,a^{i+j-2f}.                 \tag{15}
$$
逐类列出以便检查。

1. $d=f=0$。$z_\rho=t=0$ 时，$l=0$ 给列向量 $(1,a)$ 的外积，$l=1$ 减去 $(0,a)$ 的外积。$t>0$ 时只有左上元 $x^{-t/3}$。
2. $f=1$。只有右下元，$d=l=0$。由 $m=0,1$ 得
$$
      x^{(1-((z_\rho+1)\bmod3))/3}
              - x^{(-1-((z_\rho+2)\bmod3))/3}.
$$
在 $z_\rho=0,1,2$ 三种情形，分别是 $a,0,x^{1/3}a$。
3. $d=1$。只有左上元，$f=m=l=0$。减去 $x^{(-4-((z_\rho+2)\bmod3))/3}$。

于是三块依次为
$$
     \begin{pmatrix}1-x^{-2}&a\\a&a\end{pmatrix},\qquad
     a\begin{pmatrix}x^{-1/3}&0\\0&0\end{pmatrix},\qquad
     a\begin{pmatrix}x^{-2/3}&0\\0&x^{1/3}\end{pmatrix}.
$$
按 (14) 左右各乘 $\operatorname{diag}(\sqrt{P_x(0)},\sqrt{P_x(1)})$，得到
$$
 \boxed{\begin{aligned}
 T_0(x)&=\frac{a}{x+1}
            \begin{pmatrix}x+1&\sqrt x\\\sqrt x&1\end{pmatrix},\\
 T_1(x)&=\frac{a}{x+1}\operatorname{diag}(x^{2/3},0),\\
 T_2(x)&=\frac{a}{x+1}x^{1/3}\operatorname{Id}_2 .
 \end{aligned}}                                                           \tag{16}
$$
特别地，全部局部块都是半正定。$T_1$ 的右下元消失依赖 $m$ 的两个值都保留，$T_2$ 为标量阵依赖行平方因子反演。以 $x^{1/3}$ 为形式变量的逐项复算见[程序](check.py)。

## 4. 读出正特征值

令 $q_x=(x+2+\sqrt{x^2+4x})/2$。$T_0$ 的两个特征值是 $a q_x/(x+1)$ 和 $a/(q_x(x+1))$。最大的是前者，记作 $\alpha_x$。各块的正特征值除以它后，恰为
$$
       1,\qquad q_x^{-2},\qquad
                 x^{2/3}/q_x,\qquad x^{1/3}/q_x,\quad x^{1/3}/q_x.        \tag{17}
$$
每个主素元独立取其中一项，另有 $\eta=1,-3,-3\omega,-3\omega^2$ 四个分歧选择。$q_x=x+2+O(x^{-1})$，故 $\alpha_x=1+O(x^{-2})$，正的无限积 $\Lambda=\prod_{\rho\nmid3}\alpha_{N\rho}$ 收敛。除 1 外的四种比值都不超过 $x^{-1/3}$。因此任一正阈值以上，只可能出现有限多个非平凡选择的有限种组合。取 $Z\to\infty$，按重数降序得到正文的极限序列。

最大比值 1 只有一种。因 $x\ge4$，函数 $x^{2/3}/q_x$ 的对数导数为 $2/(3x)-1/\sqrt{x^2+4x}<0$，而 $4^{2/3}/q_4<9^{-1/3}$。故第二至第四项全来自三个分歧扭转，再下一项的比值为 $4^{2/3}/q_4$，来自唯一的惰性标签 $-2$。
