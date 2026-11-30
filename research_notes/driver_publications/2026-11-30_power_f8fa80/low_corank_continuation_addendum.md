# 低余秩 Veronese 恢复：第二代任务的科学接续补充

日期：2026-11-30（Asia/Hong_Kong）。本文件为原任务的追加科学说明，保留第二代正式记录和既有研究沿革，不提出新一代任务或新 CLAIM。

## 原记录绑定

| 项目 | 绑定值 |
|---|---|
| Task | `RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129` |
| 第二代正式记录 | `TP2-8A4C2D65BCCB2973E119` |
| 本次接续读取的控制状态 | `HANDOFF_READY / NEEDS_DISPATCH` |
| 历史最近 CLAIM | `MCP-dd76be37e3296103deb58993` |
| 原研究身份 | `EM-DIRECT-FCB02A` |
| 原 checkpoint | `79aae2f81aafc231ec43b366c1cc578e3c34c8ac` |
| 原 issue comment | `7267489218` |

上述绑定用于把新增科学内容接回原记录；本补充不改变 owner、状态或任务代次，不把历史 CLAIM 视为本次新领取。

## 新增来源及已有成果

新增科学内容固定于 Enterprise Math `46d88d7f75e30f60b9dbe99eaff8375f4f6c8135` 的 `research_notes/portable_direct/2026-11-30_power_round87_math/`。该包署名 `EM-DIRECT-FCB02A`，Research-Activity-ID 为 `RA-A961EC29A79C28177BCEE152`，包含作者证明、参考实现与已执行检查。原 checkpoint 的有限商代数证书检查器以未改字节作为依赖保留。新增材料尚不声称独立正式接受、任务闭合或 POWER 集成。

本题原目标仍是：给定具有整消失证书的有理/整数矩阵，完整恢复其线性核与单项式一致性簇、实际整数盒及给定同余的交集。消失行的来源、有效界与原验收关系继续作为输入保留。

R81/R82 对三条二次式

\[
x(x+y),\quad x(x+2y-2),\quad(x+y)(x+2y-2)
\]

的逐对结式退化已有修复；R85 定向复算恢复了全部三点 \((-2,2),(0,0),(0,1)\)。新包进一步针对真正的低余秩输入给出完整分类，后续直接消费这些成果。

## 二次输入余秩不超过三的已发布作者分类

对任意 \(n\ge1\)、总次数不超过二的有理多项式输入，在**常数、全部一次和全部二次单项式**组成的完整空间中形成系数矩阵 \(A\)，定义

\[
r=\binom{n+2}{2}-\operatorname{rank}A.
\]

新作者证明在 \(r\le3\) 时恰有以下三种情况：

1. 单位理想，附原生成元的显式恒等式。
2. 非零有限商代数，长度 \(1\le\mu\le r\)，保留非约化重数。
3. 理想恰为一条有理仿射直线的理想，此时必有 \(r=3\)。

方法先作有理仿射消元，至多留下两变量；对临时三维乘法空间，取包含交换子像的最小共同不变子空间，再取商以恢复真实乘法代数。原生成元见证随运算传播。有限整数点、坐标盒和多项式同余过滤已有接口；直线情形使用广义 CRT 给出整数参数化。

`low_corank_verification.json` 记录十四个精确案例，覆盖三点旧例、行基变换、非约化点、临时不交换矩阵缩减到长度二/一/零、无整数点的有限代数、盒与同余、直线整数可行/不可行、四变量及余秩零等情形，并另验证余秩四“直线加孤立点”输入超出声明范围。这里的十四例是作者保存的执行结果，本补充没有新做独立复验。

这个 \(r\) 是**完整输入行空间的余维**，不是变量数、商代数长度或稀疏选择部分单项式后的维数。已有完整分类、证书检查器和直线接口不再列作首次开发事项。

## 一般固定次数路径仍有独立缺口

新包对 POWER R87 `30e30ac81bad6472d4cbf463bbe8813327845d57` 原函数保存了如下作者回放：

\[
I_{87}=\langle x^2-x,\;xz-y^2,\;yz-1\rangle,\qquad J_{87}=I_{87}+(w).
\]

两者商代数均为 \(\mathbb Q[z]/(z^3-1)\)，长度三。三、四变量路径在默认 \(D=4\) 及 \(D=6\) 仍返回正维标记与空根表；\(D=7\) 恢复相应整数点。**三变量输入的完整矩阵余秩为七**，故该反例不反驳上面的 \(r\le3\) 分类，也不能因商长度为三而使用该分类。

R85 已冻结的三次例 \(\langle x^3-x^2,xy^2-1\rangle\) 在 \(D=8\) 未闭合、\(D=9\) 恢复两根的历史结果继续保留；它同样不是二次低余秩定理的反例。R87 已有四变量十五维实现，当前接续不重复安排该接口的首次实现。

一般有限次数 Macaulay 未闭合需保留为未决，除非另有正维证书。有限次随机整根分裂尝试耗尽也应与已证明无整根区分；候选的精确回代验证继续适用。

## 下一步：按实际余秩接入并保留精确证书

先复用新分类与 `certified_quotient.py`，在 POWER 实际输入适配层计算完整二次矩阵的真实 \(r\)，仅对满足声明条件的输入选择该恢复路径。接续需保留消失行及缩放来源、变量顺序、行列约定、原生成元恒等式、坐标盒和同余限制；以匹配的既有证书和十四例为基础，新增验证针对实际接口修改。

输出应分别记录原始输入满足的范围、参考证书是否通过、POWER 接入结果和科学审核状态。有限代数输出完整整数点与乘法代数证书；直线输出参数化及整数可行条件。原生成元对应和完整性信息随结果传递。

对 \(r>3\)、更高次数或其他范围外输入，继续使用实际适用的方法，并将一般 Macaulay 未闭合、预算耗尽及根提取未完成明确区分。若需要进一步研究，可在具体对象族中给出有效次数、自适应闭合证书或准确状态判定；已有 R85、R87 反例直接复用，不重做已保存的数学发现。

本补充保留第二代任务的科学接续入口；调度、owner、状态、代次和正式科学接受均仍以各自原生记录为准。

## 固定来源

- [第二代正式记录](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_task_records/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/TP2-8A4C2D65BCCB2973E119.json)。
- [原 checkpoint](https://github.com/awdawmip/enterprise-math/blob/79aae2f81aafc231ec43b366c1cc578e3c34c8ac/research_artifacts/mcp/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/MCP-e36d62c8a4d34974bb72b0e8105da257/33252e3fff6ad90039ba/_checkpoint.json)；[正式交回评论](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7267489218)。
- [R85 审查与复算记录](https://github.com/awdawmip/chatgpt-global-knowledge/blob/b916e82a401e019d0c3a8c3d891f07eebf57cc2a/journal/power/2026-11-30/20261130T105147%2B0800-round85-mathematical-assessment-2937bc2.md)。
- [新作者包 README 与沿革](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/README.md)。
- [完整低余秩分类证明](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/low_corank/low_corank_classification.md)。
- [分类参考实现](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/low_corank/low_corank_veronese.py)、[复用的精确证书检查器](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/low_corank/certified_quotient.py)。
- [十四例作者执行记录](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/low_corank/low_corank_verification.json)、[R87 固定次数回放](https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/progress/r87_degree_cutoff_result.json)。
