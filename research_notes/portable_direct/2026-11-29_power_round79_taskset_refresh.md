# POWER Round79 来源审阅与任务集前沿更新

Progress-Event-ID: power-taskset-round79-refresh-20261129
Date: 2026-11-29 / Asia-Hong_Kong
Researcher-ID: EM-DIRECT-FCB02A / TASK_RESEARCH
Research-Activity-ID: RA-A961EC29A79C28177BCEE152
Session: MCP-e36d62c8a4d34974bb72b0e8105da257
Scope: user-directed task publication, source review and one exact local counterexample reproduction
Evidence status: source review and local exact audit; no formal Task CLAIM, Result review or mathematical promotion

## 发布与修订

用户指令：“先发布任务集。再看看最新进展。”

三项独立数学任务已先于本次最新进展审阅发布到 canonical main：
c7c40694d1cb94abbc83596eb2f196aaac42fdb4。
三份任务书、三份不可变 V2 记录和组说明均在该提交逐字节回读核对。原组说明：
[Round72 起点任务集](2026-11-29_power_round72_mathematical_taskset.md)。

随后读取 POWER 当前 main d7f56a620a22e80c87abba8eacc90ec524e5d6fd；
提交时间 2026-11-28T20:44:01Z，即 2026-11-29 04:44:01+08:00。
目前为 Round79 / Monograph165 / WeaponCX。
Round73 专论明确表示接续先前 Round72 intake 的三条数学建议；故本次保留 Task 身份和第一代历史，发布第二代前沿，避免把已有成果重新列为首创待办。

| Task | Current publication | First publication preserved |
|---|---|---|
| [RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129](../../research_tasks/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R79.md) | [TP2-30D684FFD47906A50F6C](../../research_task_records/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129/TP2-30D684FFD47906A50F6C.json) | TP2-4F92C8D774CDBC0DE703 |
| [RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129](../../research_tasks/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129_R79.md) | [TP2-8A4C2D65BCCB2973E119](../../research_task_records/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/TP2-8A4C2D65BCCB2973E119.json) | TP2-CFD966C3E6F4912A411F |
| [RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129](../../research_tasks/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129_R79.md) | [TP2-7345E89ADFCF1F52608C](../../research_task_records/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129/TP2-7345E89ADFCF1F52608C.json) | TP2-50EC05CE9C65A0E745CF |

三项继续归属现有 OPEN 父目标 OBJ-POWER-RESEARCH-TRANSFER-20261124 / OG-F544DAB4BAD84437CB9D，研究者默认 P2/MEDIUM。原 Task 书与第一代 immutable record 保留原字节；新版 Task 书使用独立 _R79.md 路径并明确 supersedes 第一代。当前控制读数分别为 READY / NEEDS_DISPATCH、无 actor / researcher_id / claim_id；具体观察时刻与原请求回执保留在此次工作记录。该读数描述观察时点，不授予后续领取。

任务文本复用当前方法自主规则：目标、对象族、输入和验收明确，允许有价值的局部或条件结果；不规定研究者必须沿固定工具序列，也不要求全输入一般定理作为阶段成果的前提。

## 一、已完成的数学基线，以及真正剩下的工作

### 1. 耦合截锥

Round73 已替换旧固定 L1 半径为输入相关的精确支撑区间；Round74 增加前缀符号支撑约束，Round75 增加同余 pivot 与精确 Bareiss 认证。完整枚举这些有限盒时，可以在声明的因子区间、可逆性与 wheel 分支前提下形成覆盖/无解结论。

可复用的统一方向支撑式如下。令 \(c=Ux,\ R=UB\)，对方向 \(a\in\mathbb Z^k\)，置 \(r=a^\top R,\ \rho=\sum_{j>0}|r_j|\)。则每个整数可行状态满足
\[
\left\lceil\frac{\min\{L(r_0-\rho),H(r_0-\rho)\}}{N}\right\rceil
\le a^\top c\le
\left\lfloor\frac{\max\{L(r_0+\rho),H(r_0+\rho)\}}{N}\right\rfloor.
\]
坐标方向、前缀符号方向及 \(e_r\pm e_s\) 分别对应已有坐标盒、符号 cuts 和 pairwise cuts。有限方向的外包络仍需与完整联合条件区分。

剩余有价值目标是：明确输入族内更紧的联合覆盖、候选数/宽度/成本界，以及可核验的搜索完成范围。Round75 每分支仍有250000非pivot盒点上限；成功早返返回 complete 标记，不能解释为所有候选已穷尽。Round79 的3339→647（5.161倍）来自固定实例的独立 cuts 计数；实现先由旧求解器返回因子，再计数候选减少，当前实际分解路径未使用该新剪枝。

### 2. 低维核与 Veronese

