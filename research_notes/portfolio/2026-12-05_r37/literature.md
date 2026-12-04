# R37 两个有限单元的文献对照

QR 计数可直接借用静态位向量的前缀秩和有序位置编码。Family129 可直接借用双向片段的四个出口关系，以及函数图上同时判定全部起点可达性的证书。前者仍须为本轮 257 个半开窗逐项核算构造和查询位成本，后者仍须把两种接纳观察纳入本轮的证书格式和检查器。两项的冻结范围见[QR 原任务](https://github.com/awdawmip/enterprise-math/blob/5ebab46f2257ff539684d3e57faf5b4ed4a0bf96/research_notes/portfolio/2026-12-04_r36/holds/factor.md)与[Family129 原任务](https://github.com/awdawmip/enterprise-math/blob/5ebab46f2257ff539684d3e57faf5b4ed4a0bf96/research_notes/portfolio/2026-12-04_r36/holds/family.md)。

## QR 的单周期 rank

对长为 \(T\) 的周期位图，\(r(i)=\sum_{0\le j<i} f(j)\)。若 \(P(x)=\lfloor x/T\rfloor r(T)+r(x\bmod T)\)，则半开窗 \([a,a+L)\) 的答案是 \(P(a+L)-P(a)\)。以下三种结构都能为这项计算提供秩接口。

| 原论文与核读位置 | 可以直接沿用的结果 | 对本轮固定账本的意义 |
| --- | --- | --- |
| Raman、Raman、Rao/Satti，ACM Transactions on Algorithms 2007，§§1、4.1 及结论 | 对长度 \(T\)、含 \(k\) 个 1 的位图，完全可索引字典能以 \(\lceil\log_2 {T\choose k}\rceil+O(T\log\log T/\log T)\) 位在 RAM 上作常数时间 rank/select。论文另一个 indexable dictionary 接口在非成员上返回 −1。 | 窗端点可能不在标记集合内，必须采用任意端点的前缀秩。信息论项针对所有大小为 \(k\) 的子集。四个由公开 \(N,M\) 确定的位图若允许从输入重新计算，各自的存储下界还取决于允许的查询工作。 [作者全文，特别是引理 4.1](https://arxiv.org/pdf/0705.0552) |
| Zhou、Andersen、Kaminsky，SEA 2013，表 1 与 §§3–4；Hough、Bhatele，SEA 2025，§3.2 式 (5)–(6) | Poppy 保留原位图，每 2048 位配 64 位 L1/L2 目录，基本块为 512 位，以 64 位机器字 POPCNT 完成块内查询。orzo 用 Elias–Fano 编码每组十个单调的二级累计计数，目录和底层位图分工明确，文中给出的 rank 目录额外开销为 2.297%。 | 本轮最长周期 225，小于 Poppy 的一个基本块。3.125% 或 2.297% 都是原布局的目录比例。有限布局须逐个数目录、尾块、对齐和字操作的位成本。 [Poppy 作者原文](https://www.cs.cmu.edu/~dongz/papers/poppy.pdf) · [orzo 原文，2025-07-15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/html/LIPIcs.SEA.2025.23/LIPIcs.SEA.2025.23.html) |
| Vigna，WSDM 2013，§§3–5；Kurpicz、Rigi-Luperti、Sanders，ESA 2026，§§1、4–5 | Vigna 将单调序列拆为定宽低位和一元高位，可保存所有命中位置用于跳过或查找。2026 年论文给任意静态位图显式构造采样树和摘要树，定理 5 按层数界定常数查询时间时附加在摘要树之上的空间。 | 前一结构可用于标记稀疏的 QR 周期。rank 需定位首个不小于查询端点的位置。后一论文的实现评测着重 select，可作多层目录的技术参照；其渐近界与机器实验均未代入这四个公开输入的位操作账。 [Vigna 作者原文](https://vigna.di.unimi.it/ftp/papers/QuasiSuccinctIndices.pdf) · [ESA 原文，2026-08-25](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.8/LIPIcs.ESA.2026.8.html) |

**有限布局例。** 取公开 \(M=225\)，令 \(c=\lceil\sqrt N\rceil\)，直接用 \(\{x^2\bmod225:0\le x<225\}\) 检查 \((c+t)^2-N\)。依次取 \(N=77,91,119,217\)，所得最短周期与单周期命中数 \((T,k)\) 依次为 \((15,2),(225,14),(75,7),(45,4)\)。若一种 Elias–Fano 布局选择 \(\ell=\lfloor\log_2(T/k)\rfloor\)，用 \(k\ell\) 位存低位，对每个高位桶用“桶内每项一个 1，再写一个 0”编码，则两串有效载荷合计 \(k\ell+k+\lceil T/2^\ell\rceil\)，分别是 **10、85、38、22 位**。这是本轮按指定终止约定的算例。完整成本还含确定 \(T,k\)、生成序列、寻桶及比较低位等工作；双方应使用相同的公开周期、预处理复用和查询流。

## Family129 的四个出口与两个接纳观察

**片段的组合。** Birget 1990 年的定理 3.1 直接给出非空相邻片段 \(u,v\) 的四个轨迹语言拼合式，左进右出式由穿过 \(u\)、零次或多次接缝往返、再穿过 \(v\) 组成。Carton 与 Dartois 在 CSL 2015 的 §2.2 用具体机器的状态对定义四种边界行为，并允许头移动 −1、0、+1；片段运行在最后一步才可到片段外。在确定性机器上，四种行为合为 \(Q\times\{L,R\}\) 上的一份部分函数。引理 5 证明按这四种行为判同给出有限指数同余。其空词把异侧连通实现为恒等、同侧为空。上述结果直接支持出口摘要和空词接线。[Birget 原文，1990，§3](https://www.numdam.org/item/ITA_1990__24_1_47_0.pdf) · [Carton–Dartois 原文，2015，特别是第 163–165 页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.160/LIPIcs.CSL.2015.160.pdf)

**任意起点的正负证书。** Chatterjee 等在 TACAS 2025 的 §3、定义 1 和命题 1 研究有限 MDP 与给定目标集。距离算子固定点同时覆盖所有状态；一个方向的不等式证明有限标签的正可达，反向不等式证明无穷标签的零可达。取唯一动作、唯一后继且转移概率为 1，再把无后继且未命中的停机配置接至非目标自环，所用距离等式就成为目标上 \(d=0\)、其余 \(d(v)=1+d(f(v))\)，其中 \(1+\infty=\infty\)。有限标签严格下降直到目标，无穷标签的后继仍为无穷。因此同一张证书可以在一个目标谓词下认证全部起点，并排除无目标循环上的伪阳性。本轮可以把正步位放进配置、把指定的首次外出结果做成终端，再选出口或接纳目标。六通道的共享字段、编码宽度、负例覆盖及篡改检测还须按本轮观察器验证。[TACAS 2025 原文，§3](https://doi.org/10.1007/978-3-031-90653-4_7)

**为什么四个出口还不够。** 取 \(Q=\{p,f\}, F=\{f\}\)。在单字 \(a\) 上让两状态原地自环，在单字 \(b\) 上让 \(p\) 原地转至 \(f\)、\(f\) 原地自环。同一台确定性机器对两个片段的四种出口关系都为空。从 \(p\) 以正步位 0 进入，只有 \(b\) 在一次实际步后命中 \(F\)。这个两状态例直接分开了经典出口等价与本轮正步接纳，说明证书还必须核验接纳目标。文献提供各自的组合及可达性定理，整份证书的具体字节数须由此次冻结格式与验证程序给出。
