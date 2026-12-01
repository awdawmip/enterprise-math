# POWER complete quadratic consistency — preserved research return

Progress-Event-ID: `POWER-MONIC-QUADRATIC-CONSISTENCY-20261201`
Researcher-ID: `EM-DIRECT-FCB02A / TASK_RESEARCH`
Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`
Activity path: `research_activity_records/RA-A961EC29A79C28177BCEE152.json`
Own session: `MCP-e36d62c8a4d34974bb72b0e8105da257`

## Scope and observed state

This is directed upstream relation-algebra research under the user's continuing POWER instruction. It is outside the old low-corank Task's promise that integer vanishing relations have already been supplied. It uses the existing own Activity and preserves scientific work on an authorized noncanonical research-notes surface; it does not claim or mutate that old Task, its Result, or another writer's state.

The original continuation read `power-20261201-lowcorank-continuation-v1` completed. Its 2026-12-01T02:11:39Z observation at EM `3f5b347bc0ffe35d2c156f9c9ef2be6b826ae677` reported `NO_LIVE_CLAIM`, `execution_authorized=false`, and no Result. It also preserved the previous integration at POWER `d49facb51533f2f3ad83e9a5b9644c04caf25149` and EM `094529107802006cc1704f3bcf8b2c5c6a7a7b3b`. That read was not reused as write or mathematical acceptance authority.

The new production implementation, proofs and reproducible evidence were published at [POWER 398d2aa31efd8d8ee32bd139f6d5ca89524f4698](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_progress_20261201.md). Main and all 18 changed Git blobs were read back; the production module and complete research report also matched full-file content readbacks. The final module SHA256 is `0a9487ff8921eaa8aaf5ed66edf3f8093600d97f5b6d99286281cefc3dde1010`.

Result type: author proof with exact local checks and separate implementation review by collaborating agents. This does not assert independent native review, Task acceptance, Working Truth or Foundation promotion. The mathematics is explicitly scoped to the external classical integer/polynomial interface used by POWER, not a standalone native lower-dimensional world.

## Faithful scientific result

# POWER：完整二次关系的相容性分解与独立短行的边界

日期：2026-12-01（香港时间）。原始 POWER 科学输入版本：`d49facb51533f2f3ad83e9a5b9644c04caf25149`。

## 本轮结果

对已经给定的完整二次到仿射关系，得到一个无需坐标界、无需 LLL 的确定性分解判据，并实现为独立入口。若这些关系在两个素因子上定义的有限商代数维数不同，算法必然提取一个真因子。证明适用于完整代数，保留重数及幂零元。

同一批 R82/R87 原始 256 位结构化输入共 12 例全部分解成功。另构造一个精确关系族：旧固定二次格的全部认证短行永远不足以进入余秩至多三的恢复分支，而新的相容性方法直接给出因子。

本轮的入口是**已经供应的关系表**。原测试生成器用秘密因子和预设根制造这些公开关系；本结果不把生成成本删除，也不把结构化输入的成功率视为裸半素数成功率。

## 1. 已证明的代数定理

设交换环 (R)，变量数 (n\ge1)。对每个 (i\le j)，给定

\[
f_{ij}=x_ix_j-a_{ij,0}-\sum_{k=1}^n a_{ij,k}x_k.
\]

令 (E=R^{n+1})，基为 (e_0,e_1,\ldots,e_n)，并定义候选乘法矩阵

\[
T_i e_0=e_i,\qquad
T_i e_j=(a_{ij,0},a_{ij,1},\ldots,a_{ij,n})^T.
\]

令 (W) 为包含所有交换子像、且在每个 (T_i) 下不变的最小子模：

\[
W=\sum_{w,\,i<j}T_w\operatorname{im}[T_i,T_j].
\]

则有完整代数同构

\[
\boxed{E/W\cong R[x_1,\ldots,x_n]/(f_{ij}).}
\]

证明的两个方向分别是：完整二次表使所有高次单项式降到 (1,x_1,\ldots,x_n) 的张成空间；原代数中的乘法交换，故 (W) 属于自然映射的核。反向则在 (E/W) 中得到交换的乘法算子与循环向量 (e_0)，全部原始关系作用于该循环向量为零，从而构造逆映射。没有预设约简规则相容，也没有先将理想取根基。

取 (R=\mathbb Z/N\mathbb Z)。用单位主元消元建立 (W) 的不变闭包，每遇到非零主元 (a) 都计算 (gcd(a,N))。若没有得到真因子，返回的单位阶梯基证明

\[
E=W\oplus U,\qquad U\cong R^\mu.
\]

因此所有素数纤维的商维数都相同。对不同素数 (N=pq)，得到

\[
\boxed{\mu_p\ne\mu_q\Longrightarrow\text{算法必定提取 }p\text{ 或 }q.}
\]

模 (p) 存在共同根而模 (q) 的理想为单位理想，是直接可用的充分条件。两边维数都为正但不同也足够。没有有理根不等于单位理想，几何根数也不等于代数维数。

矩阵只有 (n+1) 行，最多接受 (n+1) 个单位主元；队列最初含 (\binom n2(n+1)) 个向量，之后最多增加 (n(n+1)) 个乘法像。朴素实现为 (O(n^5)) 次模算术，关于显式关系表大小及 (log N) 为多项式复杂度。

完整证明和边界例见 [monic_quadratic_algebra.md](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_algebra.md)。

## 2. 原始 256 位输入的对照结果

研究脚本精确复用 R82/R87 原生成种子、CRT 掩码、系数、坐标界及隐藏因子下界。另一个脚本仅抽取原 audit 的生成循环，用捕获函数取得原始输入，逐项核对 12 个实例，全部一致。特别保留了 R87 源码实际使用的 `r86-4d-veronese-*` 种子前缀。

| 观察 | R82：3 变量，6 例 | R87：4 变量，6 例 |
|---|---:|---:|
| 新算法精确分解吻合 | 6/6 | 6/6 |
| 新算法原始输入证书通过 | 6/6 | 6/6 |
| 每例 ((\mu_p,\mu_q)) | ((1,0)) | ((1,0)) |
| 素域完整商证书通过 | 12/12 | 12/12 |
| 每例接受的单位主元 | 3 | 4 |
| 每例处理向量数 | 6 | 7 |
| 旧工厂分解及预设根吻合 | 6/6 | 6/6 |
| 旧 LLL 恢复输入秩 | 5/10 | 10/15 |
| 旧 LLL 恢复输入余秩 | **5** | **5** |
| 旧一般恢复器结果 | 有限商，长度 1 | 有限商，长度 1 |

所以这 12 个旧工厂成功例实际都没有触发此前完成的余秩至多三分支。新算法直接使用输入关系的相容性，不必先把它们短化到那个恢复范围。

本机每例单次观察，新算法本体耗时为 R82 **0.208–0.331 ms**、R87 **0.241–0.288 ms**；旧工厂分别为 **180.073–195.283 ms** 和 **342.009–349.753 ms**。输入生成、模块导入、证书复核另行计时。它们是本批输入上的观察，未设置速度合格门限，也没有推断一般性能分布。

完整输入、各例证书和观察值见 [monic_quadratic_source_study.json](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_source_study.json)。该初次研究保留其实际代码哈希；最终严格整数证书核验器对这 36 份结果全部重算，所得证书与原记录逐项一致，见 [monic_quadratic_validation.json](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_validation.json)。

## 3. 行列式与独立短行：修正公式并给出精确边界

令 (M=\binom{n+2}{2})、(s=n(n+1)/2)。完整二次表对应的未缩放基是

\[
B=\begin{pmatrix}NI_{n+1}&0\\-C&I_s\end{pmatrix}.
\]

其 Smith 因子为 (1^s,N^{n+1})。坐标界为 (X_i\ge1)，按单项式权重缩放后，

\[
\boxed{\det L_D=N^{n+1}\left(\prod_iX_i\right)^{n+2}.}
\]

因此 R87 正确公式为 (N^5(XYZW)^6)，等界时为 (N^5X^{24})。本轮修正了原注释的指数，并移除了仅凭该行列式便宣称足够独立短行的推断。

若 (k) 个独立行都满足加权 (L^1<T\le p)，令 (W_k) 为最小的 (k) 个单项式权重之积，则其一个非零 minor 给出必要条件

\[
\boxed{N^{\max(0,k-s)}W_k<T^k.}
\]

整数阈值还满足更强的 (N^{\max(0,k-s)}W_k\le(T-1)^k)。对目标 (k=M-3)，等界时：

| 端口 | 所需秩 | 必要条件 |
|---|---:|---|
| R82 | 7 | (NX^9<T^7) |
| R87 | 12 | (N^2X^{18}<T^{12}) |

这些是不可能性筛选条件，通过之后仍需实际短行及秩证据。

更强的限制来自同一关系的盒内整数点集 (S)：每个经过统一范数证书的行必须在 (S) 的所有点上同时整数消失。因此全部认证短行的张成空间满足

\[
\operatorname{rank}\le M-\operatorname{rank}_{\mathbb Q}(z^\alpha)_{z\in S,|\alpha|\le2}.
\]

这里需要真实的盒内整数代表；仅凭模 (p) 商代数的次数不能套用此界。

## 4. 同一关系族：旧短行不足，新方法直接给因子

取 (p=1009,q=1013,N=1022117,X_i=2,T=1009)，令 (y_i=x_i-1)，供应全部关系

\[
y_i^2-y_i=p,\qquad y_iy_j=p\quad(i<j).
\]

在模 (p) 下，这些关系定义 (n+1) 个盒内仿射独立的 simplex 点。可以严格证明，原固定二次格的**全部**认证短行张成空间秩恰为 (s-1)。这个结论是完整的上界和匹配构造，不是有限次 LLL 运行的猜测。

| 变量数 | 全部认证短行秩 | 进入低余秩分支所需秩 | 新算法结果 |
|---|---:|---:|---|
| 3 | 5 | 7 | ((1009,1013)) |
| 4 | 9 | 12 | ((1009,1013)) |

两例都通过了行列式小于 (T^M) 和 minor 必要式，实际 exact LLL 也返回匹配的秩 5、9。所有非零输入系数均与 (N) 互素。

另一方面，模 (q) 时 (c=p\bmod q\ne0)。三种不同变量的 mixed-product 关系使它们均可逆且相等；平方关系再迫使它们为零，故商代数是零代数。于是

\[
\mu_p=n+1,\qquad\mu_q=0.
\]

还可直接写出

\[
[T_{x_i},T_{x_j}]x_i=p(x_i-x_j-1).
\]

算法处理第二个初始交换子列便遇到常数主元 (N-p)，从 gcd 取得 (p)。这个新后果不属于原固定二次整数行格，其范数也不满足旧短化界；两种结论完全相容。这说明在该已供应关系族上，多项式乘法相容性确实提供了原先线性短行之外的有效信息。

完整证明与复算见 [monic_quadratic_rank.md](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_rank.md) 和 [monic_quadratic_rank_checks.json](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_rank_checks.json)。

## 5. 实现与验证范围

新增独立入口：

```python
from power.weapons.monic_quadratic_consistency import (
    factor_from_monic_quadratic_relations,
    verify_monic_quadratic_result,
)

