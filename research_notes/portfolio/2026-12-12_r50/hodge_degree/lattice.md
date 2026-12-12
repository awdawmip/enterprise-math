# 一阶起的算术约束与三重覆盖排除

设 $Y=Y_0$ 为 [次数问题](cycles.md) 中能做整套一阶提升的中央三维子簇。除去嵌入所取倍数 $h=m\theta$ 后，有
$$
 \boxed{[Y]=a\theta^3/6+bD_B+cS_B,\qquad
 a,b,c\in\mathbf Z,\quad a\ge4,\quad
 0<16(b^2+c^2)<3a^2.}
 \tag{1}
$$
故对 $n\ge1$，
$$
 d(n)\in360m^3\mathbf Z,\qquad d(n)\ge1440m^3.
$$
不声称 $a=4$ 可达。

## 1　格点与正性

对每个九维空间中的方向 $\kappa\in H^1(A,T_A)$，实际一阶嵌入提升使其限制来自 $H^1(Y,T_Y)$。因此基本类被相应 Hodge 收缩 $\partial_\kappa$ 消去。确实，对任意 $\eta\in H^{4,2}(A)$，有 $[Y]\eta=0$，用导子作用并积分得
$$
 \int_A(\partial_\kappa[Y])\,\eta=-\int_Y(\partial_\kappa\eta)|_Y=0,
$$
因为右边是用某个切向提升收缩 $\eta|_Y=0$。由对偶性得结论。于是 [九方向不变量计算](model.md) 给出 (1) 的三项分解。$\theta^3/6$ 的整数外代数坐标总是选三个完整的椭圆因子，系数包括一，而 [两整数种子](primitive.md) 各自从全部六个因子各取一条实微分。三个坐标集互不相交，各有单位系数，故 $a,b,c$ 都是整数。非零投影等价于 $(b,c)\ne(0,0)$。由 $\int_A\theta^6=6!\cdot3$ 得 $\int_Y\theta^3=360a$，故 $a>0$。

设 $X=E_x^3,\ B=E_y^3$，$\tau_x=a_1\wedge a_2\wedge a_3,\ \tau_y=b_1\wedge b_2\wedge b_3$。分别按两个三维环面上积分为一的体积形式规范化 $L^2$ 配对，即用 $i^9/2^3$ 乘 $\tau\wedge\bar\tau'$ 后积分。把它们拉回 $Y$，则
$$
 \|\tau_x\|_Y^2=3a,\qquad \|\tau_y\|_Y^2=a,\qquad
 |\langle\tau_x,\tau_y\rangle_Y|^2=16(b^2+c^2).
 \tag{2}
$$
前两式也说明向 $X,B$ 的投影泛有限，次数分别为 $3a,a$。第三式来自 $4(b+ic)U+4(b-ic)V$，混合配对仅取其中一个共轭项。由 Cauchy 不等式，$16(b^2+c^2)\le 3a^2$。等号不可能，因为 $b^2+c^2$ 的三进赋值为偶数。已得 $a\ge3$。

## 2　若向 $B$ 的次数为三，三个局部导数必成三次单位根比例

写 $\pi:Y\to B,\ \rho:Y\to X$。对任意全纯 $k$ 形式 $\omega$ 在 $X$ 上，迹 $\pi_*\rho^*\omega$ 在 $B$ 的有限 étale 开集上是各局部逆支的拉回和。它延拓为全纯形式。可把 $\rho^*\omega$ 视作闭流沿真映射推前，得到 $\bar\partial$ 闭的 $(k,0)$ 流，局部系数弱全纯，因而全纯。按投影公式与 (1) 中三项的坐标类型，$k=1,2$ 时此形式的类为零。具体地，在 $X$ 上积分需要把 $k$ 个全纯因子补成 $(3,3)$，纯极化项无法补足不平衡的型，$U,V$ 在 $X$ 上各为 $(3,0)$ 或 $(0,3)$，也无法补足。于是两个迹恒为零。

若 $a=3$，在一般 $y\in B$ 的三个原像处，把局部映射 $B\to X$ 的导数写成 $M_1,M_2,M_3$。因 $\rho$ 也泛有限，三者在一般点都可逆。上列两组迹等式给出
$$
 M_1+M_2+M_3=0,\qquad
 \wedge^2M_1+\wedge^2M_2+\wedge^2M_3=0 .
$$
左乘 $M_1^{-1}$ 归一化三矩阵为 $I,N,-I-N$。以伴随矩阵表示二次外幂，得
$$
 I+\operatorname{adj}N+\operatorname{adj}(I+N)=0,\qquad
 2I+(\operatorname{tr}N)I-N+2\operatorname{adj}N=0.
 \tag{3}
$$
将 $N$ 三角化，对任意两个不同位置的特征值 $\lambda,\mu$ 有
$$
 2+\lambda+\mu+2\lambda\mu=0 .
$$
固定第一个值 $\lambda$，不可能 $1+2\lambda=0$，所以另两个值相等，循环交换位置得到三者全等。共同值 $\omega$ 满足 $1+\omega+\omega^2=0$。写 $N=\omega I+Q$，$Q$ 幂零。代入 (3)，利用 $\operatorname{adj}N=\omega^2I-\omega Q+Q^2$，得到
$$
 Q\big(2Q-(1+2\omega)I\big)=0.
$$
第二因子可逆，故 $N=\omega I$。

于是三个行列式都相等。在这个稠密开集上，$\rho^*\tau_x$ 等于 $\pi^*(\pi_*\rho^*\tau_x/3)$，由全纯性延拓到整个 $Y$。而 $B$ 的全纯顶形式空间为一维，故 $\rho^*\tau_x$ 和 $\pi^*\tau_y$ 在 $Y$ 上成比例。这迫使 (2) 的 Cauchy 等号成立，矛盾。排除 $a=3$ 后得到 (1)。

这个排除只涉及一阶可动子簇的纤维类和两条投影。它没有给出 $n$ 增大时的无条件发散下界。
