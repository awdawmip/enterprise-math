# 高斯累计指数分支来源与范围

日期：2026-12-03（UTC）。

## 接续的项目输入

- Round15 Source：`c613a8406ae602098475ec5e7b92d95db848271c`。
- 原固定核的绝对零点展开、\(G=T-K+Q\)、准确道路值1的谱质量常数。
- 已核对的 Dusart 第一组 theta 界，及原 G 的全局 Lipschitz 常数48。
- Round15 的未取得边缘报告明确区分真实 G 与抽象 Fejér 模型，且只给累计
  limsup 指数；本稿在同一实际原 G 上证明累计完整极限。

## 本轮打开的主来源

1. Jan-Christoph Schlage-Puchta, *Oscillations of the error term in the prime
   number theorem*，作者存档：
   <https://www.ipv.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Struktur/Lehrstuehle/Algebra/papers/Oscillations.pdf>。
   本轮读到其 Theorem 3 及高斯/幂和证明。它研究 psi−x 的无符号振荡，
   不是本稿原 G 定理的直接输入。本稿采用有限 Gram，不引用该文的
   幂和数值常数或其针对 zeta 零点“暴露”的引理。

2. Szilárd Gy. Révész, *Effective oscillation theorems for a general class of
   real-valued remainder terms*, Acta Arithmetica 49 (1988), 481–505，
   DOI 10.4064/aa-49-5-481-505，作者存档：
   <https://www.renyi.hu/~revesz/actaarithmetica.pdf>。
   本轮打开作者稿及出版目录，并读取可检索的引言文字。未以未读完的
   技术假设宣称其一般定理自动适用于原 G；这里只记录相关背景。

3. Kevin Ford, *Zero-free regions for the Riemann zeta function*，
   2025-02-11 修订作者稿 Theorem 5：
   <https://www.ford126.web.illinois.edu/wwwpapers/zeros.pdf>。
   版本目录：<https://www.ford126.web.illinois.edu/papers-ann.html>。
   本稿可选的明确留数下端继承 Round15 已核对的57.54零自由带。
   核心累计完整极限不依赖这个可选数值加强。

## 证据声明

不声称高斯方法或有限指数 Gram 技术的历史首创。项目内新增的是把
该构造完整接回原 G、支付半线/背景/整数费用，并由此得到累计完整指数
及其计数推论。实际零点数值输入未新增；没有将一般振荡文献中的另一
误差函数、特殊留数或形式化审查状态替换成当前项目对象。
