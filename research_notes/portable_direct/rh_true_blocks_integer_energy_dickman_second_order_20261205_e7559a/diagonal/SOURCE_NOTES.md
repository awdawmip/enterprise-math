# 来源、准确约定与依赖边界

日期：2026-12-05（UTC）。本轮只读外部来源；没有远程写入。

## 1. 本轮实际重新读取的官方来源

NIST Digital Library of Mathematical Functions，§25.2：

- [25.2.4，Laurent 展开](https://dlmf.nist.gov/25.2#E4)。
- [25.2.5，Stieltjes 常数的极限定义](https://dlmf.nist.gov/25.2#E5)。
- [25.2.11，Euler 乘积](https://dlmf.nist.gov/25.2#E11)。

实际核对的规范化为
\[
\zeta(1+s)=s^{-1}+\gamma_E-\gamma_1s+O(s^2),
\qquad
\gamma_1=\lim_{m\to\infty}
\left(\sum_{n\le m}\frac{\log n}{n}-\frac{\log^2m}{2}\right).
\]
Euler 乘积只在绝对收敛半平面使用，再通过已经单独控制的绝对尾取极限。
没有引用新的 Stieltjes 常数数值，没有把不同符号约定的 \(\gamma_1\) 混用。
由这些公式识别 \(\mathfrak k\) 是本轮推导，不是 DLMF 声称的轮积结论。

## 2. 已冻结第19轮的算术与分布输入

科学 Source：enterprise-math@d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。

本轮从父级恢复且核验的固定文件读取下列事实；没有重新执行其程序：

| 固定文件 | SHA256 |
|---|---|
| diagonal/PRIMORIAL_DICKMAN_DISPERSION.md | c6d3c526df6911a4e8a0af5d38bf1ce241d6728e4ad47e3238bfc0060aba126e |
| diagonal/dickman_dispersion_certificate.json | 5da318ff28280ff282f0e97cc655fd580dcd5f3b0d3e88b1b1bf6918437f3aa5 |
| INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md | fc2e8aa4e8e010c0de5bcdb528f4675a7bc14c9feeb86c226f4c6a6f59ec18fc |

主结构入口逐一读取并核对这三个字节哈希。固定输入包括：

- 实际独立 Bernoulli(1/p) 除数模型与差变量的有限乘积。
- \(\epsilon(v)=\sum_{p\le e^v}\log p/p-v+c_S\) 在 \(v\ge30\) 上
  的 \(13/(1000v^2)\) 界，以及 \(K_\epsilon<3001\)、\(U_\epsilon\le5700\)、\(M<3\)。
- 标准 Dickman 差的特征函数、绝对差积分和旧的 \(c_D\) 有理区间。
- 真实连续及闭整数对角接口。

对应的一级原始来源在固定前驱中已逐项核对：

1. Christian Axler, “Effective estimates for some functions defined over primes,”
   Integers 24 (2024), A34，
   [作者论文](https://math.colgate.edu/~integers/y34/y34.pdf#page=5)，
   Theorem 6 与 §8 式(61)。这里用的准确权是 \(\sum\log p/p\)。
   其补偿常数与 \(c_S\) 的对应按前驱处理；没有把它换成
   \(\sum(p-1)\log p/p^2\) 的常数。
2. Hsien-Kuei Hwang and Tsung-Hsi Tsai, “Quickselect and Dickman function,”
   [作者论文](https://staff.stat.sinica.edu.tw/chonghi/Papers/Quickselect_and_Dickman_function.pdf#page=3)，
   只用于前驱的标准 Dickman 归一化背景。本轮不借用不同
   \(1/(p+1)\) 模型的误差定理。

## 3. 真实源费用所实际读取的接口

除第19轮整数稿式(8)–(12)及第5节外，实际读取了第18轮
arithmetic/JOINT_WHEEL_FREQUENCIES.md 的式(15)–(16)，核对
\(r=3/4,w=1/16\) 下整数附加根费用的三个负指数。
本轮只使用固定证明，未重新打开 Hooley、重做其移线或重跑旧能量证书。

这些输入足以把本轮的 \(O(\log\log z/\log^2z)\) 余量连接到真实对角
与已支付的合数移除块；对尚未支付的剩余互素源非对角没有新增假设。

## 4. 本轮新证明与有限证书的职责

新证明承担：方差缺额常数的 Euler 表达及正号、统一低频相对展开、
中高频真实乘积界、Fourier 尾、零常数项和负的 \(1/\log z\) 修正。

有限有理证书只核查声明的代数：W=30 原除数对矩、Euler 权多项式、
有理严格下界及源费用指数。它不是解析无穷积分的计算替代，也不认证
最终符号的数值起点。没有新增 G、零点、素数对数或 Dickman 积分查询。
