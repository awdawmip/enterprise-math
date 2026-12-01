# 零密度附件：来源与适用条款

## 主要来源

Habiba Kadiri, Allysa Lumley and Nathan Ng,
*Explicit zero density for the Riemann zeta function*,
Journal of Mathematical Analysis and Applications 465 (2018), 22–46.

- 作者2018年5月PDF：https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf
- 作者后续arXiv存档：https://arxiv.org/pdf/2101.12263
- DOI：https://doi.org/10.1016/j.jmaa.2018.04.071
- 本轮实际读取：作者PDF第1–2页定义与阈值、第20页 Lemma 4.14、式(4.71)，第22页§5解释和第23页Table 1；另读取2021年arXiv存档作版本对应核对。

## 精确适用范围

\(N(\sigma,T)\) 计 \(\beta>\sigma,0<\gamma<T\)，含重数。
KLN正文阈值 \(H_0=3.0610046\cdot10^{10}\) 小于本轮下限
\(H=3\cdot10^{12}\)。表1按每行列出的固定 \(\sigma\) 使用；没有用
一个表行系数外推其他 \(\sigma\)。\(k\le1\) 允许把其
\((\log(kT))^{2\sigma}\) 因子向上替换为 \((\log T)^{2\sigma}\)。
全部显示的 \(A,B\) 各增加0.01；20行数值由父级与finite_tail协作分支
另行对作者表格核对。

## 引言与正文参数差异

引言 Theorem 1.1 的参数写作 \(\delta\ge1\)，Table 1 的实际参数约为
0.303。正文 Lemma 4.14 则明确写 \(\delta>0\)，并给相同形状的(4.71)；
§5把Table 1明确对应到(4.71)，且说明所用参数的 \(U\) 单调性检查。
因此表格分支所引用的解析结果是该正文引理及§5表值。本文不依赖把
\(0.303\) 塞入引言较窄的条件，也不把“引言必为排印错误”作为证明前提。

## 回退来源

- 作者正文第2页明确展示的 \(\sigma=.90\) 数值，放大至 \(A=12,B=4\)，
  独立支持到 \(10^{24}\) 的高段。
- 第2页式(1.5)展示修正后的 Ramaré 通用界，\(\sigma\ge.52,T\ge2000\)，
  系数为965与51.5，独立支持20层到 \(10^{26}\)。原文脚注明确旧4.9
  系数有误；本轮没有使用旧值。该回退按KLN公开转述并明确给出的修正
  数学界使用，未声称已阅读 Ramaré 发给作者的私人修正版证明。

## 未使用的检索材料

检索见到2024年Carlson型显式零密度稿与log-free零密度稿；本轮主证书
没有使用它们的定理或数值。所有数值结果只来自上述已明确定位的KLN条款
与第12轮已有有限高度、平方源和完整整数背景支付。

## 证据等级

本文新解析分层由作者证明；纯有理证书由本地Python实际生成。
脚本核验的是进口解析界的准确代入和算术，未重新证明KLN零密度定理。
跨分支核对属于作者团队交叉检查；不记录成正式独立Review。