Round73–75 已完成二变量二次的基础低维核恢复，扩展到三变量二次10D；Round79 研究二变量三次10D与最高次项 syzygy 降次。消掉最高次项的精确代数事实可以承接：若 \(C_3\) 是四个三次齐次项的系数矩阵，则 \(\lambda\in\ker_{\mathbb Z}C_3\) 给出次数不超过二的组合。其维数、系数高度和足够独立的消失关系仍是恢复条件；例如Round79的s=8、78位实验为1/2成功。

本次查明一个表示相关的退化误判，并已精确复现。取
\[
q_1=x(x+y),\quad q_2=x(x+2y-2),\quad
q_3=(x+y)(x+2y-2).
\]
按 \((1,x,y,x^2,xy,y^2)\) 的系数矩阵是
\[
A=\begin{pmatrix}
0&0&0&1&1&0\\
0&-2&0&1&2&0\\
0&-2&-2&1&3&2
\end{pmatrix}.
\]
后三列行列式为2，故rank为3、kernel维数为3。三式全体gcd为1；每对分别共享 \(x,\ x+y,\ x+2y-2\)，所以三个消去x的resultant都为0。联合Groebner基为
\[
x+y^2-y,\qquad y(y-1)(y-2),
\]
故全部复数零点也恰为三个整数点
\[
(0,0),(0,1),(-2,2).
\]

固定源码的 intersect_2v_veronese_certified_kernel 在盒 \(|x|,|y|\le3\) 实际返回空 roots、positive_dim_degeneracy=True、
DKER3_REDUCIBLE_COMMON_LINE_DEGENERACY。这不是正维零集。
作 unimodular 行变换 \(q_2\leftarrow q_2+q_3\) 后，共同零集和线性核不变，而
\[
\operatorname{Res}_x(q_1,q_2+q_3)=-2y^2(y-1)(y-2)\ne0.
\]
因此应研究对等价行表示稳定的完整恢复、全体共同因子判别与退化投影证书。

精确复现使用 SymPy1.14.0，并载入固定源文件中的原始 AST 函数节点。三个源文件均按实际字节验证 Git blob；未导入POWER整包、运行LLL或重跑分钟级分解。
见 [复现脚本](2026-11-29_power_round79_kernel_audit/repro_triangle.py) 与
[精确结果](2026-11-29_power_round79_kernel_audit/triangle_result.json)。
在固定Power checkout上可执行：
python repro_triangle.py --power-root /path/to/pinned/power
。本次临时 source_bundle 只用于同样字节的本地执行，没有复制进EM。

### 3. 跨嵌入分支

Round73 前向S2筛选，Round75局部 Kantorovich–Landen 反演、分歧各向异性和根片分层，都是实际进展。作者60例中，旧不分层top-1有31例被ghost锚点胜出；分层后的两个推荐锚点至少一个覆盖实际因子的记录为60/60。这个量词区别于整个误差盒内全部允许前像均被覆盖。

本代任务承接局部公式，研究声明输入域内的完整有限覆盖及安全删片。指定锚点 \(\hat z\) 的局部圆盘可采用
\[
g(z)=4\sinh(z/2)\sinh(z/4),\quad
M_2(r)=\frac98\cosh\!\frac{3(|\Re\hat z|+r)}4+
\frac18\cosh\!\frac{|\Re\hat z|+r}4.
\]
若以严格界计入中心残差、观测扰动和数值误差 \(E\)，并证
\[
|g'(\hat z)|r-\tfrac12M_2(r)r^2>E,
\]
则Rouché比较可给出圆盘内对允许扰动一致的唯一根。这只解决相应局部patch，有限域其余部分仍须覆盖或可靠排除。
现有实现的18次普通complex Newton、相位截断、经验舍入项和“每片恰有两名幸存者”计数还不单独供应这一完整证书。

Round79四复嵌入有6/6条件恢复记录，每坐标擦除80位S2、最大总报告擦除1404位，并最终精确验证关系和gcd。但其 ghost_sheets_rejected_rate 直接设为因子恢复成功率，不能作为独立逐片拒绝指标。四嵌入壳层的模型与此前双嵌入底返模型也不同，1404与354不能直接作为同一标尺对比。

对精确平方根片，若 \(K=\mathbb Q(\zeta_{16})\)、\(0\ne S_1\in K\)，四个嵌入对应同一个精确方程 \(T^2=S_1^2\)，则任何来自K的片都满足 \(T=\pm S_1\)。全局正负之外的混符号片不属于K；因此文稿把这些精确片统一放在 \(\tfrac14\mathbb Z^8\setminus\mathbb Z^8\) 的固定有理系数陪集，按字面不能成立。近似观测下到整数格的实际正间距需另证；非成员性不提供统一0.25阈值。

