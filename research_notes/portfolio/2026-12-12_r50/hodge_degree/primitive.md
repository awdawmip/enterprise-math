# 两个原始整数类与中央纤维的 Chow 投影

使用 [模型](model.md) 中的 $A,E,f,\Pi$。先在整数 $K_0$ 中做运算，再在有理 Chow 环中证明适用于任意循环的投影公式。

## 一　两个整数类

在 $E^2$ 上取除子 $X=(x=0),Y=(y=0),\Gamma_c=(y=cx)$。写
$$
 x_0=[\mathcal O_X],\quad y_0=[\mathcal O_Y],\quad
 z_c=[\mathcal O_{\Gamma_c}],\quad p=x_0y_0,\quad
 d=z_1-x_0-y_0,\quad j=z_i-x_0-y_0 .
$$
乘法取导出张量积。三种结构层各自平方为零，因为法线丛平凡。$x_0z_c=y_0z_c=p$ 对 $c=1,i$ 都成立，因此
$$
 x_0d=y_0d=x_0j=y_0j=0,\quad d^2=j^2=-2p,\quad
 dj=[\mathcal O_{(t,t)}]-p,\quad 2dj=0 .
$$
这里 $t$ 是 $1-i$ 核内唯一非零点。两图横截于这两个点，末式可把椭圆曲线上二扭的点差沿对角线推前得到。具体地，曲线上 $K_0$ 的秩零部分由行列式识别为 $\operatorname{Pic}$，点差对应 $\mathcal O(t-0)$。

令 $P_c=\mathcal O(\Gamma_c-X-Y)$，则
$$
 [P_1^{-1}]=1-d-p,\qquad [P_i^{-1}]=1-j-p .
$$
例如前式左边为 $(1-z_1)(1+x_0)(1+y_0)$。$f$ 在每对坐标上为 $(\alpha,\bar\alpha)$。有 $f^*x_0=5x_0,\ f^*y_0=5y_0,\ f^*p=25p$。确实，这两个五次同源的核中点的和都是零，点除子的拉回线性等价于五倍原点。

设 $a=dx,\ b=dy$ 并记
$$
 U_j^{\rm loc}=-\tfrac i2 a\wedge\bar b,\qquad
 V_j^{\rm loc}=-\tfrac i2 b\wedge\bar a
$$
为一对坐标上的形式，下文在第 $j$ 对上简写 $U_j,V_j$。由 $y-cx$ 拉回点类，$P_1,P_i$ 的一次 Chern 类依次为 $U_j+V_j,\ i(U_j-V_j)$。拉回 $f^*$ 分别在 $U_j,V_j$ 上乘 $\alpha^2,\bar\alpha^2$。因此
$$
 f^*P_1=P_1^3P_i^4,\qquad f^*P_i=P_1^{-4}P_i^3 .
$$
这些是实际线丛同构。两边在坐标轴上均平凡，而上同调平凡的商属于 $\operatorname{Pic}^0(E^2)$，由两个轴上的限制决定。对任意整数 $a_0,b_0$ 展开得
$$
 (1-d-p)^{a_0}(1-j-p)^{b_0}
 =1-a_0d-b_0j-(a_0^2+b_0^2)p+a_0b_0dj .
$$
这里三次及以上的乘积都为零。代入 $(3,4),(-4,3)$，两个 $dj$ 项都消失，遂有整数等式
$$
 f^*d=3d+4j,\qquad f^*j=-4d+3j .
$$

对三对坐标的外积定义
$$
 D+iS=\prod_{\ell=1}^3(d_\ell+i j_\ell)
 \quad\text{于 }K_0(A)\otimes_{\mathbf Z}\mathbf Z[i].
$$
其中 $D,S$ 均取整数类。由于 $f^*(d+ij)=\bar\alpha^2(d+ij)$，得到
$$
 \boxed{L(f^*)D=L(f^*)S=0\quad\text{于 }K_0(A).}
 \tag{1}
$$
这一步没有乘清分母的常数。

## 二　原始性与交数

