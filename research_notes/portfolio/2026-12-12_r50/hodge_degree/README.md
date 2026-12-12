# 判别式 $[-3]$ 的 Weil 六维簇上，次数何时足以检测泛点代数性

**每个有限阶都能实现非零 Weil 投影。** 取 [固定的九维酉型族](model.md)，在 CM 点 $o$ 把整个极大理想按 $\mathfrak m_o^{n+1}$ 截断。令 $d(n)$ 表示在该阶上实际光滑嵌入、中央纤维连通且有非零 Weil 投影的三维子簇的最小射影次数。本文证明 $d(n)$ 逐项有限，且恰有下列两种可能。

| 几何泛点的整个有理 Weil 平面 | 最小次数 |
|---|---|
| 有代数循环基 | $d(n)$ 有界，最终为常数 |
| 无非零代数投影 | $d(n)\ge c_0(\log(n+1))^{1/4}$，其中 $c_0>0$ 可由固定方程读出 |

**有限阶的充分条件。** 给定基底与总族的射影方程，可算出四次多项式 $M(d)$ 和常数 $D$。若在某个
$$
 n\ge M(d)D^{M(d)+1}
$$
能实现上述次数至多 $d$ 的嵌入，则已有几何泛点代数性。各阶可以取不同的子簇。另一个足够条件是沿无界子列把 [全局生成所需的秩与扭转次数乘积](cycles.md) 控制为 $o((\log n)^{1/12})$。

本文**没有判定这两种可能中哪一种发生**。未获得几何泛点的实际循环，未解决此例霍奇猜想。次数阈值很大，给出的是证明中的可计算函数。没有提供具体 PEL 总族射影方程或可在此规模上运行的搜索器。

## 证明分工

1. [固定九维形变族及泛点命题](model.md)。用 $f=[2]+\sigma$ 分出两条行列式。一个非零投影与其 $f^*$ 拉回就能张成有理 Weil 平面，除子代数在很一般纤维上与之分开。
2. [两个整数种子与中央 Chow 投影](primitive.md)。得到整格的一组原始基，交数矩阵 $-32 I_2$。它们在**整数** $K_0$ 中满足 $f^*$ 的同一二次方程。中央纤维上整个有理 Chow 群的投影由两条交数直接给出。
3. [相容的整数提升](nilpotent.md)。对每个中心为 $o$ 的局部 Artin 底环，证明相对 $K_0,K_{-1}$ 同伦群有与底环长度无关的消去幂 $34,22$。预选两次中央零同伦类后，用同伦纤维从同一选择给出所有有限阶上相容的整数 $K_0$ 类。
4. [光滑子簇与统一倍数](cycles.md)。每一级都能从新选的向量丛代表得到光滑嵌入。泛点有循环基当且仅当两条相容整数类的某个统一正倍数来自 $o$ 邻域的总族类。这里用迹、闭包和中央 Chow 对应，未把形式类直接当作代数对象。
5. [一阶起无条件的次数限制](lattice.md)。若 $h=m\theta$，则所有可行次数均为 $360m^3$ 的倍数，至少 $1440m^3$。关键在于三重投影时，三个局部导数的前两次外幂迹为零迫使顶形式成比例，与高斯范数在三处的赋值矛盾。
6. [低次数方程表示](projection.md) 与 [有限阶阈值](bound.md)。在线性投影中同时记录坐标和坐标立方的迹。一般投影判别式没有三重因子，故一个三次恒等式已经保证分母在正规化上可消去。这样只需 $O(d^4)$ 个未知量，每条方程的次数有统一上界。沿曲线控制特殊化后，用有效零点定理的理想幂次界推出阈值。

**需要区分的对象。** 各阶整数类相容。每阶有实际代表，所选代表及其支撑可随阶数变化。没有为同一个预先给定的中央对象构造相容的高阶对象族。尚缺的是足够小的次数增长上界，或反向证明次数确实无界。一个具体的下一步是从相对 $K$ 群的零同伦抽取有秩和扭转次数控制的实际生成丛，再用 [向量丛判据](cycles.md) 检验。

## 复算

在仓库本目录使用 Python 3.10 以上标准库运行

```sh
python3 -BI verify.py > replay.json
cmp replay.json checked.json
```

[程序](verify.py) 使用整数与高斯整数，在 12 个实微分的外代数中核对原始性、交数和两个投影的 Hermitian 配对，另核对二扭交叉项、49 个特征值、4096 个一次空间外积基向量、相对消去幂和统一乘数的位数。还在含平方零参数的多项式环中，对带一条二次分支和一条一次分支的例子核验判别式和迹恒等式，复算分母估计失效的两个局部反例。[固定输出](checked.json) 含所依赖的本地研究稿和任务来源哈希。程序限于有限恒等式。概形、谱、Chow 对应和一般投影的结论由各篇证明与所引定理承担。

