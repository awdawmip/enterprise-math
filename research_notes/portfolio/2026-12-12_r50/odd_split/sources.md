# 公开来源与本轮差异

## 1. 项目内固定材料

项目树取 `awdawmip/enterprise-math@4ec2007c45f25e9f3146dce8744f045c0a05efbe`。[inputs.json](inputs.json) 包含六项完整路径、Git blob、字节数及 SHA-256。

| 原件 | 使用范围 |
|---|---|
| [任务书](../../../../research_tasks/RS-OAI7-142-A-20261007-6F2A81.md)与[原子刊号](../../../../research_task_records/RS-OAI7-142-A-20261007-6F2A81/TP2-09F4B82473C4DD17CDA3.json) | 输入、成功条件、外部证据等级 |
| [OAI7 来源表](../../../chatgpt_direct/20261007_oai7_6f2a81/SOURCE_MAP.json) | 142 的固定外部稿及补充件索引 |
| [同批主部表](../jacobi_field/README.md)第 1 至 3 节 | 辅助素数验证，例外赋值项，Jacobi 主部 |
| [同批圆分](../jacobi_field/cyclotomic.md)第 1 至 6 节 | 从已造的小素数表项分解所需圆分多项式，无需回调一般分解 |
| [同批递归](../jacobi_field/driver.md)第 1、2、5 节 | 非零稠密输入、偶数次分裂、原有奇数次接口。第 3、4 节另有准多项式路线，本文不调用 |

归约定理以前三份同批数学稿所给的造表、前端和偶数次证明为前件，不把它们的结论重复记成本文发现。奇数次定理从已给的一项主部数据独立起步，无需读取任何辅助素数。

## 2. 外部原稿

固定 `openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a`，使用下表中的 TeX 原件。[external.json](external.json) 列出十个文件的完整路径、Git blob、字节数及 SHA-256。编号以原文件名及 LaTeX 标签为准。原稿结论保留其待审属性。原稿的存在性方法、算法思路和本文改写均属知情研究，不构成独立盲验。

| 公开原件 | 继承与差异 |
|---|---|
| [main.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/main.tex) | 核对原文组织和编号。 |
| [00-introduction.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/00-introduction.tex) | `thm:reduction`、`eq:auxiliary` 给归约的输入、阈值和按数值计费方式。本文保持原量词，另列改变供应区间后的界。 |
| [02-finite-fields.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/02-finite-fields.tex) | `ff:simultaneous` 的动态零测试及 `ff:digit` 逐位法。此处仅在分裂代数开根，无需 `ff:unitroot` 的剩余扩域生成元搜索。 |
| [03-norms.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/03-norms.tex) | 保留 `norm:cyclic-algebra`。改由已知 $D$ 的轨道部分和处理所有非分支点，分支点只用模 $Y^q$ 的矩阵，去掉一般有限处分类。改以最小扭转层的多项式格基消元与秩一外积代替 `norm:bundle-split` 和 `norm:fiber-idempotent` 的通常层步骤。一般范数方程的全部输入范围未移植。 |
| [04-divisors.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/04-divisors.tex) | 继承 `div:arithmetic`、`div:compression`、`div:circuits`。约化存在性改作候选函数维数计数。`div:trace` 的标量网格改为形式变量行列式的全部系数，取消对标量个数的限制。 |
| [05-geometry.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/05-geometry.tex) | 保留 `geom:setup` 和无穷远整数格。只对已知起点后的链估计 Frobenius，直接作用在几何类上，无需 `geom:T-definition` 中的扩充模。标签全同时直接消掉有限部分，保留整数格障碍。 |
| [06-division.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/06-division.tex) | `div:normalization` 常数校准与 `div:maximum` 逐点最大值均来自原文。将两者中间的范数问题交给已知除子的专用程序。 |
| [07-odd-split.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/07-odd-split.tex) | 继承 `odd:parameters`、`odd:working-field`、`odd:labels` 和提升求和顺序。用改写过的子程序证明不需大特征阈值的分裂定理。 |
| [08-driver.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/08-driver.tex) | `driver:berlekamp` 与 `driver:factor` 为原分解接口。一般输入这里直接用项目同批递归文的任一非常数固定元版本。 |
| [09-complexity.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/09-complexity.tex) | 对照 `complexity:bound` 的位模型、数值计费和二进制大系数要求。本文给独立的固定多项式尺寸界，未采用原稿的总指数。 |

## 3. 标准数学前件

依赖有限域乘法群循环、有限常数扩域 Galois 理论、光滑曲线的离散赋值和仿射 Dedekind 环、主除子零极次数相等、主理想整环上的自由模与 Berkowitz 无除法行列式等标准事实。[几何第 2 节](geometry.md)给出几何满射的两种依据，采用齐次方程维数定理时仅将其用于存在性，不计作求解器或常数时间指令。[提升实验](lifts.py)另用光滑平面三次曲线以拐点为原点的割线切线群法。未将任何有限穷举数据用作一般命题的证明。
