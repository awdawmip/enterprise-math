# 依赖、差异和复算

## 1. 原文与本轮边界

下列是直接读取的公开数学与边界材料。共同树为 `awdawmip/enterprise-math@403a68b726328b48d6490ceab992bfed448603b2`。每项的字节数、SHA-256、Git blob 和路径另见 [inputs.json](inputs.json)，共 18 项。以前原文自述的审查和身份各属当时范围。这里是已知情的作者扩展，未以新身份重计独立证据。

| 材料 | Git blob |
|---|---|
| [固定观察任务原刊](../../../../research_task_records/RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT/TP2-6BF7197457B000A68E78.json) | `0ae603ead7695c19e7a9fbb9073cb20b81e2214b` |
| [固定观察任务的边界和时钟](../../../../research_tasks/P11_CORE98_EXISTING_MAGMA_MIXED_BIT_20261016.md) | `fa5a7f27a939eeb2bd25260e318b0b0fc8b553b0` |
| [原始对角纤维返回 §§2–3,5–6](../../../../research_artifacts/mcp/RS-P000-P11-DIAGONAL-ELLIPTIC-FIBER-PRIMITIVE-ARITHMETIC/MCP-b4bf84ccfffc4affacc0f551cb1fa0ad/e486dcbc06d80c035317/RETURN.md) | `342ac673f570976d4f0ea86b5d5e069b474f0450` |
| [有理挠点与严格纤维 §§2–4](../../../../research_notes/owner_goal_20261016/p11_uniform_torsion/P11_UNIFORM_TORSION_AND_EMPTY_OR_INFINITE_STRICT_FIBER_PAPER.md) | `78b181e265a52be5dbc2cce6f27e5792c1638ba0` |
| [局部像的基本表 §§1–4,6](../../../../research_notes/owner_goal_20261016/p11_parametric_local_images/P11_PARAMETRIC_LOCAL_IMAGE_AND_DYADIC_OBSTRUCTION_PAPER.md) | `9cf9ff6372bfe1ce226f560ba5a637245484e029` |
| [二进赋值四 §§1–4](../../../../research_notes/owner_goal_20261016/p11_complete_dyadic_local_images/P11_MISSING_DYADIC_VALUATION_FOUR_COMPLETE_IMAGE_PAPER.md) | `e1831e989fa291ac6c5b4c2dededbf255478d385` |
| [二进赋值三 §§1–4](../../../../research_notes/owner_goal_20261016/p11_complete_dyadic_local_images/P11_EXTERNAL_DYADIC_VALUATION_THREE_AND_COMPLETE_ODD_ROOT_LOCAL_INTERFACE_PAPER.md) | `8f9c75e2253fb06a5931235a1ca846a8ad7fc7cd` |
| [核 (5,4) 的模型、切线和挠点商 §§3,9](../../../../research_notes/owner_goal_20261016/p11_parametric_local_images/P11_CORE_5_4_RANK_ZERO_CASSELS_PAPER.md) | `0c900110951445dbb5a53dcaf772166f3d0d8ca0` |
| [双竖直配对 §§1–7](../../../../research_notes/owner_goal_20261016/p11_vertical_pairing_interface/P11_VERTICAL_SELMER_FINITE_CASSELS_SYMBOL_FORMULA_PAPER.md) | `98fecb8cf7168230a905b302e201b6b820391781` |
| [双竖直互反式](../../../../research_notes/owner_goal_20261016/p11_vertical_pairing_interface/P11_VERTICAL_PAIRING_BILINEAR_RECIPROCITY_ADDENDUM.md) | `9eb725420026de96b76cdf6796acab4068ce3ced` |
| [赋值四的双竖直配对 §§1–5](../../../../research_notes/owner_goal_20261016/p11_valuation4_vertical_pairing/P11_VALUATION_FOUR_VERTICAL_CASSELS_EXTENSION_AND_CORE61_PAPER.md) | `44e351968edbc176d2aa6ccc66f50da44c4ec82e` |
| [完整二 Selmer 与竖直商 §§2–6](../../../../research_notes/owner_goal_20261016/p11_full_selmer_interface/P11_FULL_SELMER_COMPRESSED_KERNEL_AND_VERTICAL_QUOTIENT_PAPER.md) | `9a9d7e61ce4584bb8f290f1dda6154004d348415` |
| [(9,8) 的完整二 Selmer 和零第一配对](../../../../research_notes/owner_goal_20261016/p11_uniform_u2_and_zero_form/P11_CORE_9_8_ZERO_CASSELS_FORM_OBSTRUCTION_PAPER.md) | `c77d71e7325b22d4bdd7a534ceaa45a4ca752c43` |
| [(9,8) 的抽象核与纤维计数 §§2–4](../../../../research_notes/owner_goal_20261016/p11_abstract_four_selmer/P11_CORE98_ABSTRACT_FOUR_SELMER_LIFT_STRUCTURE_PAPER.md) | `e6cfe106f1c7e7b1a158bda752e51cc8a8f66dc2` |
| [固定二覆盖与带符号映射 §§1–3](../../../../research_notes/owner_goal_20261016/p11_explicit_u3_and_u2_readout/P11_CORE98_U3_EXPLICIT_BINARY_QUARTIC_INPUT_NOTE.md) | `fd8ffb113d4adc87de6c26398f6a262da8a6970f` |
| [带标覆盖的自同构 §§1,3–4](../../../../research_notes/portable_direct/P11_CORE98_LABELLED_COVER_DECK_CERTIFICATES_20261202_c3457c42.md) | `ad294c3b273e29e94f5418fcb16a4a00bfc5b465` |
| [几何字符与有理常数 §§1–4](../../../../research_notes/portable_direct/P11_CORE98_RATIONAL_KUMMER_CHARACTER_CERTIFICATE_20261202_d6f491c3.md) | `05851e9e566f7e6de4901eb9545b70aebd67e1aa` |
| [常数的十六种必要情形与后续问题](../../../../research_notes/portable_direct/2026-12-02_r6_p11_core98_kummer_constant_support_64d4ed0b.md) | `ea0df7a30831c093df4ca47363adbae97627b488` |