## 来源和边界

本稿为 R50 知情 Driver 外部数学作者材料，EM-DVR-3EFD0A，PORTABLE。母题 `HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY`，从 H0M 的 M4 路线继续。未正式领取、审查、验收、恢复历史结果或更改任务状态。本文没有对 H0P、H0Q 或 H0R 作独立验证或集成。有关整数提升的自然性、三次等式特殊化和外部定理的使用，仍需单独核验。

* [H0M 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/HODGE_STAGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_V2_20260831.md) 与 [发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-HODGE-H0M-WEIL-SIXFOLD-SEMIREGULARITY-OBSTRUCTION-CANCELLATION/TP2-4D8C1A7E2B609F35C614.json) 指定目标。按 [历史归属记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_hodge_h0m_inert_minus_frozen_result_routing_audit.md) 分别回读以下两份同名稿。
* EM-DIRECT-6A4F21 的 [RR-3B1EAD99AF17C6142931](https://github.com/awdawmip/enterprise-math/blob/9e1b1e5753b50636d8f5c5dd50c0150fe912af7d/research_result_records/RS-HODGE-H0M-WEIL-SIXFOLD-SEMIREGULARITY-OBSTRUCTION-CANCELLATION/RR-3B1EAD99AF17C6142931.json) 与 [主稿](https://github.com/awdawmip/enterprise-math/blob/9e1b1e5753b50636d8f5c5dd50c0150fe912af7d/research_returns/HODGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_RETURN_20260831.md) 固定模型与所缺泛点对象。判别式保持的运输限制仍适用。
* EM-PFSS2R-B96E46 的 [RR-B1F69A473235F3871D5A](https://github.com/awdawmip/enterprise-math/blob/b662d3dcc34d00099db93893ad5c61ee869f08a4/research_result_records/RS-HODGE-H0M-WEIL-SIXFOLD-SEMIREGULARITY-OBSTRUCTION-CANCELLATION/RR-B1F69A473235F3871D5A.json) 与 [并行稿](https://github.com/awdawmip/enterprise-math/blob/b662d3dcc34d00099db93893ad5c61ee869f08a4/research_returns/HODGE_H0M_WEIL_SIXFOLD_SEMIREGULARITY_OBSTRUCTION_CANCELLATION_RETURN_20260831.md) 给出有理上同调投影和单个种子的充分性，保留其并行研究归属。
* 同轮另一母题的 [一阶类提升](https://github.com/awdawmip/enterprise-math/blob/ecb3ced2a374e6f0b88e01c54111d456643d45a0/research_notes/portfolio/2026-12-12_r50/hodge/nine.md)、[一阶嵌入](https://github.com/awdawmip/enterprise-math/blob/ecb3ced2a374e6f0b88e01c54111d456643d45a0/research_notes/portfolio/2026-12-12_r50/hodge/cycles.md) 及 [切向核](https://github.com/awdawmip/enterprise-math/blob/ecb3ced2a374e6f0b88e01c54111d456643d45a0/research_notes/portfolio/2026-12-12_r50/hodge/transverse.md) 提供起点。本稿另作整数种子和高阶推导。相对 Hochschild 层应直接按核与余核处理的建议来自本轮同组交流，属于作者侧研究输入。
* 外部定理为 [Cortiñas–Haesemeyer–Weibel，Definition 5.1 及 Theorem 6.1](https://arxiv.org/pdf/math/0703133v2) 和 [Kollár，Theorem 6.1](https://arxiv.org/pdf/math/9805091v1)。相关有理单参数结果可参阅 [Bloch–Esnault–Kerz，Theorem 1.2](https://arxiv.org/pdf/1310.1773v2)。

**文献检查范围。** 本轮用 arXiv 的原始摘要及版本记录核查 `Weil classes`、`abelian sixfolds` 和 `Weil type` 加 `Hodge conjecture` 等检索项。所见 [Markman 2502.03415v2](https://arxiv.org/abs/2502.03415v2) 六维定理的判别式为 $[-1]$，[2509.23403v2](https://arxiv.org/abs/2509.23403v2) 讨论分裂情形，[2509.23079v2](https://arxiv.org/abs/2509.23079v2) 的广义构造仍含半正则性条件。[Mostaed 2603.20268v1](https://arxiv.org/abs/2603.20268v1) 讨论特殊 CM 交点并保留非空性与判别式问题，[Brosnan 2609.14169v1](https://arxiv.org/abs/2609.14169v1) 给出最大退化对判别式的必要条件，[2607.18341v1](https://arxiv.org/abs/2607.18341v1) 的阿贝尔簇维数为四。此次检索未见给出此 $[-3]$ 泛点结论的定理。检索有范围限制，未据此断言完整文献状态或优先权。本文的次数二择也不以问题尚未解决为假设。
