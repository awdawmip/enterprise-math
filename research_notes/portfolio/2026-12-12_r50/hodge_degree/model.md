# 固定族、目标与平坦投影

沿用 [H0M 的主稿](https://github.com/awdawmip/enterprise-math/blob/9e1b1e5753b50636d8f5c5dd50c0150fe912af7d/research_returns/HODGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_RETURN_20260831.md) 的模型。取
$$
 K=\mathbf Q(i),\quad \Lambda=\mathbf Z[i]^6,\quad
 H=\operatorname{diag}(1,1,1,-1,-1,-3).
$$
判别式类 $[-3]\ne[-1]$，因为三在高斯域惰性，非零有理范数的三进赋值总为偶数。选此酉型 PEL 三级结构分支上的 CM 点 $o$。该点的纤维、作用和极化是
$$
 E=\mathbf C/\mathbf Z[i],\quad A=E_x^3\times E_y^3,\quad
 \sigma(x,y)=(ix,-iy),\quad
 \theta=\tfrac i2\sum_{j=1}^3
 (a_j\wedge\bar a_j+w_j b_j\wedge\bar b_j),
$$
其中 $a_j=dx_j,\ b_j=dy_j,\ (w_1,w_2,w_3)=(1,1,3)$。在后三个格因子中取共轭复结构，就得到上述正极化和 $\sigma$ 的负号。

在 $o$ 附近固定光滑不可约仿射基底 $T$ 和阿贝尔概形 $\mathcal A/T$，保留 $\sigma$ 和极化。可先加辅助精细水平再取仿射开集。几何泛点的有理代数性不随有限扩域而变。取来自极化正倍数的相对射影嵌入
$$
 \mathcal A\hookrightarrow T\times\mathbf P^N,\qquad h=c_1(\mathcal O(1)|_A)=m\theta,\quad m>0.
$$
例如先把 Poincaré 丛沿极化的图拉回以实现二倍极化，再取足够高幂并局部平凡化截面丛。下文允许将 $T$ 在 $o$ 附近缩小后固定这些数据。

## 一次空间与九个参数

把一次上同调复化后按 $\sigma^*$ 的 $i,-i$ 两个特征空间分为 $V_+,V_-$。在 $o$ 处它们分别由 $(a,\bar b)$ 和 $(b,\bar a)$ 张成，维数各为六。极化给出 $V_-\simeq V_+^\vee$。局部标记下全纯子空间的坐标为
$$
 a'=a+Z\bar b,\qquad b'=b+\operatorname{diag}(w_j^{-1})Z^t\bar a,\qquad
 Z\in\operatorname{Mat}_{3\times3}(\mathbf C).
$$
确实，保持作用只允许这两个交叉块，极化的交替配对在全纯子空间上为零把两块联系起来。正定性在原点附近保持。这是局部的九维周期域。换水平后无局部有限群商，因而全体九维方向都在 $T$ 的切空间中。

有理 Weil 平面记作 $W$。它是一次空间的六次 $K$ 外幂，以复化后两个行列式的直和实现于六次上同调中，
$$
 W_{\mathbf C}=\bigwedge^6 V_+\oplus\bigwedge^6 V_- .
$$
两个直线各恰有三个全纯、三个反全纯因子，故 $W$ 全部为 $(3,3)$ 型，有理维数为二。单值化作用在 $K$ 行列式上落于 $\mathbf Z[i]^\times$，在三级结构下模三恒为一，故为一。这样 $W$ 是常值局部系统。若从较粗水平表述该模型，也可用有限 étale 覆盖先消去这个有限行列式像。

**不变类的范围。** 实 $(p,p)$ 类若被上述全部九个切向的 Hodge 收缩消去，也被共轭收缩消去。两组算子在 $V_+$ 上给出全部两个三阶非对角块。取交换子，再得到两对角块内的非对角矩阵单位及跨块的对角差，因此生成 $\mathfrak{sl}_6$。在 $V_-$ 上由极化得到对偶作用。对于总次数 $j$，来自 $V_+$ 的因子数为 $s$ 时不变量为
$$
 \operatorname{Hom}_{\mathfrak{sl}_6}
  (\wedge^{j-s}V_+,\wedge^s V_+).
$$
各外幂不可约，除第零与第六均平凡外两两不同构。这也可从迹零对角矩阵的坐标权及矩阵单位对权向量的作用读出。故二次实不变量由 $\theta$ 张成，六次实不变量为 $\mathbf R\theta^3\oplus W_{\mathbf R}$。很一般纤维上的有理除子类必在第一条线上，因为各局部标记里只有可数个有理类，恒为 Hodge 的平坦类必被所有收缩消去。六次中的两个行列式由此与一般的除子代数分开。

## 一个泛点循环足够

沿用 [H0M 并行稿的投影思路](https://github.com/awdawmip/enterprise-math/blob/b662d3dcc34d00099db93893ad5c61ee869f08a4/research_returns/HODGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_RETURN_20260831.md)。记
$$
 f=[2]+\sigma,\quad \alpha=2+i,\quad
 L(z)=(z-\alpha^6)(z-\bar\alpha^6)=z^2+234z+15625,
$$
$$
 H_*(z)=\prod_{\substack{0\le u,v\le6\\(u,v)\ne(6,0),(0,6)}}
 (z-\alpha^u\bar\alpha^v)\in\mathbf Z[z].
$$
$\alpha,\bar\alpha$ 是不相伴高斯素元，49 个指数对给出不同值，$L$ 与 $H_*$ 在有理数上互素。取有理多项式 $\Pi\equiv1\bmod L,\ \Pi\equiv0\bmod H_*$。在总上同调上，$\Pi(f^*)$ 投到 $W$，因为一次特征值各六重，只有两个极端指数对落在 $L$ 上。在六次上同调中，这是交数配对下的正交投影，能与某一行列式配对的只有另一行列式。没有用到正定性。

本文的命题 $\mathsf{Alg}$ 指**几何泛点上有一个余维三的有理代数循环，其类的 $W$ 投影非零**。几何泛点的类可在有限扩域后铺到非空开集的连通有限 étale 覆盖上读出。用光滑射影族的局部系统和循环类，这给出同一平坦投影。取投影后的循环及其 $f^*$ 拉回，就得到整个 $W$ 的代数基，因为 $L$ 在 $\mathbf Q$ 上不可约。反向蕴涵显然。这个表述还等价于很一般复纤维有这样的循环。若无泛点例子，相对 Hilbert 概形中所有给出非零投影的不可约分支均不支配 $T$，像在可数个真闭集中。这里用到平坦族的纤维循环类在光滑环境族中局部恒定，可在连接两点的曲线的正规化上由 Gysin 限制检验。

下文所有有限阶问题均在 $o$ 的**整个**局部环上取
$$
 R_n=\mathcal O_{T,o}/\mathfrak m_o^{\,n+1},\qquad
 A_n=\mathcal A\times_T\operatorname{Spec} R_n .
$$
$R_1$ 保留所有九个方向，$R_n$ 保留所有混合项。所选 $T$ 与嵌入固定后，次数始终用 $h$ 测量。
