# 来源、实施范围与依赖关系

本轮是 EM-DVR-3EFD0A 下母题 25 的知情作者续研。沿用[辅助素数条件下的代数分解任务](../../../../research_tasks/RS-OAI7-142-A-20261007-6F2A81.md)的外部有限域模型。[上一稿的项目清单](../odd_split/inputs.json)以 `awdawmip/enterprise-math@4ec2007c45f25e9f3146dce8744f045c0a05efbe` 固定任务书、原子刊号、来源表、主部表、圆分和递归三篇前件。对应外稿保留 [Git 原件路径及哈希](../odd_split/external.json)和[逐节对照](../odd_split/sources.md)，未把待审结论当作外部已核准定理。

本轮的直接数学前件为同批 `odd_split` 兄弟目录。[本轮来源清单](sources.json)列出八项的文件名、Git blob、字节数和 SHA-256。在既有证明上增量如下。

| 前件 | 已有内容 | 此处补充 |
|---|---|---|
| [几何第 1 至 3 节](../odd_split/geometry.md) | 分歧点类提升、上界域和整数格终止 | 用首层核算出所有兼容选择的精确越层障碍，证明九次域在实例中必要，给出最早分裂层和所有标签形状的计数 |
| [范数第 1 至 5 节](../odd_split/norm.md) | 利用已知除子的局部整环、最小扭转层秩一提取 | 一次模 $F$ 消元取全体有限整元，约束精确余维，所有扭转空间的维数公式，极小层锐界 |
| [算术第 2 至 5 节](../odd_split/arithmetic.md) | 有限理想表示、压缩与并行求和 | 三次覆盖的三角格、反对角配对、完整类除法代码，形式变量求和实测与一般位成本核算 |
| [前文提升穷举](../odd_split/lifts.json) | 三次输入 15 个样例的分裂层数据 | 作为精确比例的低阶对照，未计入本轮九次样例的 36 次除法 |

## 程序和依赖

| 本轮文件 | 用途和直接依赖 |
|---|---|
| [algebra.py](algebra.py) | $\mathbb F_{13^9}$、稠密多项式、主部逐位开根、线性核 |
| [curve.py](curve.py) | 使用 `algebra.py`，三次覆盖的理想运算、加权基与无穷远展开 |
| [division.py](division.py) | 使用 `curve.py`，按扭转求解和实际返回类除法见证 |
| [chains.py](chains.py) | 固定输入并依次调用 `division.py`，不读取旧输出 |
| [correction.py](correction.py) | 使用已存的 `chains.json` 和相同的输入基、局部映射，另按整个模 $F$ 核求格及秩一元素 |
| [labels.py](labels.py) | 复用 `correction.py` 的编码读取和所继承的曲线算术，读取 `chains.json`，验证两种求和和兼容链的早晚分裂 |
| [verify.py](verify.py) | 读取 `chains.json`、`correction.json`，另以包含关系及三次范数公式核对每个链接 |
| [descent.py](descent.py) | 读取 `chains.json`，以类差和 `labels.py` 的函数坐标检查 18 次下降 |
| [obstruction.py](obstruction.py) | 单独实现素域与掩码矩阵算法，先从系数计算。第一份输入再与 `descent.json` 各标签按常向量平移核对 |
| [stress.py](stress.py) | 不读取其它程序或 JSON。按给定参数生成尺寸预算、计数和整数格实测 |

所有精确计算为本轮作者的数学对照。未作项目原生类型化 BRC 执行，未据此变更正式任务、审查、知识准入或真值状态。没有从外部有限域的标量、形式变量、位操作或几何曲线推出原生六轴的空间、时钟或工程实现。
