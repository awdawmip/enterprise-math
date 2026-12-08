# 本轮外部输入与新推导的来源

日期：2026-12-08。科学前驱固定为
e9bc54b41c00bf6def246ab8fcdaa30d30e6338d。
完整前驱包按其已保存 SHA256 恢复；本轮没有重新运行前驱程序。

## 已冻结的项目输入

完整前驱包中的 `FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md` 提供
真实源定义、h_y 的统一四分之一次方尾、c_S、完整半素数层、全部保留合数
质量、同一正外窗及闭整数接口。其 `arithmetic/FIXED_FACTOR_CANCELLATION.md`
提供真实有限因子源处理与 c_S>1 的已付证明。
前驱的完整第20轮包中 `sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md`
提供对任意有限真实源的准确 73/4 Bernoulli 双线性转移。
本轮复算入口绑定所使用的具体输入文件，不重跑历史主程序。

## 普通素数定理

Daniel R. Johnston and Andrew Yang, *Some explicit estimates for the error
term in the prime number theorem*, arXiv:2204.01980v2.
https://arxiv.org/pdf/2204.01980v2

root 本轮实际打开作者 PDF，核对 Corollary1.2、Table1 第一行与
Corollary1.3：对 y>=2，可用 theta 误差系数9.40、对数幂1.515，
以及 pi-li 误差系数9.59、对数幂0.515，指数常数都是0.8274。
本轮主要使用它们在固定正幂 y>=cX^delta 上小于任意固定对数幂的误差，
以及较弱的 theta(y)=O(y)、pi(y)=O(y/log y)。没有调用未证的素数二点相关。

Christian Axler, *Effective estimates for some functions defined over primes*,
Integers24 (2024), A34.
https://math.colgate.edu/~integers/y34/y34.pdf

root 本轮重新打开原文；完整前驱保留 Theorem6 与公式(19)的已核版本，
其中常数 E=-c_S。其加权素数和输入可用于小因子边界的部分求和；
本轮 root 主定理实际只需要由普通素数上界得到的较弱估计。

## Beta、Gamma 与 Laplace 标准恒等式

NIST Digital Library of Mathematical Functions：

- https://dlmf.nist.gov/5.12 ，5.12.1、5.12.3：Euler beta 积分。
- https://dlmf.nist.gov/5.5 ，5.5.1、5.5.3：Gamma 递推与反射。
- https://dlmf.nist.gov/1.14#iii ，Laplace 的 Uniqueness 段落：连续函数的
  变换唯一性。

root 与 generating 作者均实际打开并核对适用条款。
本轮用它们识别完整固定因子系数的生成函数；双变换的归一化、奇异面支付、
整延拓及实际源极限的量词均在新证明中给出。

## 有理常数计算

NIST DLMF https://dlmf.nist.gov/25.6 ，25.6.1、25.6.8：
zeta(2)=pi^2/6，以及正项级数
zeta(2)=3 sum_{m>=1} 1/(m^2 binom(2m,m))。
root 与 arithmetic 作者本轮均已打开原文。
该级数的相邻比值小于1/4，程序据此支付全部尾项。
对数、atanh、arctan 和指数的有限级数尾在相应脚本/证明中显式推导。

## 作者证据的准确范围

完整固定层算术、整生成函数、完整三素因子系数、临界平方根截断及
截断调节后的变差结论由本轮作者组推导。上列外部文献提供所注明的
标准输入，不被作为这些新结论的外部证明或独立审查。
所有计算证书检查的是明确有限代数与常数不等式；无限参数结论由保存的
数学证明承载。新查询不包括原 G 节点或非平凡零点。
