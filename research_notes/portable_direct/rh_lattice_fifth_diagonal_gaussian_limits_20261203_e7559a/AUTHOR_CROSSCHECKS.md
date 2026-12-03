# 第16轮作者交叉核对总记录

日期：2026-12-03。以下均为作者团队内部检查，不具有独立 Review 或正式 Result 权限。

## 谱分析

finite_tail 推导并写出实际原 G 的完整高斯谱包证明。
exception_arithmetic 逐段重推并核查绝对谱质量、重数合并、有限 Gram 正定性、
半线与包外谱费用、物理外窗、Cauchy 准确指数、整数累计根费用、
递减权排序及每个充分大幂次区间的双向深值。
记录在 `arithmetic/AUTHOR_CROSSCHECK_GAUSSIAN_CUMULATIVE.md`，
绑定主稿 SHA256 `9459e334106982a33987ad5a088f8b6b1c25b4cad1be86c8b0bb19f5dd85d724`。

主编随后独立检查同一完整稿，特别核对：高斯倾斜的两尾指数，
656／24／2592三个阈值，单位 Gram 区间中无需固定主相位的选点，
中点 σ 带来的准确能量指数，以及 κ≤1 时深点权重的正确排序。
未发现剩余缺口。实际谱包与 Gram 下界仍未取得，这一范围在主稿保留。

## 除数背景

exception_arithmetic 给出约分频率准确合并、自包含 sinc² 界及 Hooley 转移。
sparse_sampling 与主编分别检查了频率正规方程、J_R/180、π²/80、
缩放中的1/u、总变差因子、整数闭端点费用和对角首项。
主编再次读取 Hooley Lemma2 原文以及 Walker 的 RH 条件边界。
本轮没有将条件性幂次误差写成无条件输入。

记录见 `sampling/AUTHOR_CROSSCHECK_ARITHMETIC.md`、
`arithmetic/SOURCE_NOTES.md`。

## 观察误差与累计网格

主编证明均方误差稳健性；exception_arithmetic 交叉核对，
记录见 `arithmetic/AUTHOR_CROSSCHECK_MEAN_SQUARE_COUNTS.md`。
累计四分之一网格推论使用已有单向插值不等式即可完成下界，
累计上界直接来自真实 G 的点态界，未假设一个未证明的反向插值比较。
节点出现次数与共享闭端点的常数重复均明确保留。

## 正盒与返回

sparse_sampling 推导未归一化二分、正整数 DP、源仿射聚合及两连续盒附录。
主编检查递推误差、最小精度、整数舍入、耦合端点费用和实际源成本，
指出并修复一处仿射式加号及有理坐标必须保持单调的说明。
后续清除16处数学关闭符排版问题，没有改变脚本或证书数据。
主编另核对了两连续盒的弱导数、条件方差相加、帽权端点和四项前缀积分公式。
完整高层二阶模块仍标为已证、未实施。

最终主稿 SHA256 `6bfbda400ac9cc6352463856837fe043dfb3570cf0493e625e5bf9c3bf17bb95`，
记录见 `sampling/AUTHOR_CROSSCHECK_RECORD.md`。

## 真实有限 Gram 与统一入口

主编实现完整仿射段和独立对角核积分，绑定旧能量证书与两种背景计算；
exception_arithmetic 作只读逻辑核查，记录附在其高斯核查稿末尾。
统一入口在临时目录重新生成四份证书，全部 BYTE_EXACT，并检查跨分支常数。
不存在因相同脚本重放而自动获得的独立科学审查状态。
