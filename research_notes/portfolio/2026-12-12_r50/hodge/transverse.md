# 光滑三维子簇在全部三十六个方向上的精确障碍秩

取 [两条相反投影的三维子簇](cycles.md) 中任一个，记为 $j:Y\hookrightarrow A$，$N=N_{Y/A}$。设
$$
 \delta_Y:H^1(A,T_A)\longrightarrow H^1(Y,N)
$$
为限制后取法向的映射，$\Omega_{\mathcal O_Y}$ 为结构层的完整 Atiyah–Kodaira–Spencer 障碍映射。设 $\mathcal T$ 是[九向证明](nine.md)的极化且 $K$ 相容的九维空间。则
$$
 \boxed{\qquad
 \ker\Omega_{\mathcal O_Y}=\ker\delta_Y=\mathcal T .
 \qquad}
$$

| 输入空间 | 维数 | 两映射的秩 |
|---|---:|---:|
| 全部 $H^1(A,T_A)$ | 36 | 27 |
| 保持极化 | 21 | 12 |
| 保持 $K$ 作用 | 18 | 9 |
| 同时保持两者 | 9 | 0 |

这里只断言核及秩，不要求选出整个 $\operatorname{Ext}^2$ 或 $H^1(N)$ 的基。证明还给出两个因子分解，通过法向投影和基本类分别读出必要条件。

## 1　两个必要条件

记 $C=R\mathcal H om_A(\mathcal O_Y,\mathcal O_Y)[1]$。结构层的 Atiyah 类经收缩和伴随给出导出范畴中的映射 $T_A\to C$，在一次上同调上就是 $\Omega_{\mathcal O_Y}$。在零次上同调层上的映射为
$$
 T_A\longrightarrow
 \mathcal E xt^1_A(\mathcal O_Y,\mathcal O_Y)=j_*N .
$$
这是法向投影，至多差一个约定符号。局部用定义理想 $I$ 看即可。由 $\mathcal O_A\to\mathcal O_Y$ 的短正合列，右侧识别成 $\mathcal H om(I/I^2,\mathcal O_Y)$。一阶主部扩张沿向量场 $v$ 收缩后，对 $g\in I$ 取到 $\pm v(g)|_Y$，因为两个无穷近拉回的差模对角理想平方就是 $dg$。

因 $T_A$ 集中在零次，该映射经 $\tau_{\le0}C$ 分解。又
$$
 \mathbb H^1(A,\tau_{\le0}C)\longrightarrow\mathbb H^1(A,C)
$$
单射，因为 $\mathbb H^0(A,\tau_{\ge1}C)=0$。所以 $\Omega_{\mathcal O_Y}(\kappa)=0$ 时，$\kappa$ 在截断复形的一次上同调中已经为零，再映到 $H^1(Y,N)$ 得 $\delta_Y(\kappa)=0$。这一步对所有三十六个方向有效，无需假设每一个方向的环境形变都能保持射影性。

写 $\partial_\kappa$ 为 $\kappa\in H^1(T_A)$ 在 Hodge 上同调上的收缩导子，次数为 $(-1,1)$。若 $\delta_Y(\kappa)=0$，则 $\kappa|_Y$ 来自 $H^1(Y,T_Y)$，故
$$
 \partial_\kappa [Y]=0 .
 \tag{1}
$$
确实，对任意 $\eta\in H^{4,2}(A)$ 有 $[Y]\eta=0$，作用收缩导子再积分得
$$
 \int_A(\partial_\kappa[Y])\,\eta
   =-\int_Y j^*(\partial_\kappa\eta)=0.
$$
最后一个被积类是 $j^*\eta$ 与某个切向提升的收缩，而三维簇上 $j^*\eta=0$。由 $H^{2,4}$ 与 $H^{4,2}$ 的非退化配对得 (1)。

另一方面，已有九参数的实际光滑嵌入提升，故 $\mathcal T$ 包含在两个映射的核中。只需证明 (1) 会反过来迫使 $\kappa\in\mathcal T$。

## 2　由九向不变性确定基本类

令 $V_+,V_-$ 为 $\sigma^*$ 在 $H^1(A,\mathbf C)$ 的两个特征空间，分别由 $a,\bar b$ 和 $b,\bar a$ 张成，均为六维。极化类 $h$ 给出 $V_-\simeq V_+^\vee$ 的识别。每个 $\kappa_Z\in\mathcal T$ 的收缩导子在一次空间上为
$$
 a\longmapsto Z\bar b,\qquad
 b\longmapsto D Z^t\bar a,\qquad
 \bar a,\bar b\longmapsto0 .
$$
它保持 $h$，所以在两个特征空间上的作用彼此对偶，第二个是第一个在对偶空间上的负转置。

由 (1)，$[Y]$ 被这些导子消去。基本类为实类，故也被所有共轭导子消去。在 $V_+$ 上，这两批算子恰分别跑遍两个三阶非对角块。它们的交换子给出各对角块的非对角矩阵单位及两块之间的对角差，因而生成 $\mathfrak{sl}(V_+)$。所以 $[Y]$ 在 $\bigwedge^6(V_+\oplus V_+^\vee)$ 中为这个李代数的不变量。

按来自 $V_+$ 的因子数 $s$ 分解，第 $s$ 项的不变量对应
$$
 \operatorname{Hom}_{\mathfrak{sl}(V_+)}
   \left(\bigwedge^{6-s}V_+,\bigwedge^s V_+\right).
$$
一次标准表示的各外幂不可约，除零次与六次同为平凡表示外两两不同构。这也可直接比较迹零对角矩阵的权，再用矩阵单位在同一次外幂内连接全部坐标楔积。故仅有 $s=0,3,6$ 各一维不变量，分别由 $V,h^3,U$ 张成。这里 $U,V$ 表示九向证明的两个行列式向量。由已计算的 Weil 投影，
$$
 [Y]=\beta h^3 \ \pm\ 32(U+V),\qquad
 \beta=\frac{\int_Y h^3}{\int_A h^6}>0 .
 \tag{2}
$$
分子为正是因为极化丰沛，两个行列式项都与 $h$ 的积为零。

## 3　没有其他切向

一般 $\kappa$ 给出从全纯一次形式到反全纯一次形式的任意线性映射
$$
 a\longmapsto B\bar a+Z\bar b,\qquad
 b\longmapsto S\bar a+C_0\bar b .
$$
$\partial_\kappa U$ 只来自 $B$，属于 $s=5$ 的分量，且九个矩阵单位对应九个不同坐标楔积，因此对 $B$ 单射。$\partial_\kappa V$ 同样对 $C_0$ 单射，属于 $s=1$ 的分量。$\partial_\kappa(h^3)=3h^2\partial_\kappa h$ 只在 $s=2,3,4$ 中。分量之间无法抵消，故 (1)、(2) 给出
$$
 B=C_0=0,\qquad h^2\partial_\kappa h=0.
$$
由硬 Lefschetz 定理，乘 $h^4$ 从 $H^2(A)$ 到 $H^{10}(A)$ 同构，因而乘 $h^2$ 在 $H^2$ 上已单射。于是 $\partial_\kappa h=0$，代入上式就是 $S=D Z^t$。这恰好给出 $\mathcal T$，完成核的判定。只保持极化是六阶对称矩阵条件，只保持 $K$ 作用是 $B=C_0=0$，维数和秩随即得到。

此处的必要条件对任一有非零 Weil 分量的光滑三维子簇都适用，只要它的嵌入确能沿整个 $\mathcal T$ 作一阶提升。以上结果控制切空间，不控制 Hilbert 概形的高阶方程。
