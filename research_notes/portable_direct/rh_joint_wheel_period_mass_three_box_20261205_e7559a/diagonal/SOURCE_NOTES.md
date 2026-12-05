# 主来源与本轮新推导的边界

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。

## 1. Hooley 原文实际读取

C. Hooley, *On the Barban–Davenport–Halberstam theorem: XIII*,
Acta Arithmetica 94 (2000), 53–86，DOI：

<https://doi.org/10.4064/aa-94-1-53-86>

出版方入口：

<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/94/1/111886/on-the-barban-davenport-halberstam-theorem-xiii>

实际成功读取的数学文献馆原文入口：

<https://matwbn.icm.edu.pl/ksiazki/aa/aa94/aa9414.pdf#page=13>

不带页片段的首次直接请求未成功；经检索所得页片段入口可以读取完整正文。
本轮读取的是检索工具提供的原文全文文本，共2136行；没有下载一个本地 PDF，
本文件是读取记录及推导范围说明，不冒充原文正文。

定向读过 §3 的式(33)、(34)、(36)–(38)、(43)–(54)，以及 p.66 的 Lemma 2。
特别核查了式(45)的内外和、式(49)–(53)的截断 Perron 费用、
其对互素参数 k 的因子、\(T=\exp(A\sqrt{\log x})\) 和
\(\beta=a/\log T\) 的选择，以及高频尾。

原 Lemma 2 只直接陈述全体 \(L_R(n)^2\) 的无条件均值。
它本身没有直接给出本轮需要的互素平方均值。因此本轮没有把 Lemma 2 的结论
仅加一个互素条件就当成已有定理。

## 2. Euler 因子的处理

前驱已经记录 Hooley 式(48)相关打印因子的修正。
本轮主证明直接从 Dirichlet Euler 乘积重新推导正确公式：奇素数去除因子须取逆，
素数2单独拆分为两个准确有界分支。随后逐素数比较得到
\(\prod_{p\mid k}(1+p^{-3/4})\) 的一致费用。

因此内层参数从 \(\rho v\) 变成 \(\rho vW\) 时，W 的因子有完整来源；
并未假设 k 有一个未写出的大小上限。原文 Perron 截断误差取绝对值后不需要互素条件，
其余 Euler 因子的界对所有整数 k 一致。

## 3. 本轮新证明的内容

以下内容在本轮主稿自包含推导，不能记成 Hooley 原文已经陈述：

1. 互素平方的准确 Dirichlet 级数
   \(\zeta(s)\Pi_W(s)Q_W(s)\)。
2. \(Q_W\) 的近线界及 \(\mathfrak s(W)^3\) 的完整轮积费用。
3. 原 \(\Omega_x^2\) 的两次分部积分衰减，以及平滑移线替代无平滑 Tauberian 步骤。
4. 对任意固定多项式大小 W 的一致吸收界。
5. 原真实连续对角、准确轮积损失及实际合数非对角的有符号渐近。

周期均值、单素数短乘法区间公式、绝对卷积界、有限除数分散表达和其统一余项
都由准确有限代数或绝对收敛的初等乘法卷积证明，不需要新的外部零点事实。

## 4. 复用的固定前驱

* Round17 Source `ff0bc590165c4e3859a48123c66cb1131a02ab4c`：真实合数块、真实对角定义和原核平方矩。
* 第16轮 `arithmetic/RAMANUJAN_LATTICE_ENERGY_AND_FOUR_FIFTHS.md` 与 `SOURCE_NOTES.md`：经典权归一化、原普通素数项的显式分部积分费用。
* root 本轮 `arithmetic/JOINT_WHEEL_FREQUENCIES.md`：联合源频率的准确能量支付。

本分支没有新的素数对数或 ζ 零点查询。有限周期证书不数值化 Hooley 的常数与起点，
也不把这些解析渐近式当成实际有限正性的新端点。