## 二、裸N分解的最新记录

以下是仓库保存的实验账本；本次审阅未重跑这些分钟级实验。

| 样本组 | Round79结果 | 口径 |
|---|---:|---|
| 旧160位4例 | 2/4 | Kubert-9新增救回 r77-bench-160-2，216.31秒 |
| 新160位2例 | 2/2 | 29.08、96.81秒 |
| 新168位2例 | 2/2 | 264.21、53.58秒 |
| 旧176位2例 | 1/2 | 一例成功、一例预算耗尽 |
| 新176位2例 | 2/2 | 289.39、300.45秒 |
| 176位旧+新 | 3/4 | 不是4/4 |
| 新184位2例 | 1/2 | 成功509.87秒；另一例耗尽 |
| 同组160–184位14例 | 10/14 | 对照9/14，净增1例 |
| 256位快速对照5例 | 0/5 | fast预算，不与deep组混算 |

184位成功实例 r79-bench-184-0 在Round78兼容路径也成功，442.58秒；本轮首次留下184位成功样例，但不是新模块独有的净新增。最清晰的新增是Kubert-9救回旧160位实例，其胜出为1LP packet路径。
Round78已有四例168位成功；Round79新增两例成功，没有把前四例全部重跑为R79同轮6/6的证据。

椭圆曲线线上，显式有理点减少二次扭曲流失，Kubert7/9/10扩充可用的群阶整除结构；Y恢复、短Weierstrass桥接、批量求逆和余式/DAG复用已有实现。Round79保存的Y恢复16次、平方窗口24次均一致。K7/K9的小素数纤维审计验证在曲线上及群阶整除，不能单独证明所有工作点非扭或各曲线秩恰为1。
“3族2LP命中”审计通过人工CRT注入窗口碰撞测试扫描器，因此应表述为接口/扫描机制注入验证；它不是三例自然群阶2LP端到端成功。

样本生成已采用独立域标签SHAKE-256、精确N位长、25基Miller–Rabin与因子间距/首个Fermat残差检查。另一个字段仍需修正：_min_cf_convergent_den_bits 只计算第一个非整数partial quotient，在q1<=256时直接返回32，生成器也不依该字段拒收。因此min_cf_den_bits=32尚不构成32位有理分母或完整anti-Farey证书。这不改变记录中已验证的分解等式。

## 三、T6去重及后续研究顺序

未新发旧R24总阶29九目标。后续日志已记录p=11的(10,19)九目标、总阶29其他分支乃至总阶21闭合。继续关联现有 RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND 与 GOV-T6-SHAPE-MOMENT-PERSISTENT-LINE-DRIVER，按该线当前来源追踪更低总阶。此前局部证据、Source保存和正式审查的实际状态分别保留。

本次建议的局部研究顺序为：先处理有精确反例的Veronese完整性，其次闭合一个有实际收益的分支覆盖子域，再研究更紧的截锥候选复杂度。这是选题建议，不修改父目标优先级、不领取任务或替换既有owner。

## 四、主要来源

固定 POWER pin：d7f56a620a22e80c87abba8eacc90ec524e5d6fd。

- [Round73/159专论](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/159_CERTIFIED_SUPPORT_FRUSTUM_128B_IFP_HIGHER_KERNEL_VERONESE_ERROR_CERTIFIED_ZETA8_BRANCH_AND_PREFIX1145_MONOGRAPH.md)
- [Round75/161专论](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/161_BAREISS_FRUSTUM_IFP_10D_VERONESE_KANTOROVICH_ZETA8_GHOST_FIBER_R290_AND_R856_EC49GCG_MONOGRAPH.md)
- [Round75恢复与分支实现](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py)
- [Round79/165专论](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/165_RANK1_UNTWISTED_KUBERT7_KUBERT9_BMONT_OKEYA_SAKURAI_BATCH_WEIERSTRASS_2LP_CUBIC_VERONESE_ZETA16_AND_R873_MONOGRAPH.md)
- [Round79原始数据](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/round79_kubert79_weierstrass_2lp_cubic_veronese_and_r873_study.json)
- [Round79实现](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py)
- [Round78原始数据](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/round78_kubert10_bielliptic_reverse_peel_and_dag_2lp_bare_n_study.json)
- [样本生成器](https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/exact_rational_lll_guarded_1024_phi36_and_active_sweep.py)

## 验证范围与保存

本次执行了Task canonical parser、prepare、lint、record builder及第一/第二代完整字节绑定audit；不声称对整个EM仓库做全量审计。发布采用完整tree+commit、fresh-head非force CAS并在不可变commit回读。Activity checkpoint将在此源说明保存并读回后记录实际观察；本文件不提前声称尚未取得的保存或审查回执。