原始返回有严格输出对应与旧点族。`EM-DVR-F73673` 等作者的后续论文给出局部像、竖直与竖直的第一配对、非竖直商的兼容矩阵、抽象四 Selmer 结构及统一挠点定理。12 月 2 日两份知情作者稿给出带标二覆盖、几何乘二检测和三条字符，`EM-DIRECT-780BBE` 的补篇给出十六种必要常数。本文复用这些输入。新增的是两个字符的根标记、参数化精确局部陪集、已给定映射上的充分性、中间标记轨道、竖直到任意二 Selmer 类的第一配对公式、交替余块判据和有限样本的作者复算。没有声称文献首创。

正式任务 `RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT` 的目标是一次绑定模型、版本和完整证据的既有实现观察。本研究使用其公开数学问题说明作为边界，不是其执行者。没有导入该服务代码、启动器、封装器或取得其执行身份。没有请求 Magma、编制该高阶位的替代求值器、重置准备时间、选取实际提升或重启已停止的固定核任务。第一配对计算跳过 \((9,8),(11,8)\)，也没有在这两核上作点搜索。对 \((9,8)\) 的参数特化只用原公开数学输入和纯纸面推导。研究成果不自动构成原生审查票、共享工具、任务完成或母题关闭。

## 2. 经典定理的使用

