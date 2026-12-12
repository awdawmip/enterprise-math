# 单点概率与多底子群条件的文献对照

母题 `RSA_COLLISION_COLLAPSE_PRACTICE_20260827` 的[文献任务](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_tasks/RSA_EXPONENT_COLLISION_EXTERNAL_PRIOR_ART_DUPLICATION_AUDIT_GEN2_20261012.md)只要求比对既有命题。取[原文](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_returns/RSA_EXPONENT_COLLISION_CRT_COLLAPSE_RETURN_20260827.md) `RR-2D43CCB30B906AFB6E20` 为固定对象，以下节号均指该文。知情 Driver 作者组 `EM-DVR-3EFD0A` 的补充材料，保留原作者、既有任务归属与审查状态。未作独立审查、正式结案或新颖性认定。

**主要结论**　§3 的精确概率已有直接文字依据。Abbassi–Bayle 的两个条件概率相乘给出成功概率，Leander 更早的式子已有同一几何和，但邻接文字有歧义。§6 还可与 Zhang–Xie 重述的多底 Sylow 伪素数定义直接对照。取标准的 2 主分量后，两边的子群判据完全等价。§7 中每个图的生成元组数、图的个数都有现成出处，本次未找到在原抽样和输入约定下一并写出该总概率的先前文献。

