# 完整外变量、量级与校正比较

## 1. 从平方自由行恢复全部主生成元

现可使用[已证的式 (1)](README.md)。先取输入在固定二进层 $B\le Nb\le2B$，$B$ 充分大。对 $A\ge B^2$，由普通大筛对偶得 $O(AD)$。对 $B^{1+1/100}\le A\le B^2$，用[非平衡全行上界](../cubic_dense/upper.md)。具体地，前缀 $Na\le B^{1+1/200}$ 用一次原始[带任意小幂的外变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L246-L257)，选择固定足够小的损失幂。该扩张的三个主项在此较短前缀上均比 $R$ 小固定幂。余下按 $Na$ 二进分层，以固定间隔 $1/300$ 用非平衡无损界，平方代价几何求和即得 $O(R D)$。

只余 $A\le B^{1+1/100}$。每个主生成元唯一写为 $a=pq^2j^3$，$p,q$ 互素平方自由，$j$ 是主生成元，可与二者有公因子。记 $t=pq^2,\ \theta=10^{-5}$。先固定 $j$，即在系数上附加 $(b,j)=1$ 的排除。$Nt\le B^\theta$ 时，用[普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L181-L196)控制全部 $t$ 的平方和，至多 $O(BD)$。$j$ 最多 $O(A^{1/3})$ 个，合计 $O(A^{1/3}B D)$。

对其余标签取 $Np,Nq$ 的二进层 $P,Q$，$U=PQ^2$，$B^\theta\ll U\le A$。$P\le B^{9/10}$ 时用[导子矩式 (14)](poisson.md)，取 $Z=B$。恢复 $O((A/U)^{1/3})$ 个 $j$ 后，每层 $\ll B^{-\sigma} B A^{1/3}D$，分层损失可吸收。$P>B^{9/10}$ 时固定 $q$，由 (1) 及 $P\le B^{1+1/100}$，有
$$
                 P+B+(PB)^{2/3}\ll(PB)^{2/3}.
$$
对 $q$ 付 $O(Q)$，故本层代价
$$
       \ll (A/U)^{1/3}Q(PB)^{2/3}D
           = A^{1/3}B^{2/3}(P Q)^{1/3}D .
$$
对二进 $P\le A/Q^2$ 求和再对二进 $Q\ge1$ 求和，至多 $O(RD)$。

至此固定输入层得证。要恢复 $Nb\le B$ 的输入前缀，把 $Nb\le\sqrt A$ 一次以普通大筛对偶处理，见[前缀说明](bootstrap.md)。对其他二进层 $Y\ge\sqrt A/2$，$A\ll(AY)^{2/3}$，故只须合并各层的 $(AY)^{2/3}+A^{1/3}Y$，两项均按层几何求和。由输出范数的三角不等式和对层 Cauchy，得[正文式 (2)](README.md)。有界输入长度也直接由 Cauchy 和格点数处理。

### 任意非零全格频率

若将外变量扩为 $0\ne a\in\mathcal O$，保留分母在输入上的 $\chi_b(a)$，(2) 仍成立。写 $a=\zeta\lambda^i a_0$，$i\ge0$，$a_0$ 主，$\zeta$ 为单位。固定 $i,\zeta$ 后将剩余符号放进列系数，尺度 $A/3^i$。三项都含 $A$ 的严格正幂，故几何求和即可。内变量若不要求平方自由而外变量平方自由，则由 (2) 对偶得到 $O((B+R+B^{1/3}A)D)$ 的对应上界。

## 2. 最佳量级

仅在本节的 $R$ 项下界需要[冻结稿 Type I 比较](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L498-L512)。设 $A,B$ 同时趋于无穷，允许任意相对速度。行与列分别取 $[A,2A],[B,2B]$。为叙述简洁，$a,b$ 在本节涉及平方自由时均按该条件取。每层主生成元数与长度同阶。任取两条固定比例区间，同时平方自由且互素的标签对也有 $\gg AB$ 个。证明是先截断到有限个素元的局部条件，按类计数，其密度积为正，每个局部因子是 $1+O((N\rho)^{-2})$。遗漏的平方整除和共同整除按 $\sum_{N\rho>Z}(N\rho)^{-2}$ 控制，来自每个倍数的非零格点数 $O(A/N\rho)$ 等界。取固定足够大 $Z$ 即可。

由矩阵所有元素的模平方和 $\gg AB$ 和较小维数 $O(\min(A,B))$，算子范数平方 $\gg\max(A,B)$。再由互反取 $A\ge B$，用 Type I 取层变量 $b$，$B\le(AB)^{1/2}$。设 $W$ 为非负非零光滑权，紧支撑于 $(1,2)$ 且至多为一，则
$$
  \sum_b\mu^2(b)1_{B\le Nb\le 2B}
       \sum_a W(Na/A)G(ab)
       = c_*\sum_{\substack{B\le Nb\le2B\\a\ {\rm primary}}}
             \frac{\mu^2(ab)W(Na/A)}{(Na Nb)^{1/6}}
             +O((AB)^{5/6-1/100}),
 \qquad c_*=\frac{(2\pi)^{2/3}}{3\Gamma(2/3)}.
$$
内层可取全部主生成元，因为 $G(ab)$ 对非平方自由 $a$ 自动为零。主项 $\gg(AB)^{5/6}$。代入 $G(ab)=G(a)G(b)\overline{\chi_a(b)}$，两侧试探向量范数乘积 $\ll\sqrt{AB}$，故该矩阵的算子范数平方 $\gg (AB)^{2/3}$。这给出 (1) 的最佳量级。

(2) 的额外项 $A^{1/3}B$ 也必要。取平方自由输入层上 $c_b=1$，只保留 $a=j^3$ 且 $A^{1/3}\le Nj\le(2A)^{1/3}$。主生成元 $j$ 的立方互不相同。每行的和是与 $j$ 互素的输入个数。按上述正密度论证，可只取平方自由 $j$，这些行的一次和 $\gg A^{1/3}B$。由 Cauchy，平方和 $\gg A^{1/3}B^2$，再除以 $D\asymp B$ 即得所需量级。

## 3. 校正模型比较

取[正文式 (3)](README.md)的范围，在平方自由行的带权空间中，令
$$
 F_u(\beta)(a)=\sum_b\beta_b(Nb)^{iu}G(b)\overline{\chi_b(a)},\quad
 M_u(\beta)(a)=c_* \overline{G(a)}(Na)^{-1/6}
                 \sum_b\mu^2(b)\beta_b(Nb)^{iu-1/6}.
$$
写 $D_\Delta=\sum_b\mu^2(b)|\Delta_b|^2$。由 (3)
$\|F_u(\Delta)\|\ll_W R^{1/2}D_\Delta^{1/2}$。对模型的列和与行平方和分别用 Cauchy 和格点计数，也有 $\|M_u(\Delta)\|\ll_W R^{1/2}D_\Delta^{1/2}$。因而对 $J_u=F_u-M_u$，
$$
 \frac{\big|\|J_u(\beta+\Delta)\|-\|J_u(\beta)\|\big|}
             {\sqrt{\mathcal Q}}
     \ll_W \sqrt{D_\Delta/B}.
$$
只修改 $F_u$ 而固定旧模型时同样成立。这里 $\beta,\Delta$ 不需单独满足卷积、角度或大小假设。该式控制扰动前后的差，本身不估计旧模型在特定输入上的误差。
