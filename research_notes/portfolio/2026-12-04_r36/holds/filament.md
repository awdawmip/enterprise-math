# Filament 已接纳 J1 的域边界与具体控制阻断

**源约束。** 原 J1 是奇素域且 q∤2s 的有名中心道 Λ_s(a)=−sa−1/(2a)。J1/J2/C1 的独立复核为 VERIFIED_EXACT，H1/H2/C2 为 VERIFIED_WITH_NARROWING。后续六行比较所采纳的否定判断均限于已读集合。原生 Heartbeat X6、先前盲审、整体饱和及普适新颖性均另有证据要求。这里采用显式已公开给该研究者的结论，做有披露的外部算术对照。[复核原文 §§5–6](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_returns/NATIVE_FILAMENT_POSTAUDIT_HYPERBOLA_JOUKOWSKI_INDEPENDENT_REPLICATION_RETURN_20260829.md)

## 任意奇素数幂的像纤维

取奇素数 p、e≥1、奇 s≥3 且 p∤s，m=p^e，输入 a 取单位。令 η=χ_p(2s)。以 Y^r 代表一个大小为 r 的非空纤维，则按所有目标 j 计的多项式为

$$\frac{p-2-\eta}{2}p^{e-1}Y^2+(1+\eta)\left(Y^{p^{\lfloor e/2\rfloor}}+\sum_{1\le k,\;2k<e}\frac{p-1}{2}p^{e-2k-1}Y^{2p^k}\right).$$

代入 Y=1 即得像大小；空纤维的数量是 m 减去该值。导数在 1 处等于 φ(m)。在 e=1 时退化为已知有限域计数。

**证明。** 方程 Λ_s(a)=j 等价于 (2sa+j)²=j²−2s mod m。2s 为单位；反向构造的根 a 自动为单位，否则原方程 2sa²+2ja+1=0 模 p 矛盾。记 D=j²−2s。在 F_p 中 D=0 的目标有 1+η 个。D 为非零平方的目标有 (p−2−η)/2 个，因为 Σ_jχ(j²−2s)=−1，由 (j−y)(j+y)=2s 计数。每个非零平方目标类的 p^{e−1} 个提升均有两个根。每个 D=0 mod p 的目标类上，j↦D 是到 pZ/p^e 的双射，每级由可逆的导数 2j 决定下一位。D=0 mod p^e 给 p^{floor(e/2)} 个根。若 D 非零，需 v_p(D)=2k 偶且剩余单位为平方，恰有 2p^k 个根；这一支含 (p−1)p^{e−2k−1}/2 个 D。其他情况可逆变换后无根，遂得公式。

s=3、m=25、j=9 的纤维含五点，故单一对合的轨道已无法表示它。另一个可复算的边界是 m=35 的最大纤维为四：CRT 允许两素因子的两点纤维分别交换。检查器直接访问各单位、计算 Λ、遍查全部目标，又独立按平方表恢复每个目标的根数；340 组参数的完整重数谱全部吻合。此结果限于外部素数幂中心道算术，没有取得任何新原生 X6 指称或 J2 的合数饱和结论。[验算](check.py)

## 复算遗留控制身份

固定 EM Source `152fbe7fca3147669439bf2715a2d8bb648e4a90`。历史复制审阅 DR-289F116DBE89C6FA1339 的 FOLLOWUP_TASK 精确指定同一任务的旧刊物 TP2-39ACFC69F85D8661CFBF。历史跟进 DFU-2D40311F1784F024C5CA 的 REQUIRED 外部先行核验落实到该刊。新刊 TP2-0B9541A191FE5231A19B 前瞻性继承同任务，`supersedes_publication_id` 与迁移记录同时精确指旧刊，并在 OG-7190F25EA3CAE970C90A 下得到终局 RR-2280B8F2EFAAD8463C92 / DR-7EAFB91608E439734348。该刊的 DFU-0CB4D9BD4663AED702CF 记录 task-scope 归档、无后续刊物且不授予父级完成。[两个 DFU 与原始目标](source.json)

逐字段重算现行控制源的 canonical JSON SHA-256 截前 20 个十六进制大写字符。历史 DFU 使用原审阅、原 `TASK_SET_PUBLISHED`、原刊物列表时，原始 ID 应为 **DFU-2D01B09A46FE0376ACC4**，与保存的 **DFU-2D40311F1784F024C5CA** 不同。当前终局 DFU 用同一算法吻合。此处展示差异的输入和产物；历史文件的原始字节继续保留。[标识定义](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_driver_followup.py#L130-L146)

当前实现已有一种带前件摘要的 `EXISTING_PUBLISHED_TASK_BOUND` 修正。实测这一入口不能直接修复当前实例。`_existing_published_task_pins` 要求候选精确等于历史 review.destination_ref，且 materializer 显式传 current_publication_required=True，要求候选同时是当前刊。旧刊满足第一等式且已被继任，新刊满足第二等式却与历史 review 的路径不同。任何第三刊也不可能满足第一等式。此入口还禁止提供 `current_destination_continuation`。两个具体候选的直接更正 ID 分别是 DFU-36E48CE0A0F1C456EFA1 与 DFU-E541D30D3C2266293ADB，按该固定 Source 读取确切路径都得 404。证明依赖两个互斥条件，404 仅作旁证。此结论针对这个入口和具体旧 review，其他经授权的控制路径须另行验证。[准确目的与当前刊校验](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_driver_followup.py#L1019-L1035) · [创建入口](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_driver_followup.py#L1268-L1281) · [固定代码摘录和读回](filament_control.json)

**岗位交付。** 本地已将历史 follow-up ID 和“合法继任但精确目标不同”两个问题区分开，逐项比对了刊物、任务、父代、归档和对当前候选的失败前提。负责原生兼容实现的维护者可用上述具体记录作回归用例；真正的 Driver 须验证实际接纳接口、旧刊原字节、历史授权及全体当前子项、cohort 和 follow-up，才能作父级处置。外部环纤维对照可以供 owner 审查；重做六行文献或将环扩张记为母题恢复，都超出既定父目标。