此前已读材料包括 [R1](https://github.com/awdawmip/enterprise-math/blob/dbe242097597d0495eef3ade2e155fc653ab07be/research_notes/portable_direct/2026-12-02_r1_rsa_prior_art_961e17ac.md) 的单点、全局与 Goursat 比对，[R6](https://github.com/awdawmip/enterprise-math/blob/17586abafa2739107db2006c77b272020d72f674/research_notes/portable_direct/2026-12-02_r6_rsa_prior_art_signature_goursat_e1458797.md) 的签名和图计数，以及 [Monier 印刷旁证](https://github.com/awdawmip/enterprise-math/blob/c6f364ad15484292dfa529aa76007441ef19d855/research_notes/driver/2026-12-02_rsa_prior_art_monier_printed_confirmation_7c951717.md)。本次把逐项相同、附加前提和仍未匹配的陈述分开记录。

## 分类与证据边界

| 固定对象 | 分类 | 对照范围 |
|---|---|---|
| §4 已知全局零化指数的经典推论 | `EXACT_DUPLICATE` | [Miller 1976](https://doi.org/10.1016/S0022-0000%2876%2980043-8) 引理 5，第 310 页的确定性论证保留 ERH 前提。该页依 R1，本文另核 [HAC 第 8 章](https://cacr.uwaterloo.ca/hac/about/chap8.pdf) 第 287 页注 8.5 和事实 8.6 的标准随机化背景。只对照数学成分 |
| §2 两个局部阶的 2 进赋值是否相同 | `EXACT_DUPLICATE` | [Shor 第 5 节](https://arxiv.org/pdf/quant-ph/9508027v2#page=16) 第 16 页明确写出相等条件 |
| §2、5 任给有效零化倍数，以及多个此类输入的最小公倍数约定 | `PARTIAL_ANTECEDENT` | Shor 使用确切阶。下文多底文献以同一个 $n-1$ 为前提，未见它们表述原文的一般输入约定 |
| §3 单个均匀单位的精确概率 | `EXACT_DUPLICATE` | Abbassi–Bayle 命题 4.1 和定理 5.2，另有 Ekerå 的条件计数。二者均给出完整函数，超出粗界 $1/2$ |
| §3 的几何和 | `EXACT_DUPLICATE` | Leander 引理 1 的显示式取两个局部赋值后相同。Monier 计数也含同一因子 |
| 把 Leander 邻文或 Monier 强伪素数计数直接当作 §3 完整陈述 | `PARTIAL_ANTECEDENT` | 前者存在成功和失败事件的歧义，后者另有奇部限制 |
| §6 两投影单射等价于同构图 | `EXACT_DUPLICATE` | [Bauer–Sen–Zvengrowski 定理 2.1](https://arxiv.org/pdf/1109.0024v3#page=3) 的两核平凡情形 |
| §6 在 2 主分量上检查整个生成子群 | `EXACT_DUPLICATE` | Zhang–Xie 式 (1.4) 所列条件取辅助素数 2，应用于各底的 2 主分量。等价翻译见下文 |
| §6 若直接把原底交给上述多底定义，或只比逐底签名 | `PARTIAL_ANTECEDENT` | 原底须另满足 Fermat 前提。逐底签名没有检查整个生成子群 |
| §7 每层图数和每图有序生成元组数 | `EXACT_DUPLICATE` | 分别为 Tóth 参数化和 Wall 的 Eulerian 函数的特例 |
| §7 相邻抽样模型 | `ADJACENT_METHOD` | Carrico 研究不放回选取最少个生成元并生成整个群。事件和抽样均有差别 |
| §7 当 $k\ge2$ 时，原均匀抽样、图事件及总概率的完整先例 | `NO_MATERIAL_MATCH` | 限于下面逐项核对的文献。各项可由已知出处合成，不据此主张首创 |

## 单点概率的文字证据

记 $n=PQ$，$P,Q$ 为不同奇素数，$A=v_2(P-1)$，$B=v_2(Q-1)$，$m=\min(A,B)$。为避免各文都用 $m,n,s$ 表示不同对象，以下记 $D=2^{A+B}$，$J=(4^m-1)/3$。§3 的失败事件是两个局部阶的 2 进赋值相同。

Ali Abbassi 与 Lionel Bayle 的 [Success Probability in Shor’s Algorithm，v2](https://arxiv.org/pdf/2505.00433v2) 署期 2025-06-14。第 5 页命题 4.1 给定均匀单位的偶阶概率，第 9 至 10 页定理 5.2 再以偶阶为条件讨论成功事件。取其 $\ell=2$，两个素数幂次均为 1，$s_1=A,s_2=B,s=m$，两个概率相乘为

$$
\frac{D-1}{D}\,\frac{D-J-1}{D-1}
=1-\frac{1+J}{D},\qquad
F_1=\frac{1+J}{D}=\frac{4^m+2}{3\cdot2^{A+B}} .
$$

此处只需两个条件式。另加“所取整数为单位”的概率会改变样本空间。定理 5.2 证明中 $c_i$ 全部等于同一 $2^\alpha$ 对应正深度，命题 4.1 里被排除的奇阶部分对应深度零。

[Gregor Leander，quant-ph/0208183v1](https://arxiv.org/pdf/quant-ph/0208183v1#page=1) 第 1 页引理 1 紧随两个成功条件，显示式却为 $2^{-(A+B)}(1+\sum_{j=0}^{m-1}4^j)\le 1/2$。符号按局部赋值解释时，式子给的是失败概率。例如形式上代入 $(A,B)=(1,3)$ 得 $1/8$，其补为 $7/8$。原页还重复使用 $n$ 和奇因子符号。这里仅确认显示式的代数内容，不把邻文当作无歧义的完整证明。arXiv 版本记录与页侧标记为 2002-08-29，所读 PDF 标题下另印 2018-11-10。两日期并列保留。

[Monier 1980](https://doi.org/10.1016/0304-3975%2880%2990007-9) 的计数由 [Bach–Shallue 命题 2.1](https://arxiv.org/pdf/1308.0880v1#page=4) 第 4 页直接归引。若 $n-1=2^s d$，$d$ 为奇数，取该命题的两个不同素因子情形得到
$$
(1+J)\gcd(d,P-1)\gcd(d,Q-1).
$$
其中 $(1+J)$ 是同一几何因子，但两项最大公因数限制了奇部。即使同除以 $\varphi(n)$，也不能一般地替代 §3。另核 [HAC 第 4 章](https://cacr.uwaterloo.ca/hac/about/chap4.pdf) 第 141 页例 4.31 与第 166 页的归引。

## 多底 Sylow 条件与 §6 的双向对照

[Zhenxiang Zhang 与 Ruirui Xie，Bull. Aust. Math. Soc. 81 (2010), 165–176](https://doi.org/10.1017/S0004972709000744)，第 165 至 166 页式 (1.1) 至 (1.5)。以下条件编号按第 166 页图像核对。文中将定义归给 [Browkin 2004](https://doi.org/10.1090/S0025-5718-03-01617-X) 第 2 节，其第 176 页文献 [3] 同列 [2005 勘误](https://doi.org/10.1090/S0025-5718-05-01760-6)。本次直接依据的是 2010 年重述，未推定勘误范围。

原底为单位 $b_1,\ldots,b_k$。仍写 $n-1=2^sd$，辅助素数取 2。Zhang–Xie 式 (1.4) 的三个条件可译为

1. $(1')$ 对每一底有 $b_j^{n-1}=1$。令 $a_j=b_j^d$，则 $a_j$ 的阶为 2 的幂。
2. $(2'')$ 取一个阶最大的 $a_j$，其生成的子群包含其余 $a_i$。
3. $(4'')$ 每个非平凡 $\langle a_j\rangle$ 的唯一二阶元 $c_j$ 满足 $1+c_j=0$。当 $a_j=1$ 时没有这项限制。

**先在 $(1')$ 下译回原底。** 令 $H=\langle b_1,\ldots,b_k\rangle$，$H_2$ 为其 2 主部分。$(1')$ 使 $H$ 的奇部指数整除 $d$，而奇次幂 $d$ 在 $H_2$ 上可逆，故 $\langle a_j:1\le j\le k\rangle=H_2$。$(2'')$ 恰说 $H_2$ 循环。反向用到循环 2 群的子群按包含全序，故并列最大阶也无歧义。若 $H_2\ne1$，其中每个非平凡子群都含同一个二阶元，$(4'')$ 要求它在两个局部坐标上为 $(-1,-1)$。

两投影的核若有一个非平凡，就会包含此二阶元，与该坐标为 $-1$ 矛盾。因此两个投影均单射，$H_2$ 是两像之间的同构图。反过来，任一非平凡同构图同构于循环的投影像，二阶元在两坐标上必各为该局部群的唯一二阶元，即 $-1$。由此得到 $(2'')$、$(4'')$。平凡图逐项满足条件。

**再比较无 Fermat 前提的 §6。** 在有限交换单位群的直积分解中记 $z_j$ 为 $b_j$ 的 2 主分量。则 $H_2=\langle z_1,\ldots,z_k\rangle$，因为每个元素的 2 主分量是该元素的幂。若图条件成立，$H_2$ 的阶至多为 $2^m$，且 $P,Q\equiv1\bmod 2^m$。于是每个 $z_j$ 均满足 $(1')$。反向由前段应用于 $z_j$ 即可。所以两种判据的精确字典为

$$
\text{原底满足 §6 的图条件}
\quad\Longleftrightarrow\quad
n\in\mathrm{Syl}_2\text{-}\mathrm{psp}(z_1,\ldots,z_k).
$$

右侧使用的是比较数学命题时的标准分量。这条双向翻译由本文作出，2010 年文献给出的是右端的定义。若用 $b_j$ 原样代入，右侧还要它们满足 $(1')$。重排、去掉重复底不改变任一判据，但计算有序元组的概率时保留重复。

此处也能定位逐底签名与整个子群的差别。[Sorenson–Webster 定理 2.2](https://arxiv.org/pdf/1509.00864v1#page=3) 第 3 页引 [Jaeschke 命题 1](https://doi.org/10.1090/S0025-5718-1993-1192971-8)，在平方自由及逐底 Fermat 前提下，检查的是底表上每一项的局部阶签名。这只检验个别非平凡循环子群的二阶元。Zhang–Xie 同页的另一种定义把 $(2'')$ 换为 $(3'')$，只要求 $c_j$ 的相应包含关系。当辅助素数为 2 时，$(4'')$ 已使 $c_j$ 全在 $\{1,-1\}$，故 $(3'')$ 自动成立。把 $(2'')$ 留在式 (1.4) 才检查了整个子群，差异也见固定原文 §5 的严格性例证。

## §7 计数的两个直接出处

[Tóth，arXiv:1312.1485v3](https://arxiv.org/pdf/1312.1485v3#page=2) 第 2 页命题 2.1 与式 (2)、(3)，第 3 页定理 3.1，按此 PDF 首页为 1 计。这里把 R6 的页码进一步校准。取其参数 $a=c=2^t$，$b=d=1$，可选参数 $\ell$ 的个数即 $\varphi(2^t)$。这给出阶 $2^t$ 的同构图数。

[G. E. Wall，J. Austral. Math. Soc. 2 (1961), 35–59](https://doi.org/10.1017/S1446788700026367) 第 36 页式 (1.3) 用生成子群划分全部有序元组，第 39 页式 (3.4) 指出如何代值。第 40 页式 (4.1) 对阶 $p^t$、最少生成元个数为 $r$ 的群给出 Eulerian 多项式
$$
x^{t-r}\prod_{i=0}^{r-1}(x-p^i).
$$
对一个非平凡图取 $p=2,r=1,x=2^k$，所得有序生成元组数就是 $2^{(t-1)k}(2^k-1)$。平凡图只有一个全单位元组。另见 [Shala，式 (1.1)](https://arxiv.org/pdf/2112.13766v6#page=1) 的概率表述。[Carrico，第 431 页定理 1](https://doi.org/10.2140/involve.2013.6.431) 则限定最少生成元数和不放回抽样。

因此 §7 原式能逐项注明来源。在 $k$ 个独立均匀单位、有序且可重复的约定下，2 主分量在阶为 $D$ 的直积中独立均匀，式为
$$
F_k^{\rm agg}
=\frac{1+\sum_{t=1}^{m}\varphi(2^t)
      \big(2^{tk}-2^{(t-1)k}\big)}{D^k}.
$$
每个元组生成的子群唯一，先按生成子群划分，不按可能包含该元组的所有图累计。Wall 的式 (4.2) 是对全部子群求和，Tóth 没有施加这套抽样，Zhang–Xie 也未在其定义中给出该联合概率。若改成在满足 $(1')$ 的原底中均匀抽样，每个局部 2 主分量可选数会变成 $2^{\min(A,s)}$ 和 $2^{\min(B,s)}$，不能照搬分母。上述可拼合的来源与单篇完整命中分别列级。

## 单点计数的版本核对

[历史清单](history.json)记录 GitHub 中 `ekera/sfa` 的 `sfa-success-probability.sage`，用 `search_commits` 在该库空查询取前 60 项，返回 16 项。[两端比较](https://github.com/ekera/sfa/compare/9fa70772486fe69f3e1958e2bf5530fb7548fe1d...731f8b1dd077115586ac26b0e5354a829a5f071f) 的共同基点为前端，后端超前 15、落后 0。逐提交读取该路径，得到 7 个不同文件对象。这里只核对公开文本，未运行外部程序。

| 清单端点的 GitHub 时间 UTC | 深度质量函数 | 同深度乘积和 |
|---|---|---|
| 2022-03-29 14:52:47 | [167–174](https://github.com/ekera/sfa/blob/9fa70772486fe69f3e1958e2bf5530fb7548fe1d/sfa-success-probability.sage#L167-L174) | [191–198](https://github.com/ekera/sfa/blob/9fa70772486fe69f3e1958e2bf5530fb7548fe1d/sfa-success-probability.sage#L191-L198) |
| 2026-05-03 08:25:17 | [167–174](https://github.com/ekera/sfa/blob/731f8b1dd077115586ac26b0e5354a829a5f071f/sfa-success-probability.sage#L167-L174) | [187–194](https://github.com/ekera/sfa/blob/731f8b1dd077115586ac26b0e5354a829a5f071f/sfa-success-probability.sage#L187-L194) |

行号为原始文件从 1 开始的闭区间，替代 R1 的浏览器显示行号。按上表两列顺序拼接各自窗口，删除 ASCII 空白后 16 份均为 338 字节，SHA-256 相同。时间来自 Git 记录，不推断首次公开日期。

读数时应以实际质量函数为准。对阶 $2^A$ 的局部 2 群，深度零质量为 $2^{-A}$，深度 $t=1,\ldots,A$ 质量为 $2^{t-1-A}$。质量总和为 1，故不能把这些条目读成整除的累积概率。两边逐深度相乘再求和得到 $(1+J)/D$，即源码中 `bad_elements / phi` 的条件比例。程序最后给出的总成功概率还计入了非单位。

## 检索和复核范围

检索于 2026-12-12 UTC，上海时间 12 月 13 日凌晨。[检索记录](queries.json)列出 Crossref 的请求、按返回顺序保留的 DOI、arXiv 的查询和版本号，以及 OpenAlex 受限请求。Crossref 共 49 条不同检索式、50 页，含一条重复和 5 次限流后成功的重试。740 条记录按 DOI 忽略大小写去重为 537 条。arXiv 共 8 条检索式、9 页、40 个不同版本号。OpenAlex 的 6 条搜索、4 条被引查询返回 429，不计作阴性结果，按 DOI 查元数据仍可用。检索排名可能变化，条目数不表示通读篇数。[13 份主要 PDF 的摘要值和页码](pdf.json)供对照，未转载原文件。

- Miller 原文此次访问受限，相关页依 R1。Monier 与 Jaeschke 的原刊正文、Browkin 原文及勘误、[Zhang 2006](https://doi.org/10.1090/S0025-5718-05-01775-8) 原文未在本次直接核到。对应判断使用上列能定位的重述。
- [Zawadzki 2010](https://doi.org/10.1142/S0219749910006940) 本次只见摘要，摘要所述偶阶概率缺少条件概率的第二项，不据此排除全文有其他结果。[Roldan 等的会议记录](https://doi.org/10.29327/9786527230427-1.1564799) 在出版页标为 2026-12-07，所链 PDF 返回 403。仅凭题名无法判定内容或早期版本。arXiv 查询 `ax3` 中 `2510.06271v2` 的版本化 PDF 返回 404，未据摘要采信结论。
- 本次只核出处，不涉及碰撞生成、实现或复杂度改进。**限定检索未命中不能证明新颖性。** 若后续补到同样抽样和输入约定的直接出处，应只更新对应分类。

在本目录用 Python 3.10 以上标准库运行下式。程序离线读取清单，核对查询参数、条目数字、关键版本及摘要格式。

```sh
python3 -BI verify.py | cmp summary.json -
```

[程序](verify.py)若另给 `--archive DIR`，还会逐个核验 13 份 PDF 的 SHA-256、7 个源码文件的 Git blob SHA-1 及两窗口的归一化摘要。该目录只需按 `pdf.json` 的 `id.pdf` 和 `history.json` 的 `blob` 命名。本次已对本地只读字节作此复核，见[含外部字节的结果](with_archive.json)。默认模式返回 [summary.json](summary.json)，其中 `checked_external_bytes` 为假。两种模式均不联网，也不执行被核对的文件。摘要相同只说明字节一致，文献释义仍须逐页比对。
