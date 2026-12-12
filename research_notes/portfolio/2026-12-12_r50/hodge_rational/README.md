# 任意稀疏有理相位图包的一阶最小障碍秩

对 [H0P 的六维模型](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/HODGE_H0P_NONSPLIT_WEIL_BILATERAL_DEFORMATION_OBJECT_20260919.md)，[前篇第 4 节](../hodge/ranks.md)留下一个相差一维的情形。带符号重数的法向贡献逐行相消，前两相位的比值却随图改变。此时仍可**同时达到超迹方程给出的核**，包括允许第三对角方向、支撑缺项且不同平面切片没有公共图的情形。下面给出带支撑 $K_0$ 的证明。

本稿是母题 `HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM` 的知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE。结论待独立核验。沿用[前篇的模型、前驱成果及原作者归属](../hodge/README.md)，尤其用到 [EM-DVR-DEBB5E 的有理相位例子](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_hodge_rational_phase_packets_sharp_tangent_bee6ecf6.md)。本文不执行原任务的独立审查、验收或状态变更。

## 公式

设 $E=\mathbf C/\mathbf Z[i]$，$A=S_1\times S_2\times S_3$，$S_j=E_{x_j}\times E_{y_j}$。取 $d_1=d_2=1,d_3=1/q$，冻结值 $q=3$，证明也适用于有理数 $q>1$，极化需要时整体去分母。在 $A$ 上考虑[九维一阶族](../hodge/nine.md)的方向 $Z\in M_3(\mathbf C)$。对 $m\in\mathbf Q(i)$，$|m|=1$，写 $m=c/d$，$c,d$ 为互素高斯整数。设
$$
 \Gamma_m=\{(dz,cz):z\in E\},\qquad e(m)=d\bar d .
$$
任给有限支撑的整数表 $n_{uvt}$。记
$$
 Y_{uvt}=\Gamma_u\times\Gamma_v\times\Gamma_t,\quad
 B=\bigcup_{n_{uvt}\ne0}Y_{uvt},\quad
 \xi=\sum n_{uvt}[\mathcal O_{Y_{uvt}}]\in K_0^B(A).
$$
假设
$$
 \sum_{uvt} n_{uvt} e(u)e(v)e(t)\,uvt\ne0 .
 \tag{1}
$$
它只要求非零 Weil 分量，允许其他分量。令 $\delta_3=0$ 若每个 $(u,v)$ 都有 $\sum_t e(t)n_{uvt}=0$，否则令 $\delta_3=1$。

再令 $h=1$ 若存在一个 $\lambda\in\mathbf Q(i),\ |\lambda|=1$ 同时满足
$$
\begin{aligned}
 &\sum_u n_{uvt} e(u)(\lambda-v\bar u)(1,u)=0 &&\text{对每个 }v,t,\\
 &\sum_v n_{uvt} e(v)(1-\lambda u\bar v)(1,v)=0 &&\text{对每个 }u,t .
\end{aligned} \tag{2}
$$
否则 $h=0$。若存在，$\lambda$ 唯一。

**定理。** 在 $\operatorname{Perf}_B(A)$ 中所有 $[P]=\xi$ 的对象上，完整 Atiyah–Kodaira–Spencer 一阶障碍映射的最小秩为
$$
 \boxed{\min_P\operatorname{rank}\Omega_P=6+\delta_3-h.} \tag{3}
$$
存在同一个对象实现整个允许核。核中 $Z_{11},Z_{22}$ 自由，$\delta_3=0$ 时 $Z_{33}$ 自由，$h=1$ 时另有 $Z_{21}=z,Z_{12}=\lambda z$。其余坐标为零。即使把条件 $[P]=\xi$ 放宽到只指定各图的泛重数，答案也相同。

## 证明路线

