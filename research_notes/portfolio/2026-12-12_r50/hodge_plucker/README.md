# 判别式 $[-3]$ 的 Weil 六维簇上固定秩的有限阶判据

沿用 [H0M 的模型与目标](../hodge_degree/model.md)。记 $T$ 为九维 PEL 基底，$o$ 为指定的高斯 CM 点，$\mathcal A/T$ 为固定总族，$A=\mathcal A_o$。令
$$
 R_n=\mathcal O_{T,o}/\mathfrak m_o^{n+1},\qquad
 A_n=\mathcal A\times_T\operatorname{Spec}R_n,\qquad
 h=c_1(\mathcal O_A(1))=m\theta .
$$
$\theta$ 的六个权为 $(1,1,1,1,1,3)$，$m$ 为固定正整数。$\mathsf{Alg}$ 表示几何泛点上存在三余维有理代数循环，其在有理 Weil 平面 $W$ 上的投影非零。一个这样的循环和其 $f=[2]+\sigma$ 拉回足以张满 $W$。

## 两个量与主要结论

[前篇第 4 节](../hodge_degree/cycles.md)的 $u(n)$ 取遍
$$
 [E]-[F]=q D_{R_n}\quad\text{于 }K_0(A_n),\qquad q\in\mathbf Z_{>0},
 \qquad G=E\oplus F^\vee\oplus\mathcal O^{\,j}.
$$
要求 $r=\operatorname{rk}G\ge3$、$t\ge1$ 且 $G(t)$ 在 $A_n$ 上全局生成，$u(n)$ 为 $rt$ 的最小值。这里 $D_{R_n}$ 是[相容的整数提升](../hodge_degree/nilpotent.md)中的一个指定类。

定义更易检验的量 $\mu(n)$。只找一个在 $A_n$ 上全局生成的向量丛 $B$，要求在中央纤维有
$$
 c_1(B|_A)=s h,\qquad \operatorname{pr}_W c_3(B|_A)\ne0,\qquad s\in\mathbf Z_{>0}.
 \tag{1}
$$
取 $s$ 的最小值。Chern 类在上同调中读取，投影按前篇的正交投影。此定义无须指定 $K_0$ 等式、选择整数种子或预先给出丛秩。

**定理一。** 存在与阶数无关的明确常数 $C$，使
$$
 \boxed{\mu(n)\le u(n)\le C\mu(n).} \tag{2}
$$
对 $\mu$ 只需考虑由 12 个截面生成的秩六丛。对右侧 $u$ 的构造，也可使 $E,F$ 的秩各为六。$C$ 很大，其作用是证明统一性。证明见[生成丛与固定秩](bundles.md)和[整数投影与反交换同源](comparison.md)。

**定理二。** 固定仿射基底与总族方程，缩小 $o$ 的邻域一次。有常数 $b,D$，$D\ge2$，由[固定的有限投影和乘法表](parameter.md)读出。令
$$
 L_s=3(ms)^6,\qquad
 M(s)=b+\binom{12}6 L_s,\qquad
 \mathcal N(s)=M(s)D^{M(s)+1}.
$$
若在某个 $n\ge\mathcal N(s)$ 有满足 (1) 的生成丛，则 $\mathsf{Alg}$ 成立。因此
$$
 \boxed{\begin{aligned}
 \mathsf{Alg}\ &\Longrightarrow\ \mu(n),u(n)\ \text{均有界且最终恒定},\\
 \neg\mathsf{Alg}\ &\Longrightarrow\
 u(n)\ge\mu(n)\ge
 \left(\frac{\log(n+1)}{M(1)+(M(1)+1)\log D}\right)^{1/6}.
 \end{aligned}} \tag{3}
$$
特别地，沿任意无界阶数子列只要做到 $rt=o((\log n)^{1/6})$ 就足够。[前篇用三维子簇投影得到的丛判据](../hodge_degree/README.md)中这个指数为 $1/12$。本篇直接用六维簇上的 Plücker 坐标，方程次数不依赖 $s$。原来最小三维子簇次数 $d(n)$ 的无界分支下界仍为前篇的 $(\log(n+1))^{1/4}$，本篇没有增强那条界。

## 关键步骤

1. 生成丛先用一般截面降到秩六，再用 12 个截面生成。通过平移把行列式归一为 $\mathcal O(s)$。整个 $A_n$ 都参与这些操作。
2. 在 $A\times A=E^{12}$ 上给出带明确二幂因子的**整数** $K_0$ 对应。其核心是一条从椭圆曲线二扭点的和得到的整数平行四边形恒等式，详见[中央对应](integral.md)。这样能一次性处理任意输入丛可能带来的扭差。
3. 构造把 $\sigma$ 变成 $-\sigma$ 并把极化乘三的高斯矩阵。它在局部周期域诱导保阶变换，分离两个实种子。与已有的相对消去多项式组合，得到对所有 $n$ 成立的 (2)。
4. 由有限投影把 $A_n$ 上的截面表示成 $\mathbf P^6$ 上的多项式。对 $s\ge7$ 只需一个固定的 14 次乘法表，选出中央纤维的一组基即可将每个 Plücker 坐标的未知量数压到 $L_s$。小于七的各次另用六张固定表。保持参数方程低次，再用有效零点定理的理想幂次界得到 (3)。

## 证据范围

本稿是 `HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。承接 [H0M 任务书](../../../../research_tasks/HODGE_STAGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_V2_20260831.md)以及[前篇来源和历史作者归属](../hodge_degree/README.md)，保留两份同名稿的原有区分。未作正式领取、审查、准入或状态操作。没有判明 $\mathsf{Alg}$ 的真假，没有从有限阶相容类推得相容对象，也没有解决此例霍奇猜想。统一参数界需要给定模型的固定方程，本文没有展开 PEL 总族的全部方程或实际执行该规模的搜索。

## 有限核对

本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI verify.py | cmp verification.json -
```

[程序](verify.py)和[固定结果](verification.json)核对以下代数部分。

* 在高斯整数中逐项检查极化矩阵以及九个矩阵单位的周期变换。输出的九列乘了公分母 9。
* 对四个高斯单位的全部 $4^4$ 组逐项取 Fourier 系数，核实[交换等式 (7)](integral.md) 的两个系数均为 512。按六坐标的 $4^6$ 个选择核对转置图多项式只保留两个极端项，另核算全部 49 个特征值。反射多项式 $H_*(-234-z)$ 为奇数次，最高项系数是 $-1$。
* [统一常数 (13)](comparison.md) 的二进制长度为 34983。大整数以最短无符号大端字节串取 SHA-256，另保留多项式 $H_*$ 的全部升幂系数和 $P$ 的系数绝对值之和。
* 在 $\mathbf Z[r,s]/(r,s)^3$ 上用一张 $6\times12$ 的变形 Vandermonde 矩阵检查 924 个 Plücker 坐标和 627264 组交错关系，系数次序是 $1,r,s,r^2,rs,s^2$。再对 24 组尺度核对投影前后的变量数。此项是对表示法和计数的有限检错。

程序不能验证阿贝尔概形、相对 $K$ 理论或一般参数概形上的陈述。尤其需要独立核验反交换同源的底变换、投影前后的整数扭差和从非约化底截面到参数方程的过渡。
