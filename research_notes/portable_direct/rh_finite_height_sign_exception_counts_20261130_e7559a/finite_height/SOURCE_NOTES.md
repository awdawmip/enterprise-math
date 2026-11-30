# 有限高度分支的外部来源与实际读取状态

检索日期：2026-11-30。以下只列实际采用的数学输入；网页检索不是证明的一部分。

## A. 有限高度 RH：Platt–Trudgian

- 作者：David Platt、Tim Trudgian。
- 论文：*The Riemann hypothesis is true up to \(3\cdot10^{12}\)*。
- 作者版：[arXiv:2004.09765](https://arxiv.org/pdf/2004.09765)。
- 发表 DOI：[10.1112/blms.12460](https://doi.org/10.1112/blms.12460)。
- 实际读取：作者 PDF，摘要和 Theorem 1；不是只读搜索摘要。
- Theorem 1 明确高度：3,000,175,332,800，覆盖最低 12,363,153,437,138 个非平凡零点；论文的严格计算使用区间算术及零点计数核验。
- 本稿只调用较小的 \(H=3\cdot10^{12}\)，由共轭对称覆盖正、负虚部。对这个高度以上的零点不作 RH 假设。
- 未读取或使用未经认证的逐零点表；本稿不重跑该论文的计算。

## B. 全部零点计数：Rosser 条款的作者论文表述

- 原始归属：Barkley Rosser，*Explicit bounds for some functions of prime numbers*，American Journal of Mathematics 63 (1941), 211–232，Theorem 19, p. 223；DOI [10.2307/2371291](https://doi.org/10.2307/2371291)。
- 实际读取并采用的完整表述：Laura Faber、Habiba Kadiri，*New bounds for \(\psi(x)\)*，作者 PDF（封面日期 June 12, 2017），Theorem 1.5，PDF 第 3 页：[作者论文](https://www.cs.uleth.ca/~kadiri/articles/New-Bounds-for-Psi-Math-Comp-Faber-Sept2013.pdf)。
- 该定理逐项列明 \(T\ge2\)、计数函数 \(N(T)\)、主项含 \(7/8\)，以及系数 0.137、0.443、1.588。本文的双边计数积分严格使用这一版本。
- 交叉读取：Dusart 的作者研究专著 *Estimations explicites en Théorie Analytique des Nombres*，Theorem 86，PDF 第 92 页，同一公式与阈值：[作者文档](https://www.unilim.fr/pages_perso/pierre.dusart/Documents/HDR_Dusart.pdf)。交叉读取不替代前一条实际采用的作者论文。
- Rosser 1941 原版扫描通过 JSTOR、Internet Archive 的本次接口未取得正文，故没有声称已直接阅读该原版。其作者原始归属与采用文本的来源明确分列。
- 本稿不使用更晚的更锐零点计数常数；旧常数已经足够认证 \(R_H<3\cdot10^{-12}\)。

## C. 真实素数平方：Dusart 的 \(\vartheta\) 双侧界

- 作者：Pierre Dusart。
- 论文：*Estimates of some functions over primes without R.H.*。
- 作者版：[arXiv:1002.0442](https://arxiv.org/pdf/1002.0442)。
- 实际读取：Theorem 5.2 的完整表格及其证明上下文；PDF 第 4–5 页。
- 采用两行：\(k=2,\eta_k=3.965,x_k=2\)；\(k=2,\eta_k=0.2,x_k=3,594,641\)。定理的阈值为严格 \(t>x_k\)。
- 本稿相应最小参数为 \(t=2000\) 和 \(t=10^7\)，均严格高于所需阈值。
- 论文采用的既有有限高度验证历史并未在本稿中重新实现；本稿同时使用的 Platt–Trudgian 已发表严格高度大于论文引言提及的前 \(10^{13}\) 个零点覆盖范围。本稿不将有限计算升级为无限 RH。

## D. 本地解析及常数依赖

- 冻结科学 Source：`26e4da82e916de0191dc55181ff70de1b92e7fdf`。
- 第 11 轮 `PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md`：同核、完整道路分解、平方主项、准确常数 \(C_T\)。
- 前驱 `LOGARITHMIC_RETURN_ENERGY.md` 第 2 节及所附前驱：无条件完整道路的绝对零点展开及 \(\sum c_\rho\) 的准确值。
- 实际读取的第 11 轮 `prime_bias_constants_certificate.json` SHA-256：`4df1492d99051c6fc30568359d4787299f16960a42c036ea24684a514167ccb8`。
- 该常数证书的数值包围本身无条件；只在把全部谱系数解释为正实质量时才需要无限 RH。本稿只对已验证的低零点作这种解释，并显式支付其余部分。
- 本轮连续初段及素数平方桥：`continuous_sign/continuous_sign_certificate.json`，SHA-256 `a59552f5269e2c90fe0c12c4ce711688d76903071893687fea4fbbcdd5911042`。其生成程序与完整连续分段核验由本轮对应分支承担，本稿只读取其严格下界并做谱支付接合。
- 本轮倍率常数：`kernel_ratio/kernel_ratio_certificate.json`，SHA-256 `32a1b7407e2673e28f597bcbcf3ae131e1b5d74fec752f30ec76f3620a1c5177`。其通用有限高度公式见 `kernel_ratio/VARIABLE_RATIO_KERNEL_AND_BIAS.md` 第 6 节。本稿只使用 \(a=16\) 这一行的严格常数区间。

## E. 新推导的归属与限度

低谱质量 \(A_H\le C_T+4\sqrt2R_H\)、高谱三点支付 \(12xR_H\)、平凡尾的有利符号、平方误差的 \(2\sqrt2\epsilon\) 支付、计数积分式 (6.1)、两段连续区间接合，是本轮正文给出的推导。外部来源仅承担所标明的输入，不替本轮结论背书。

严格区间数值由本轮纯有理证书承担。解析证明与该证书均为作者核验，不是独立 Review。