1. [超迹必要条件](../hodge/trace.md)以及[其秩推论](../hodge/ranks.md)给出上述核的包含关系。由 (1)，在第一轴至少有一条线的 $\sum_u n_{uvt}e(u)u\ne0$。该线方程使非零非对角解满足 $|Z_{12}|=|Z_{21}|\ne0$，比例在 $\mathbf Q(i)$ 且唯一。其余方程等价于 (2)。$h=0$ 的达到构造已在前篇给出。
2. 设 $h=1$。把第三相位 $t$ 固定。在四维簇 $X=S_1\times S_2$ 上，[水平提升](surface.md)证明 (2) 足以在三个参数同时平方零的族上提升每张切片的**原支撑整数类**。证明用[相对群引理](relative.md)分开最低阶和最高阶两层，前一层逐行逐列消去，后一层用忘掉支撑的映射检测。若 $\delta_3=1$，与各自的第三图作外积即可。
3. 若 $\delta_3=0$，还须把切片间的一条加权关系提升到带支撑群，才能同时引入 $Z_{33}$。[关系提升](relation.md)用乘法同源的推前、导出对偶和图交的局部上同调做到这一点。只需各图通过原点，无须把第三轴补成完整直积。[第三面证明](third.md)把该面各图的提升障碍都写成原点同一剩余类的倍数，再由这条关系消去。
4. 上述步骤允许中途将 $K_0$ 有理化。最终从总平方零族到中央纤维的相对障碍群唯一可除，故整数类 $\xi$ 本身提升。取提升类的一个实际完美代表，负号用移位实现，把该代表限制回中央纤维作为 $P$。拉回到任一允许方向都提升同一个 $P$。由 [Huybrechts–Thomas，Corollary 3.4](https://arxiv.org/pdf/0805.3527v2) 即得所需障碍核。支撑始终包含在 $B$ 中，且每个有效分量的泛重数非零。

这里先选择提升类，再选择代表。结论没有指定某个预先给定的复形或图层直和可提升。只处理这个图包支撑与九维空间内的一阶问题，不给出高阶相容变形、很一般纤维上的代数化或霍奇猜想的证明。

## 同一纯 Weil 系数的四种情形

取 $m=(3+4i)/5$，前两相位按 $1,-1,i,-i,m$ 排序，第三相位按 $1,i,-1,m,-m,im,-im$ 排序。记
$$
 C=\begin{pmatrix}
 1&-3\\1&0\\-1&-3\\-1&1\\0&5
 \end{pmatrix},\qquad
 D=\begin{pmatrix}
 -6&24&-18\\9&-6&-3\\-24&36&-12\\-4&-4&8\\25&-50&25
 \end{pmatrix}.
$$
先构造 $\delta_3=0,h=1$ 的例子。令 $K_1,K_2,K_3$ 为以 $(a,b,c)$ 表示 $\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)$ 的三矩阵，依次取
$$
 (-9,-1,1),\quad (-6,-5,0),\quad (14,-1,-1).
$$
以后四项取 $K_j=k\binom{r}{1}(r,1)$，依次用 $(r,k)=(3,1),(0,-1),(-3,-1),(1,1)$。加权表为
$$
 \big(n_{uvt}e(u)e(v)e(t)\big)_{uv}
    =25\big(\operatorname{diag}(D_{\bullet j})+C K_j C^t\big)
$$
其中 $t$ 为第 $j$ 个第三相位，超过三列后将 $D$ 的对应列补零。$D$ 是前驱纯图例子，$C$ 的两列均与 $1,u,\bar u$ 三向正交。所以附加项在 27 个相位系数及 (2) 中均为零。又有 $\sum K_j=0$，故 $\delta_3=0$。各切片分别有 $23,23,22,16,16,16,16$ 个非零项，七个有效支撑之间没有公共水平图。有效项的 $v/u$ 也不恒定。

将第 4 个 $K_j$ 的系数 $k$ 从 1 改为 2 可将 $\delta_3$ 变为 1。另可将上述括号内第 1、2 张矩阵分别加上和减去 $C$ 第一列与 $(1,0,0,0,0)$ 的外积。它保持纯类和 $\delta_3$，使 $h=0$。四种图包都有非零整数泛重数表，纯类均为 $2400(U+V)$。同一纯类在不同图包泛重数约束下有三种最小秩。

| 有效图数 | $\delta_3$ | $h$ | 最小秩 | 可提升方向维数 |
|---:|---:|---:|---:|---:|
| 132 | 0 | 1 | 5 | 4 |
| 132 | 1 | 1 | 6 | 3 |
| 133 | 0 | 0 | 6 | 3 |
| 133 | 1 | 0 | 7 | 2 |

## 复算与核验重点

本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI verify.py | cmp verification.json -
```

[脚本](verify.py)从矩阵重建实际整数重数，核对 27 项、所有逐线条件、$\delta_3$ 及 $q=3,7$ 时的九方向秩。[输出](verification.json)含全部重数表。另核对参数三次链的循环余不变量维数，以及 25 个不同水平分量的交复形。后者在 $\mathbf F_{101}$ 中令 $i=10$ 做稀疏消元。单面余法复形在二次处两边的秩为 $522,4028$，和恰为 $4550$。同样的满秩和检查覆盖其余所需次数。因系数可在该素点约化，所得秩是特征零的下界，两相邻秩之和已等于中项维数。有限检查只核对这些具体代数计算。

一般证明尤其需要核验三处。第一处是带支撑符号的首层连接与对角参数项的消去。第二处是幂零相对 $K$ 理论在有限 étale 推前和对偶下的相容性。第三处是所有图交参与的特征值排除，以及从共同原点消去顶层误差。后两处确保第三参数没有依赖某个共同的水平切片。
