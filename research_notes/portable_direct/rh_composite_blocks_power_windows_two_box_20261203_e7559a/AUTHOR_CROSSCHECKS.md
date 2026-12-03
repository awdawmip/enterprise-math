# 第17轮作者交叉核对

日期：2026-12-03。以下为同一研究作者团队内部的定向交叉核对，
没有声称正式独立 Review，也没有新 formal Result。

| 被核查对象 | 核查作者与保存记录 | 核心范围 |
|---|---|---|
| 小素数合数源块 | sparse_sampling；sampling/AUTHOR_CROSSCHECK_COMPOSITE_BLOCKS.md | Ramanujan 限制、均值与尺度、闭整数端点、常数10、Young 混合吸收及精确小例 |
| 每个幂次窗的深计数 | exception_arithmetic；arithmetic/AUTHOR_CROSSCHECK_POWER_WINDOWS.md | 完整累计指数的差分、两种阈值、递增／递减权、误差指数严格差 |
| 归一化 p 矩及可求和背景 | finite_tail；spectral/AUTHOR_CROSSCHECK_SUMMABLE_P_MOMENTS.md | p<1、p≥1 两类比较，r≤1／r>1 深点权，闭调和和、两条尾常数 |
| 两盒正帽实现 | finite_tail；spectral/AUTHOR_CROSSCHECK_TWO_BOX.md | 四项前缀、精确帽概率、独立方差二阶费用、有限精度 guard、返回器和成本 |
| 分支合并推论 | exception_arithmetic；arithmetic/AUTHOR_CROSSCHECK_REPORT_COROLLARIES.md | 候选源 o(X) 及总误差可求和与增长小素数乘积同时适用 |

各记录均标明最终审阅对象哈希、推导依据和有限核验范围。
主编另读取各核心证明和新实现，检查连续换元、
真实整数权与稀疏帽权的边界、最右实部不取得的处理、条件谱输入和运行成本。
主编发现的固定精度无限细化问题已修复，正常数值字段不变；
修复后的主要证书已统一 BYTE_EXACT。

主编还复核了目标 Gram 的 Schur 配方、复内积方向与留数下界；
该部分只使用有限维代数，不含实际 ζ 谱包数值认证。
外部输入 Hooley Lemma 2 和 Walker Propositions 1.2–1.3 已核作者原文，
没有使用带 RH 条件的强对角条款作无条件事实。

完整新程序重放、作者小抽查和书面推导分别计费及标注，
同一个保存证书被阅读不被称为又一次完整数值重生。
所有冻结前驱主程序均未运行，旧科学文件保持原样。
