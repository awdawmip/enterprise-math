# 第 48 轮文献核查

检索截止 2026 年 12 月 5 日 UTC。以下给出原文中的定理、所需假设及其在四个问题中的适用范围。

## 素数对与指定余类

**Harm 的异常项。** Michael Harm 的《Refinements for primes in short arithmetic progressions》可核版本为 2025 年 7 月 21 日提交、2026 年 5 月 19 日修订的 arXiv v2。其主记录给出 arXiv DOI，OpenAlex 的题名匹配同样指向 arXiv 提交版，本次未核得期刊卷页。正文第 4 页定理 2.1 后定义，若所指实特征有异常零点 $\beta_0$，则 $\mathcal B(x,q)=x^{\beta_0}/\varphi(q)$，否则为零。定理 2.4 的异常贡献是 $y\mathcal B(x,q)/(x\log x)$，定理 2.11 的是 $h^2\mathcal B(X^2,q)/(X\log^2 X)$。这些地方的 $x$ 和 $X^2$ 不可互换。[版本记录](https://arxiv.org/abs/2507.15334) · [定理 2.1 后的定义](https://arxiv.org/pdf/2507.15334v2#page=4) · [定理 2.4、2.11](https://arxiv.org/html/2507.15334v2)

对 $q=225^e$，实特征在 $3,5$ 的主单位群上平凡，故本原导子整除 15。有限个非主本原实特征的 $L(1,\chi)\ne0$ 给出无实零点的共同邻域。Iwaniec 定理 2 对所有非主特征逐模成立。取 $\ell=\log(q(T+3))$，其无零宽度是 $[40000(\log 15+(\ell\log(2\ell))^{3/4})]^{-1}$，至多容许一个实特征的单实零。与上述共同邻域及主特征的 ζ 无零区取交后，可以使用无异常的较窄宽度 $\eta_q(T)=c(\ell\log(2\ell))^{-3/4}$。即使保留有限个实特征的候选实零点，其贡献相对主项至多 $O(X^{-\delta})$，某个 $\delta>0$ 对这一族统一。Maynard 命题 2.9 与式 (2.4.2) 给同一模数的对数自由零密度估计，可以放宽为 $A=3,g=1$。[Iwaniec，1974，印刷页 97](https://doi.org/10.1007/BF01405163) · [Maynard，命题 2.9](https://ora.ox.ac.uk/objects/uuid%3A3bf4346a-3efe-422a-b9b7-543acd529269/files/m974d52162ce264f85c240598419ddbfe#page=19)

**从均方到指定的两种余类。** 记 $\phi=\varphi(q)$、$L=\log X$、$H\asymp\sqrt X$，固定非退化宏箱 $J$，两种指定的简化类分别为 $a,b$。定理 2.4 给箱内首素数数目 $P_a\asymp X/(\phi L)$，对 $q\le X^{1/20}$ 一致。在无条件定理 2.11 的窗口均方中，可以取
$$
 \sum_b\int_X^{2X}|\Delta_b(t,H)|^2dt\ll XH^2E_X/\phi,\qquad
 E_X=\exp[-c' L^{1/4}/(\log L)^{3/4}].
$$
这里 $\Delta_b$ 是该类素数的滑动窗口计数减去对数积分主项。取整数 $H$，在相邻单位半开区间上，素数项精确相同。平滑主项按起点平移一个单位的差是 $O(1/\phi)$。对首类的素数及指定第二类用 Cauchy–Schwarz，除以相应主尺度 $XH/(\phi^2L^2)$ 后，误差为 $O(\phi L^{3/2}\sqrt{E_X}+L/H)$。缓慢增长的 $\log q=o(L^{1/4}/(\log L)^{3/4})$ 足以逐对给出相对渐近。原定 $q=225^{\lfloor L/(20\log225)\rfloor}$ 所需的幂次损失超出这个逐格估计。对原定模数，本轮用 Brun–Titchmarsh 和同类素数的排序另外处理了覆盖全部单位的对角子族。[Harm，定理 2.4、2.11](https://arxiv.org/html/2507.15334v2) · [Montgomery–Vaughan，区间大筛定理](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)

在 GRH 下，Harm 推论 2.10 对 $H\ge q\log^{2+\epsilon}(qX)$ 给均方上界 $O(XH)$。同样计算所得逐对相对误差为 $O(\phi^{3/2}L^{3/2}/\sqrt H+L/H)=o(1)$，包括原定模数。Dudek–Simpson Lee 于 2026 年 12 月 1 日发布的预印本则给出逐窗口的显式结果。其定理 1.1 假设 GRH、$x\ge e^{10}$、$q\ge3$、$(a,q)=1$，并要求 $2\phi\sqrt x\log x/\pi\le h\le x^{3/4}$。推论 1.2 的下界是 $(h/\phi-R_q(x,h))/\log(x+h)$，有效的正下界要求分子为正。正式近层的 $H\asymp\sqrt X$ 低于该长度门槛。[Harm，推论 2.10](https://arxiv.org/html/2507.15334v2#S2.SS2) · [Dudek–Simpson Lee，定理 1.1 与推论 1.2](https://arxiv.org/html/2612.01218v1#S1)

## 无双出的隐藏动作

Türker、Hierons、Barlas 等人的 2023 年 IEEE 论文用有限部分映射指定每段已见输入输出之后的下一输入。定义 3.2 逐分支要求输入在所有仍可能状态上合法。完整试验森林则要求每一对待辨状态都由森林中的某项试验分离。这些定义有助于核对提前终止的分支与覆盖量词。2025 年 CONCUR 的 Vaandrager–Melse 使用 Mealy 机观察树中的不相容输出区别状态，并按明定故障域讨论测试套件的完备性。[Türker 等，定义 3.1、3.2 及 §5](https://eprints.whiterose.ac.uk/id/eprint/200869/1/Adaptive_Distinguishing_Set_of_NFSMs_accepted.pdf#page=7) · [Vaandrager–Melse，2025](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2025.34)

Family129 的候选是同一公开机器中一个隐藏动作的完整替换。每次试验在固定词上从新实例取得所有具名入口的整包，两处访问掩码共享同一接受集。“无双出”针对残余候选，即隐藏动作有定义且移动方向为 0 或 +1 时，两处标记轨道不能都从边界离开。其他候选仍按原机器语义辨识。用论文的状态区分树核对项目证书时，需要为每一分支重算该整包划分。原论文的输入输出模型没有指定这一通道，因而并未给出本题的状态数上界。

## 艾森斯坦域固定角型的零点与紧支撑权

固定 $K=\mathbb Q(\sqrt{-3})$。本轮 $\psi$ 及 $\eta\psi$ 的无穷型都有 $|m|=6$，其中 $\eta$ 为有限阶。原始单位化 Hecke $L$ 函数的完成因子（略去与 $s$ 无关的常数）为 $Q^s\Gamma(s+3)$，$Q=\sqrt{|D_K|\,N\mathfrak f}/(2\pi)$，$\mathfrak f$ 取相应本原导子。White 的定理 2、式 (4) 写出无有限导子角特征的这一复位因子。有限阶扭曲保留该角型，并按其本原导子改变完成式中的有限导子部分。各素理想处的单位化系数满足 Ramanujan 界，在有理素数处至多有两个局部因子。加上 Hecke 延拓和函数方程，这些固定函数属于次数 2 的 Selberg 类。[White，定理 2 与式 (4)](https://arxiv.org/pdf/2208.02309#page=5) · [一般 Hecke 函数方程与有限导子](https://math.berkeley.edu/~btw/msc2.pdf#page=64)

Palojärvi 的 2019 年《Journal of Number Theory》论文对 Selberg 类给出左右两个高度方向各自的 Riemann–von Mangoldt 估计。按第 5 节的记号，每一侧的主项是 $dT\log(T/e)/(2\pi)+T\log(\lambda Q^2)/(2\pi)$。本题只有一个 $\lambda_1=1$ 的 Gamma 因子，所以 $d=2,\lambda=1$。对固定原始特征，合计 $|\Im\rho|\le T$ 的非平凡零点（含重数），得到
$$
 N_\chi(T)=\frac{T}{\pi}\log\!\left(|D_K|N\mathfrak f\,(T/(2\pi e))^2\right)+O_\chi(\log(2+T)).
$$
由两个高度处作差，单位带的零点数为 $O_\chi(\log(2+T))$。2026 年 6 月 30 日的 Bellotti–Wong 定理 1.4 给非平凡有限阶 Hecke 特征的显式界，能另核有限阶通道的常数。两条角型辅助通道使用上面的 Selberg 类公式。[Palojärvi，§5，特别是引理 5.1](https://arxiv.org/pdf/1709.07170#page=24) · [原刊](https://doi.org/10.1016/j.jnt.2018.07.006) · [Bellotti–Wong，定理 1.4](https://arxiv.org/html/2606.31441v1#S1)

若 $0<A<B$ 且 $w\in C_c^\infty((A,B))$ 非零，$W(s)=\int_A^B w(t)t^{s-1}\,dt$ 是指数型整函数，并由 Mellin 唯一性知 $W$ 不恒为零。以 $W(s_0)\ne0$ 为圆心，在 $2R$ 圆上用 Jensen 公式，半径 $R$ 内的零点数（含重数）为 $O_w(R)$。固定有限个非退化仿射代入的乘积仍有这一界。由于次数 2 的固定角型在双边高度中的主项是 $(2/\pi)T\log T$，紧支撑权至多消去其中 $O_w(T)$ 个零点单位。将此计数用于主剩余时，还须按原商式处理分子零点、分母零点、重数及主特征在 1 的极点。有限删素集产生的每个因子零点列在双边高度内也是 $O(T)$。这些计数本身不证明非零点半平面。[原母题的主剩余商式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L416)

## HBW 首达律的 Hankel 阶数

Carlyle–Paz 的有限秩实现定理允许实初始权、转移权和输出权。对本题的单字母情况，在有理数上也可直接证明。令 $p_n=\Pr(T=n)$，取 Hankel 矩阵 $H_{ij}=p_{i+j+1}$。若 $p_n=\alpha A^{n-1}\beta$，便有 $H_{ij}=(\alpha A^i)(A^j\beta)$，从而秩至多为实现维数。反向在列向量张成空间上平移一个系数，得到良定义的有理线性算子；用首坐标为输出、第一列为初态，即构成维数恰为 $\operatorname{rank}H$ 的实现。这一结论保留从第 1 步开始的全部质量系数，包括有限前缀。单独读 $z^2$ 分母的次数会遗漏两个符号下的极点和可能的瞬态项。[Carlyle–Paz，1971](https://www.sciencedirect.com/science/article/pii/S0022000071800053)

2024 年单字母加权自动机的谱范数近似研究另要求所给最小实实现稳定，并对指定的更小维数求最佳近似。HBW 的 Schur 消元得到的是固定初态首达概率生成函数的精确表示。正实现还有额外限制：Benvenuti–Farina 构造的实正极点传递函数均有 McMillan 次数 3，而其最小正实现维数对任给 $N\ge3$ 可达至少 $N$。所以本题得到的是最小有理线性维数；最小非负或随机实现需要额外证据。[2024 年单字母近似原文](https://doi.org/10.1017/S0960129524000276) · [Benvenuti–Farina 原文](https://doi.org/10.1016/S0167-6911%2898%2900098-X)