relations = [(3, 26, 6, -18), (4, 39, 12, 11), (5, 27, -1, 10)]
result = factor_from_monic_quadratic_relations(77, relations, num_vars=2)
assert result.factors == (7, 11)
assert verify_monic_quadratic_result(77, relations, result, num_vars=2)
```

输入格式与旧工厂一致：`(quadratic_column, c0, c1, ..., cn)`。二次项必须齐全且不得重复。三个输出状态有不同含义：

| 状态 | 已证内容 |
|---|---|
| `FACTOR_FOUND` | 一个可直接复核的非平凡因子对；不额外宣称因子为素数 |
| `FREE_QUOTIENT_CERTIFIED` | 原始全部关系的商代数是所报秩的自由模，保留幂零结构 |
| `UNIT_IDEAL_CERTIFIED` | 原始全部关系定义零代数 |

证书验证器检查 (W) 的双向包含。生成列的推导轨迹证明它们属于 (W)；所有初始交换子及乘法像的消元证明反向包含。只给一个较小的交换表示不足以通过。证书数字使用 Python 任意精度整数；复核中发现并修复了浮点舍入、固定宽度整数溢出可伪造成员关系的问题。

完成的针对性验证：

- 28 项新 API 测试，包括闭包必需例、非约化长度、无有理根但商非零、同维无因子、一般合数及伪造证书拒绝。
- 62 个独立输入的生产结果与参考实现一致，全部复合模证书通过；124 个素域完整商维数与独立 Gröbner 基一致。40 个维数不同实例全部分解。
- 12 个原始 256 位输入的源循环逐项一致性、分解与原 LLL 工厂对照。
- (n=1,\ldots,5) 的 Smith/行列式恒等式、1,371 个 minor 整除检查和两个完整秩障碍例。

未运行全仓测试。本轮只有独立新模块和文档，以及 R87 的注释修正；原工厂逻辑由上述 12 个实际调用核验。此前已经保存的恢复层验证继续作为其原版本证据，不将旧的无关计时断言计入本轮数学结果。

复跑命令：

```bash
python -m pytest tests/test_monic_quadratic_consistency.py
python scripts/verify_monic_quadratic_algebra.py --output docs/monic_quadratic_algebra_checks.json
python scripts/verify_monic_quadratic_rank.py --output docs/monic_quadratic_rank_checks.json
python scripts/verify_source_fixture_parity.py --output docs/monic_quadratic_source_fixture_parity.json
python scripts/study_monic_quadratic_source_fixtures.py --output docs/monic_quadratic_source_study.json
```

生产模块只需标准库；测试使用 pytest，独立 Gröbner 交叉复算使用 SymPy。当前验证版本分别为 Python 3.12.14、pytest 9.2.0、SymPy 1.14.0。详细证据和最终模块哈希见 [monic_quadratic_validation.json](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_validation.json)。

## 6. 剩余的实际问题

本轮已关闭完整关系表的相容性处理与该判据的实现。仍需研究的是从更弱的真实公开观察生成有效关系，以及在两侧代数维数相同的情况下利用其他可验证结构。随机掩码通常如何分布，尚未得到概率定理；本轮只报告给定样本。

源链中最接近的下一对象是 R75 的公开双仿射辅助乘积

\[
f_k=(a_{k1}x+a_{k2}y+a_{k0})(b_{k1}x+b_{k2}y+b_{k0})-M_k.
\]

其二次系数矩阵的整数左核产生仿射同余，全体非常数系数矩阵的整数左核产生常数 gcd 证据。后续应以这个真实观察接口为起点，检验关系的秩与降阶条件；辅助观察的个数不能替代独立性证明。源审范围和精确条件见 [monic_quadratic_source_audit.md](https://github.com/awdawmip/power/blob/398d2aa31efd8d8ee32bd139f6d5ca89524f4698/docs/monic_quadratic_source_audit.md)。
