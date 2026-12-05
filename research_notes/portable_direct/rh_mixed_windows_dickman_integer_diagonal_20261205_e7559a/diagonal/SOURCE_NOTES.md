# 第19轮主来源读取与使用范围

日期：2026-12-05（UTC）。分支：finite_tail / diagonal。

## Axler：本轮有界误差的唯一新算术输入

Christian Axler, “Effective estimates for some functions defined over primes,”
Integers 24 (2024), A34；2024-04-08发表。

原文：
<https://math.colgate.edu/~integers/y34/y34.pdf#page=5>

已实际读取 Theorem 6、相邻的 E 定义及 §8 式(61)。
该定理针对 \(\sum_{p\le x}\log p/p\)，阈值
1,757,126,630,797，误差为
\(0.024334(1+2/\log x)/(2\log^2x)\)。
论文常数
\[
E=-\gamma_E-\sum_p\frac{\log p}{p(p-1)}
\]
与主稿的 \(-c_S\) 准确对应。
没有把不同的 \((p-1)/p^2\) 权冒充为同一素数和。

检索读取 refs：turn310400151view0、turn118527888view3。
读取的是工具提供的作者论文全文，不声称已下载本地 PDF。
父分支也已独立打开和核查上述原文条款。

## Hwang–Tsai：Dickman 的归一化和矩母函数

Hsien-Kuei Hwang and Tsung-Hsi Tsai, “Quickselect and Dickman function,”
作者稿日期2001-09-01。

原文：
<https://staff.stat.sinica.edu.tw/chonghi/Papers/Quickselect_and_Dickman_function.pdf#page=3>

已实际读取 §2 的概率密度归一化、式(1)矩母函数和第 j 阶累积量 \(1/j\) 的陈述。
主稿另用分段独立 Poisson 跳跃构造所需变量，给出相同矩母函数并自行计算差变量的矩。

检索读取 refs：turn997625734view1、turn310400151view3、turn310400151view4。
父分支已独立打开核对 §2 原文。

## Bhattacharjee–Goldstein：已读但没有直接套用的近似定理

Chinmoy Bhattacharjee and Larry Goldstein,
“Dickman approximation in simulation, summations and perpetuities,”
arXiv:1706.08192v6，2018-11-22；
Bernoulli 25(4A) (2019), 2758–2792，DOI 10.3150/18-BEJ1070。

作者全文：
<https://arxiv.org/html/1706.08192v6>

实际读取距离定义和 Theorem 1.4。其 Bernoulli 参数为 \(1/(p+1)\)，
结论在光滑测试距离 \(d_{1,1}\) 中给出，不能直接提供本稿所需
\(1/p\) 权的绝对差有界误差。主稿 (1.5) 使用自行证明的全 t 比较和傅里叶积分。

检索 refs：turn310400151view1、turn118527888view0、turn118527888view2。

## 固定前驱与新增结论的边界

第18轮准确有限除数模型、统一 \(b_W-b_\infty\) 余项、真实连续对角和移除块
非对角接口直接复用冻结主稿。没有修改前驱文件或重跑其程序。
本轮新增：primorial 的准确常数、有界误差、纯整数常数区间和真实源
\(\log\log X\) 修正。闭整数对角转移由父分支另行证明，未记作本分支原文结论。