每个除子结构层的 Chern 特征只含一次项，因为相应除子平方在 Chow 环中也为零。故 $D,S$ 的有理 Chow Chern 特征都集中在余维三，记作 $\mathfrak d,\mathfrak s$。令 $U=\prod U_\ell,\ V=\prod V_\ell$，上同调实现为
$$
 D_B=\operatorname{cl}(\mathfrak d)=4(U+V),\qquad
 S_B=\operatorname{cl}(\mathfrak s)=4i(U-V).
$$
在 $dx=du+i\,dv,\ dy=dr+i\,ds$ 的整数实坐标中，$d$ 的类为 $-du\wedge ds+dv\wedge dr$，$j$ 的类为 $du\wedge dr+dv\wedge ds$。这也由拉回 $y-x,y-ix$ 后扣去两轴类直接得到。每对中两类支撑不相交，各有两个系数 $\pm1$。三对相乘，$D_B,S_B$ 各有 32 个系数 $\pm1$，两者的坐标集合互不相交。故它们恰是一组整基，
$$
 H^6(A,\mathbf Z)\cap W=\mathbf Z D_B\oplus\mathbf Z S_B,\qquad
 \begin{pmatrix}\int D_B^2&\int D_BS_B\\
                 \int S_BD_B&\int S_B^2\end{pmatrix}
 =-32 I_2 .
 \tag{2}
$$
交数也可用单面对角交数 $-2,-2$ 和零交叉项得到。

## 三　中央纤维所有循环的投影公式

在 $A$ 上的有理 Chow 群，对每个余维三类 $Z$ 有
$$
 \boxed{\quad
 \Pi(f^*)Z
 =-\frac{\deg(Z\cdot\mathfrak d)}{32}\,\mathfrak d
  -\frac{\deg(Z\cdot\mathfrak s)}{32}\,\mathfrak s .
 \quad}
 \tag{3}
$$
对其他余维，$\Pi(f^*)$ 为零。尤其，固定投影后的上同调类，在 $A$ 上也固定了投影后的有理 Chow 类。下面只需一个特定的除子子环的单射性。

**引理。** 在 $E^m$ 上，对 $u\in\mathbf Z[i]^m$ 取
$$
 B(u)=\Big(\sum u_r z_r\Big)^*[0]\in\operatorname{CH}^1(E^m)_{\mathbf Q}.
$$
写法指点除子线丛的一次 Chern 类，零映射时取零。这些类生成的有理子环映入上同调为单射。

在除子张成空间里，上同调实现已经单射，因为它们均为对称线丛类，$\operatorname{Pic}^0$ 中对称部分是二扭。扩标量到 $\mathbf Q(i)$，用 $u=e_r,e_r+e_s,e_r+ie_s$ 极化，得到类 $B_{rs}$，其形式为 $\frac i2 dz_r\wedge d\bar z_s$，且
$$
 B(u)=\sum u_r\bar u_s B_{rs}.
$$
对所有 $u$，$B(u)^2=0$。将 $u,\bar u$ 当作独立的多项式变量比较系数合法，因为它们是整数实虚部的可逆线性变换，整数格点 Zariski 稠密。于是
$$
 B_{rs}B_{kl}+B_{rl}B_{ks}=0.
$$
重复行或列的乘积为零，其他乘积可按行、列分别排序，只差符号。每个排序后的行集、列集对应一个不同的非零外代数坐标。这给出引理。

在 $A\times A=E^{12}$ 中，$f^r$ 的图与转置图都是六个坐标线性方程横截相交，每个方程给出这种除子。$\mathfrak d,\mathfrak s$ 的外积也在引理的子环中。因此，定义拉回算子的转置图线性组合与对应
$$
 -(\mathfrak d\boxtimes\mathfrak d+\mathfrak s\boxtimes\mathfrak s)/32
$$
只要在上同调中相同，就在有理 Chow 群中相同。前者这里取 $\Pi$ 的各系数配 $f^r$，含恒等项。按 [正交投影](model.md) 及 (2)，这两者在所有次数上作用相同。Künneth 分解和 Poincaré 对偶将作用等式变成上同调对应的等式。由引理得到 (3)。同理 $LH_*$ 对应在中央纤维的有理 Chow 群上为零。以上论证容许 $Z$ 本身不在该子环中。