- Fisher–Schaefer–Stoll，[The yoga of the Cassels–Tate pairing](https://arxiv.org/pdf/0710.2079v1)，本轮读取第 3 节的函数、标根及平方积条件和第 5 节的引理 5.1、定理 5.2。实际 PDF 的 SHA-256 为 `70c46caaf9b6a34efc65e341a610afc62b5ca3e7591ee3ec133287c4b78f32b4`。用其长 Weierstrass 模型，源、目标都在二 Selmer 群中。
- Shukla–Stoll，[The Cassels–Tate pairing on 2-Selmer groups of elliptic curves](https://arxiv.org/pdf/2302.01640v1)，本轮读取 (3.9)、(3.10) 的切线定义及定理 5.6 的等同条款。实际 PDF 的 SHA-256 为 `f84fee9a3cd3e2e37aee1c0b41f08296e88988a5f1142c5911b4d16762e408ce`。两份 PDF 都与旧文给的版本指纹一致，均只引用，不再分发。
- 旧局部像表所引 Stoll 2001，[DOI 10.4064/aa98-3-4](https://doi.org/10.4064/aa98-3-4) 引理 4.1、4.3、4.4 和命题 4.2 继续作为分裂三次的 Kummer 映射、指标及全地方判据输入。本轮经原表继承，不另称复核了整部原典。另使用光滑曲线的双有理延拓、椭圆曲线的 Picard 群与覆盖分类、Hensel 引理、Hilbert 局部显式公式和二次互反律。

## 3. 完整群如何重建

用 \(a_0=r^2-s^2,b_0=2rs,P=a_0+b_0,Q=|a_0-b_0|\)。旧完整二 Selmer 论文第 2–5 节给出下列压缩法。[census.py](census.py) 中 `factors` 逐次试除，最后余因子在已排除所有不大于其平方根的素数后才记为素数。相同参数缓存分解，\(P,Q\) 上保留重数。令 \(T\) 依次放 \(a_0,b_0\) 的奇素因子，各段内递增。令 \(J_P,J_Q\) 为 \(P,Q\) 中 \(1\bmod8\) 的素数，\(J\) 为二者顺次拼接。由 \(P=(r+s)^2-2s^2,\ a_0-b_0=(r-s)^2-2s^2\)，其余 \(PQ\) 素因子全为 \(7\bmod8\)。

定义 \(L_{j,t}=\eta_j(t)\)，\(K\) 仅在 \(J_P,J_Q\) 之间留交叉块 \(K_{i,j}=\eta_i(j)\)，其余为零。对指数列 \(z,\alpha\) 求
\[
 \begin{pmatrix}0&L^t\\L&K\end{pmatrix}
 \binom z\alpha=0 .
\]
先取 \(\alpha=0\) 的核基，再扩到整个核。令 \(\alpha_P,\alpha_Q\) 记各段选中的素数乘积，令 \(c\) 为 \(z\) 选中的乘积。得到 \(\lambda=c\alpha_P,\ \mu=c\alpha_Q\)，加上独立的 \((-1,-1)\)，若 \(32\mid D\) 再加 \((2,2)\)。这个矩阵的秩只用于局部兼容性。真正的配对用正文 (7)、(9) 和 [余块证明](residual.md) 另算。

[audit.py](audit.py) 用另一套约束检查每个样本。对两个平方类各保留 \(-1,2\) 和 \(PQD\) 的所有奇素因子。实处约束 \(\lambda\mu>0\)，在奇 \(p\mid D\) 约束 \(\lambda\mu\) 为平方。在 \(7\bmod8\) 的 \(PQ\) 素数处约束两项赋值偶。在 \(J_P\) 处约束 \(\mu\) 为平方，在 \(J_Q\) 处约束 \(\lambda\) 为平方。二处若 \(32\mid D\)，要求 \(\lambda\mu\) 为平方，若 \(v_2(D)=4\)，要求 \(\lambda,\mu\) 均具有偶赋值，乘积的奇部为 \(1\bmod4\)。直接消元核 \(W,V\) 的维数，验证第一路基在内且线性独立。随后用局部陪集代表、Tonelli–Shanks 求根、二次互反律和 (8) 重新核每个竖直行的每一列。样本均有 \(q\le2\)，程序直接枚举余下交替补全的可能秩。只有 \((148,81)\) 需代入单独切线结果。三条切线的另一次选取见 [audit.json](audit.json)。

## 4. 范围、成本和稳定性

样本上界 256 是作者为有限复算选择的整数。另为找到有判别力的两维商案例，曾在 \(2\le r<700\) 内作有条件的兼容矩阵与第一配对探索，未作所有参数全配对统计。两条保留边界均排除。展示的两个 \(r>256\) 案例经过选择，不进入 13,330 核的频数分母。\((148,81)\) 第一锥的有理解由探索期 SymPy 1.14 的 `diop_ternary_quadratic` 提供，交付的两条复算都用整数直接核等式，无需安装 SymPy。没有把求锥曲线切点当作在椭圆曲线上找到有理点。

最终三程序仅用 Python 标准库。运行环境 Python 3.12.14，单 CPU 亲和，地址空间上限约 1.4 GiB。下列为一轮完整进程读数，包括程序启动，未计前期探索和写作。第二路自身串行调用主程序的逐条输出，第二行成本已含该子进程。RSS 是 `getrusage(RUSAGE_CHILDREN)` 的最大单进程读数，不等于父子进程内存和。

| 产物 | CPU 秒 | 墙钟秒 | 峰值 RSS KiB |
|---|---:|---:|---:|
| [主样本](census.json) · [计时](census_cost.json) | 5.5557 | 7.9495 | 23,492 |
| [第二路](audit.json) · [计时](audit_cost.json) | 24.0898 | 32.6742 | 34,988 |

[恒等式](identities.json) 另有 11 个 Laurent 恒等式与三组各 256 个模 8 单位等式，没有单独计时。三份确定性 JSON 分别再次执行并逐字节比对。按 \(r\) 后 \(s\) 递增的 `census.py --all` 输出共 2,431,533 字节，SHA-256 为 `eb5c425261e25c0f2cf377b5ad432f5b3826d02a6ce0c1c2d21a40e129bf1585`。其中 `classes` 每行存 \((\lambda,\mu)\)，`rows` 储存正文声明的已计算行，位从低到高对应基次序。除唯一切线核外，程序只给足以确定整个配对秩的行。完整逐核流可从公开程序重新生成。
