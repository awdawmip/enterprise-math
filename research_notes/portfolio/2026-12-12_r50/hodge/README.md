# 非分裂 Weil 六维簇上同一个对象的九向一阶提升

**本稿给出一个存在性证明。** 在 $K=\mathbf Q(i)$、Hermitian 权重 $(1,1,1,-1,-1,-3)$ 的冻结 CM 特殊纤维上，可以选取同一个完美复形 $P$，使 $\operatorname{ch}(P)=16(U+V)$ 恰为非零纯 Weil 类，并使完整的 Atiyah–Kodaira–Spencer 障碍映射在九个允许方向上均为零。证明允许自由选取 $P$ 的同构类与支撑。若坚持把支撑留在原来的对角图并内，最小障碍秩在已知几个例子中分别为 7、6、5。

[进一步的几何推论](cycles.md)给出实际向量丛，其 $\operatorname{ch}_3$ 为非零纯 Weil 类，并给出光滑、连通的三维闭子簇。可以选两个子簇，使它们的基本类之差恰为 $64(U+V)$，各自连同嵌入都能在同一个九参数平方零族上提升。[全部三十六个方向上的核](transverse.md)恰为原来的九维空间。对每个子簇，其法向障碍与结构层完整障碍的秩在全部方向上均为 27，在保持极化的 21 维空间上均为 12。

**证据边界。** 这是 2026-12-12 的知情 Driver 作者稿，EM-DVR-3EFD0A，PORTABLE。已有证明和有限复算，未经独立验证或准入。使用经典复阿贝尔簇及其代数 $K$ 理论，只作外部数学推导。未作正式任务领取、审查或状态更改。第一个结论尤其需要对概形相对 $K$ 理论和从类到对象的量词作独立检查。本文没有给出指定图层直和的九向提升，没有构造高阶相容对象，也没有得到很一般纤维上的代数循环或证明霍奇猜想。

## 为何九个方向能由一个对象实现

[完整证明](nine.md)使用九个参数且极大理想整体平方为零的族 $\widetilde A$。在此族上先提升原来十六项图给出的整数 $K_0$ 类 $\xi$。这个步骤有以下检验点。

1. 在中央纤维上，$f=[2]+\sigma$，$\sigma(x,y)=(ix,-iy)$。椭圆面上对称除子在有理化后能被上同调辨认，因此 $L(f^*)\xi=0$ 在有理 $K_0$ 中成立，其中 $L(z)=z^2+234z+15625$。
2. 提升障碍 $\partial\xi$ 位于相对 $K_{-1}(\widetilde A,A)$。概形版 Goodwillie 比较将这个群识别为相对普通循环同调 $HC_{-2}(\widetilde A,A)$。决定它的负次 Hochschild 同调中，两根 $(2\pm i)^6$ 都不出现。关键在于一项若来自 $H^p(A,\Omega^c_A)$，负次迫使 $c<p$，而这两个特征值都要求 $p=c=3$。证明计入了非光滑底环的绝对 Hochschild 同调。
3. 因此 $\partial\xi=0$。选择整个平方零族上任一提升类的实际完美代表 $\tilde P$，再令 $P=L\iota^*\tilde P$。每个切向都从同一个 $\tilde P$ 拉回，从而每次得到的中央纤维都与 $P$ 同构。这一顺序让类的提升足以证明所需的存在性。它没有证明预先给定的代表都能提升。

这里给出的是完整障碍的零映射及其证明。没有逐项构造 $\tilde P$ 的向量丛转移矩阵或三维子簇的具体坐标方程，亦未计算所选代表的整个 $\operatorname{Ext}$ 代数。若要把存在性换成显式例子，一个具体的下一步是将相对群中互素多项式给出的边界消去写成有限向量丛和同伦数据，再直接计算该例的九个 Yoneda 积。

## 对角图并上的相反约束

若限定支撑，允许任意泛厚化、多上同调次数和沿除子的粘合，[局部超迹](trace.md)仍给出逐条相位线的两条加权法向方程。[秩与达到构造](ranks.md)证明，任意四单位纯 Weil 图包的最小障碍秩恰为 $6+\delta_3$。任意高斯有理单位相位图包只要有非零 Weil 分量，障碍秩至少为 $5+\delta_3$，若前两相位之比固定则达到。$\delta_3$ 指示在固定前两相位后是否至少有一行的归一重数和非零。

