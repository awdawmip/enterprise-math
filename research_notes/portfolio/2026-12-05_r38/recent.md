# 2023–2026 近期原文补查

检索截至 2026 年 12 月 5 日 00:01 UTC，覆盖 2023 年起公开的 arXiv 主记录及 ICALP、ESA、MFCS、SEA 相关论文。题词包括动态标记祖先、固定拓扑上的单点重标、文法压缩二进制串的前缀秩与反射位向量。以下三项直接限定本轮的模型或界。

**折半目录有更快的可构造上界。** Duyster、Kociumaka 在 ICALP 2026 定理 1.5 同时给出 rank、select 的查询时间、空间和构造时间。一个直接特例是，给定生成长 \(h\) 的二进制半串的游程直线文法，文法大小为 \(g\le h^{1-\epsilon}\)，\(\epsilon>0\) 固定。取字长 \(w=\Theta(\log h)\)、预算参数 \(M=\Theta(g\log h)\)，可用 \(O(g\log h)\) 个字和 \(O(g\log h)\) 构造时间，在 \(O(\log h/\log\log h)\) 字操作内回答前缀 rank。原定理要求 \(g\log h<Mw<h\)，上述参数对充分大的 \(h\) 满足条件。已知中心位和总重量时，反射变换只需一次半串 rank，可直接继承这个界。这补强了前文所引的 \(O(\log h)\) 基准，同时增加目录预算；四组固定短输入的逐位计价仍由实测账本给出。[ICALP 2026 原文，定理 1.5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.86/LIPIcs.ICALP.2026.86.html) · [arXiv v2，2026-05-12](https://arxiv.org/abs/2602.10864v2)

**频数查询的新困难取决于字母表。** De、Kempa 在 ESA 2026 证明，若对一般文法压缩串能以近线性于文法大小的时间、空间建立多对数查询时间的 rank 或符号出现性索引，则可在 \(O(m^2\,\mathrm{polylog}\,m)\) 时间内作两个 \(m\times m\) 布尔矩阵的乘法。其困难构造允许字母表增长；论文 §1 专门指出小字母表已有压缩空间内的快速 rank。故这个条件结果没有提高本轮二进制反射目录的下界。[ESA 2026 原文，§1、定理 1 与推论 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.143/LIPIcs.ESA.2026.143.html) · [arXiv v1，2026-07-08](https://arxiv.org/abs/2607.07366v1)

**固定树上的动态标记已有更一般的比较对象。** Amarilli、Barloy、Jachiet、Paperman 在 MFCS 2025 证明，对固定正则树语言、固定树形和对数字长 RAM，线性预处理后，单个节点换标签并更新整树的一项成员真假值可用 \(O(\log V/\log\log V)\) 时间，其中 \(V\) 为树大小。文中还显式将存在标记祖先归约到这个问题。本轮一次切换接受态对应多个物理配置标签，输出又涉及全部入口或证书。此次查到的近期原文未给这种整批修改加全表验证更快的直接保证。[MFCS 2025 原文，§§1、4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.8/LIPIcs.MFCS.2025.8.html) · [arXiv v2，2025-07-02](https://arxiv.org/abs/2504.17536v2)
