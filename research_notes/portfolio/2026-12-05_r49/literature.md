# 第 49 轮文献核查

检索截止 2026 年 12 月 5 日 UTC。四个问题分别涉及有限观察的辨识成本、两种指定余类的近距素数对、不同阶数的 Jacobi 和，以及平面多值逆支上的格点计数。

## 有限观察中的两两分离

Chakraborty、Foucaud、Majumdar 和 Tale 在 ISAAC 2024 的论文及 2026 年《SIAM Journal on Discrete Mathematics》期刊版研究二元 Test Cover。给定有限集 $U$ 和允许的子集族 $\mathcal F$，所选测试需使每一对元素在至少一次成员资格询问中给出不同答案。在 ETH 下，任意实例按关联图树宽 $t$ 参数化，无法在 $2^{2^{o(t)}}\operatorname{poly}(|U|+|\mathcal F|)$ 时间内求解。这是算法运行时间下界。指定机器所需的实际询问数要由该机器的观察表确定。[期刊版](https://doi.org/10.1137/24M1692009) · [会议原文](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2024.19)

对于 Family129，让 $O_s(x)$ 表示在允许的共享接受集 $s$ 下，候选动作 $x$ 的整包输出。对任意候选对定义 $D_{xy}=\{s:O_s(x)\ne O_s(y)\}$。固定测试集 $T$ 足以辨识当且仅当 $T\cap D_{xy}\ne\varnothing$ 对所有需区分的候选对成立。若从中选出 $r$ 个两两不交且非空的 $D_{xy}$，一次询问至多命中其中一个，故固定测试至少需要 $r$ 次。此推论允许有限多值输出。拆开同一次整包会改变计费单位。自适应树各分支按仍相容的候选更新，可在不同分支使用不同测试。Türker 等的定义 3.1、3.2 给出了按输出历史选择下一动作及逐分支可执行的明确形式。[Türker 等，接受稿第 7 页起](https://eprints.whiterose.ac.uk/id/eprint/200869/1/Adaptive_Distinguishing_Set_of_NFSMs_accepted.pdf#page=7)

十三态分析作反证时假定固定成本 $f=13$、自适应深度 $d=2$。对首答未决块 $B$，一步合法后问集是 $L_B=\bigcap_{x\ne y\in B}D_{xy}$。成功首问之后若有 12 个未决块，只要其中两块共用一个合法后问，就可把整棵树展平为至多 12 次的固定试验，与假定矛盾。对二元块，上述交恰是一个分离集。由森林标签及真实迁移关系排除有序人数型 $(11,8,8)$ 是项目内的额外论证。仅这项排除仍保留排列 $(8,8,11)$。

## 指定余类的近距素数对

Lau 的《Residue Class Patterns of Consecutive Primes》于 2026 年 7 月 13 日修订，10 月 28 日刊于《Acta Arithmetica》在线版。其定理 1.5 固定无平方因子模数 $q$，给定一列简化余类，证明其下标满足特定重复次数限制的一组模式中，至少一个模式在连续素数上无限出现。推论 1.7 后的二项特例十分具体：$\varphi(q)\ge64$ 时，无限出现的有序余类对至少有 $\varphi(q)(\varphi(q)-1)/2016$ 种。该结果对可出现模式的总数取下界。这里所需的则是随 $X$ 增长的 $3,5$ 光滑模数、预先指定的两种余类，以及长度约 $\sqrt X$ 内所有素数对的规模。两者的模数、密度与间隔量词均不同。[期刊记录](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/online/116587/residue-class-patterns-of-consecutive-primes) · [定理 1.5、推论 1.7 与二项特例](https://arxiv.org/pdf/2409.12819v2#page=4)

更直接的解析输入来自 Harm 的 2026 年 5 月版本。定理 2.11 假设其无零区及零密度条件 1.1、1.2 和 $\eta_0<1/A$，控制的是所有简化余类之和 $\sum_a^*\int_X^{2X}|\Delta_\pi(u,H,q,a)|^2\,du$。一般上界含异常项 $H^2\mathcal B(X^2,q)/(X\log^2 X)$。对本题固定素支集使用既核实的无零区与密度估计后可取 $A=3,g=1$，且 $H\asymp\sqrt X$ 超过所需的 $qX^{1/3+o(1)}$。该估计允许先用 Markov 不等式筛出窗口误差小的余类，再对另一端的素数局部平移并用区间 Brun–Titchmarsh 上界，取得对锚定余类一致的控制。判定哪些完整观测含有这样的余类，还需项目内的余类纤维与窗口计数。GRH 下逐类估计有另一条路线，Harm 推论 2.10 明确使用该假设。[Harm，定理 2.11、推论 2.10](https://arxiv.org/html/2507.15334v2#S2.SS2) · [Iwaniec，定理 2](https://doi.org/10.1007/BF01405163) · [Montgomery–Vaughan，区间大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)

## 素域 Jacobi 和的多个阶数

Ahmed、Tanti、Pushp 的 2023 年期刊文在第 1 节式 (1.1)、(1.2) 列出经典傅里叶正反变换。设 $e\mid(\ell-1)$，固定阶为 $e$ 的特征 $\chi$，值在 $e$ 次单位根中。按 $\chi(v),\chi(v+1)$ 的两个标号计数得到 $A_e(i,j)$，则原文的和为 $\sum_{i,j}A_e(i,j)\zeta_e^{ri+sj}$，逆变换除以 $e^2$。两个零点必须排除，包含平凡特征时也要沿用同一零点约定。论文后续最少项计算集中于 $e=l^2,2l^2$、$l$ 为奇素数。本文用到的两个傅里叶恒等式对一般 $e$ 成立。[期刊记录](https://doi.org/10.1007/s13226-022-00256-3) · [原文第 1–2 页](https://arxiv.org/pdf/1908.04263#page=2)

在 OAI142-A 的共同辅助素数 $\ell\equiv1\bmod 12Q$ 上，$Q$ 为给定不同奇素数之积。若所有标号取自同一加性写法的乘法群商 $\lambda:\mathbb F_\ell^\times\to\mathbb Z/Q$，则 $\lambda(-1)=0$。换元 $v=-x$ 把原文的 $(v,v+1)$ 精确改成项目的 $(x,1-x)$。对 $d\mid Q$ 的表，逐格累加所有模 $d$ 相同的细格即得粗表。这是标号商映射的直接推论；如何从给定 $p,\ell$ 构造满足 $\lambda(p)=1$ 的共同标号、各输出如何进入 $\mathbb F_p$ 的扩域，以及取到合格辅助素数的代价，均须分别验证。[原项目固定稿入口](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/00-introduction.tex)

Wu、Wang、Pan 的 2026 年 9 月 15 日修订稿给出了素域 Jacobi 矩阵的行列式与一个高斯周期最小多项式系数的精确关系。其矩阵取所有非平凡指标 $1\le i,j<n$，其中 $kn=p-1$，固定一个特征生成元。该标量恒等式提供另一个可检验量，未给出全计数表的重建。Spaenlehauer 10 月 23 日发布的椭圆曲线方法区分预处理与在线找根。给定其椭圆预处理数据，在线阶段是确定性的；寻找使两条曲线群阶的最大素因子足够小的预处理数据仍是公开问题。这也说明不同算法所要求的预处理对象需逐项核对。[Jacobi 矩阵论文，§1.3](https://arxiv.org/html/2506.14316v5#S1.SS3) · [Spaenlehauer，主记录与原文](https://arxiv.org/abs/2610.32508)

## 多值逆支、曲率和库存格点

Breiding、Rose、Timme 的定理 3.6 给出区间 Krawczyk 算子的判据。对于可微的复方程组、可逆预条件矩阵 $Y$ 和区间盒 $I$，算子像包含于 $I$ 即有零点；其复盒无穷范数约定还要求 $\sqrt2\|1-Y\,\square JF(I)\|_\infty<1$ 才由该项得到唯一性。本题对实盒使用压缩映射 $x\mapsto x-Y(F(x)-z)$，在整个共同输出窗上统一证明映入自身及实诱导范数严格小于一。这样能对窗内每个 $z$ 给出该盒内唯一原像。排除其余盒中的原像、给每对逆支找到非零二阶方向导数，则是另外两步证书。[Breiding–Rose–Timme，定理 3.6 及其证明](https://arxiv.org/pdf/2011.05000#page=7)

Howard、Trifonov 的定理 1.2、1.3 针对一条正曲率的 $C^2$ 弧。设总曲率至多 $\pi$，曲率半径处处 $\rho\ge R>0$，格的基本面积为 $A$，弧长为 $L$。若 $L\le2(AR)^{1/3}$，弧上至多有两个格点；一般情形有 $\#(C\cap\Lambda)<2+L/(AR)^{1/3}$。对固定归一化弧和库存格 $\Lambda=c^{-1}\mathbb Z^2$，$A=c^{-2}$，因此精确相交有 $O(1+c^{2/3})$ 上界。量化碰撞允许读数偏移，给出的是弧的管状邻域；原定理 1.6 为管宽另设上限，涉及格的最短向量、弧长及曲率半径的上下界。使用这条定理必须把读数误差转换为同一坐标中的距离并检验管宽，再按逆支分别计数。对任意平移的固定格，这些输入量保持不变。[Howard–Trifonov，定理 1.2、1.3、1.6](https://arxiv.org/pdf/2207.09532#page=2)