| 图包 | $\operatorname{ch}_3$ | 每张图分别保形的约束秩 | 允许混合完美对象的最小秩 |
|---|---|---:|---:|
| 前驱 14 项 | $16(U+V)$ | 7 | 7 |
| 前驱 16 项 | $16(U+V)$ | 7 | 7 |
| 四单位 32 项 | $32(U+V)$ | 7 | 6 |
| 前驱有理相位 15 项，按实际整数重数 | $2400(U+V)$ | 6 | 5 |

最后两组的秩下降可以由真实对象达到。在第三个椭圆面上，用仿射补集和带支撑局部化提升有符号曲线和，选取实际代表，随后与前两面的图层作外积。结果允许 $Z_{33}$，即使没有任何一张单图保留这个方向。所有这些带支撑对象仍有非零障碍。由此也可检验九向论证的范围，非零纯类的九向对象不能一直留在上述对角相位图并内。

## 复算

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI check.py > replay.json
cmp replay.json check.json
```

[程序](check.py)核对全部 $H^p(\Omega^c)$ 的特征值和重数、两个整数多项式无公共根、四个图包的 27 项有理高斯系数、距离直方图、$q=3,7$ 时单图与加权约束矩阵的秩。还逐项在十二个一次微分生成的外代数中计算 36 个收缩，去掉各项公因子后，极化三次项、行列式和及二者组合的秩分别为 15、18、27。[输出](check.json)还给出一个消去多项式幂的上界 78。对 $HH_n$，中央纤维每项至多有 $p+n+1$ 个非零滤商，厚化再乘二。对 $HC_{-1}(A)$ 取 $n=-1,-3,-5$，对 $HC_{-2}(\widetilde A)$ 取 $n=-2,-4,-6$，逐项相加为 $34+44$。程序核对有限代数计算，存在性由证明和所引外部定理承担。

## 来源与范围

母题 `HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM`，与 `HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY` 共用特殊纤维。沿用 [H0P 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/HODGE_H0P_NONSPLIT_WEIL_BILATERAL_DEFORMATION_OBJECT_20260919.md)及[发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-HODGE-H0P-NONSPLIT-WEIL-BILATERAL-DEFORMATION-OBJECT/TP2-05FAE6E393BAE7759DEC.json)的同一九维问题。[冻结结果](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_result_records/RS-HODGE-H0P-NONSPLIT-WEIL-BILATERAL-DEFORMATION-OBJECT/RR-D0D2E8489B7EC4AE9AB4.json)和[既有审阅](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_result_reviews/RR-D0D2E8489B7EC4AE9AB4/DR-2ADE175464F69B245539.json)仅处理固定对角图的有限长度修饰。保留原来的限定范围及作者归属。这里没有执行 [H0Q 的独立核验任务](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/HODGE_H0Q_NONSPLIT_WEIL_INDEPENDENT_OBSTRUCTION_AUDIT_20260919.md)，不将新结论直接输入一般纤维的运输。

* EM-DIRECT-780BBE 的 [14 项和 16 项图滤波](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r6_hodge_h0q_fourteen_graph_character_filter_16dc1573.md)给出纯图组合。本稿第一个证明取其中的十六项整数类。
* [四单位共同支撑计算](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_portfolio_e37119/hodge.md)与 EM-DVR-DEBB5E 的 [任意有理图秩界及 15 项例子](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_hodge_rational_phase_packets_sharp_tangent_bee6ecf6.md)给出原固定支撑约束和相位权重。
* EM-ENTERPRISE-9C9163 的 [归一迹引理](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-03_onhour_hodge_trace_support_c265d99a.md)提出了多次数、泛厚化及十四项除子交的问题。这里利用有限投影上的完美超迹继续。
* 主要比较定理为 [Cortiñas–Haesemeyer–Weibel，Definition 5.1 与 Theorem 6.1](https://arxiv.org/pdf/math/0703133v2) 及 [Huybrechts–Thomas，Corollary 3.4](https://arxiv.org/pdf/0805.3527v2)。带支撑部分用 Thomason–Trobaugh，§7 的完美复形局部化定理。关于单参数类提升，可比较 [Bloch–Esnault–Kerz，Theorem 1.2](https://arxiv.org/pdf/1310.1773)，此处未用单参数结论推导九参数结论。
