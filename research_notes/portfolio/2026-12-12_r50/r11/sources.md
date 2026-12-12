# 依据、复用和执行边界

本轮是作者对扩展输入的条件推导。沿用 R11 给定的六轴几何、地址编号、闭边界、余时层、门、反馈和观察。本轮没有从基础公理唯一选定该本构，也没有把端口标签或计数投影当成新的原生几何。

## 公开字节与前序结论

以下相对仓库根的路径和 Git blob 均在 `403a68b726328b48d6490ceab992bfed448603b2` 核对。R11/R10 的科学版本固定为 `88e814717bd60144e6a5add07fc4ab596d483b62`，其公开字节与下列两个 blob 一致。用 \(F\) 表示目录 `research_notes/portable_direct/20261118_fair_queue_6b0fba/`，仅为本页省略重复前缀。

| 资料和定位 | Git blob | 本轮用处 |
|---|---|---|
| [R11](../../../HEARTBEAT_ACTIVE_CYCLE_CCBF9335_20260930_R11.md)「定理与当前状态」「原闭环的直接解析证书」 | `a2465a5649d41ad5da1a409dcdb6b637030219cb` | 完整场、真实时标、六相、逐标签可加流 |
| [R10](../../../HEARTBEAT_RELEASE_FEEDBACK_CCBF9335_20260930_R10.md)「新机制与一般证明」 | `316071d255ce5f1859675328112d6bb9236a34b0` | 接触轮换、同拍交接先于释放、每组即时反馈 |
| [原任务](../../../../research_tasks/RS-R11-ONE-TICK-DELAY-ATLAS-LOCAL-REPAIR-20260930.md)「Frozen inputs and scope」「Hard target and required outputs」 | `e89fd9a86aa0d1224403ac5f7643fc6565f3cce3` | 旧输入仅 144 个单拍额外延迟，状态相等须逐字段，预算上限 |
| [原发布记录](../../../../research_task_records/RS-R11-ONE-TICK-DELAY-ATLAS-LOCAL-REPAIR-20260930/TP2-D90E968EA0178B9BD0DE.json) | `d24fc300eef711f2c46ef96fe9c09d27c0538771` | 定位既有任务，不更改归属 |
| [\(F\) fiftyeighth/delay.md](../../../portable_direct/20261118_fair_queue_6b0fba/fiftyeighth/delay.md)「恢复、偏移与可并行的扰动」「一步局部修复与整数守恒」「可复核的两个执行路径」 | `1cf24f1297c8cea2fe7dc6e399ad75219274ccd3` | 已有单拍输入、端口 2 不超过一拍的原释放日历充要条件、定向库存梯度及旧原包运行 |
| [两档稿](../../../portable_direct/2026-12-02_r2_r11_two_tick_delay_phase_front_01903507.md)第 2 至 6 节 | `eba2e0e6f64ea0705b58162c549ffc18766b3156` | 有界小扰动的首个错门、方形传播和三条轨道 |
| [任意延迟稿](../../../portable_direct/2026-12-02_r1_r11_arbitrary_delay_maxplus_orbit_e9bf8a74.md)第 2 至 7 节 | `1d5767ba703fc82d06312a0db00761f04f1a6f1a` | 无界有限迟到、清空后的最大加法递推、最终三轨、无界累计差和剩余问题 |

主稿第 1 节的基本恒等式和第 3 节开头的原日历不变条件均为旧结果。本轮新推进的是在 \(M-1\) 处仅取两个最小计数的判据、\(M-3\) 至 \(M+12\) 的锐窗口、单槽全部延时层与入环日期、同一条边双槽的七拍转九拍、任意初始迟到时按日期分段求前缀，以及对应复算。未主张一般最大加法矩阵、反复平方或二进制查找的新颖性。

## 运行输入

[check.py](check.py) 启动时逐字节核对下列五项 SHA-256，完整值见 [results.json](results.json) 的 `pinned_files`。

| 路径 | Git blob | 实际接口 |
|---|---|---|
| [src/enterprise_math/brc_weighted_recurrent.py](../../../../src/enterprise_math/brc_weighted_recurrent.py) | `4e6b3132580e3cd70a20a0d8bd4d28792b961afb` | `recurrent_mass_power`，与原 `643a098b7ae08a4fb88c1c8f4f7e65502a7904f2` 核指纹相同 |
| [\(F\) sixtyfifth/feedback_check.py](../../../portable_direct/20261118_fair_queue_6b0fba/sixtyfifth/feedback_check.py) | `f52392be18f292926dca7add849ed1b10d752457` | `Positive.add`、`Positive.gap`、`burst` |
| [\(F\) fiftyeighth/delay_local.py](../../../portable_direct/20261118_fair_queue_6b0fba/fiftyeighth/delay_local.py) | `8b4e15b63a460c2b647305c121bac1b1dcd038a6` | `repair_one`，本轮强制八个材料行都重算 |
| [research_checks/r11_delay_atlas/verify.py](../../../../research_checks/r11_delay_atlas/verify.py) | `0c18397816138a0bb445c062d73092a73e3077c8` | `check_manifest`、`orbit_field`、`expected_labels`、`MATERIAL`，只作固定数据和标签核对 |
| [research_checks/r11_delay_atlas/INPUT_MANIFEST.json](../../../../research_checks/r11_delay_atlas/INPUT_MANIFEST.json) | `bc76ba71398d9786e4d32f2c9ad4b3e86d8bd185` | 核对旧模型清单及 42 个成员的公开索引 |

以上不要求原始私有 ZIP。原 R11 包 SHA-256 为 `e5f24f3777233ec7597d1f7e50a720bbcc097a6f3d6ec9f2567f08bc01b6f344`，本轮未重新取得，不声称复跑其 `test_cycles.py` 或重新核验原坐标表。没有更改旧 `verify.py` 的 `rehydrate`，其 \(1\le r\le4\) 仅适用于旧合同。当前执行路径对输入各份先以正加得到 \(r+d_s>0\)，本批最大 185。后续新发射仍为 1、2、3 拍。此执行证明公开实现和已给规则的一致性，未断言原 ZIP 对所有大整数输入均已测试。

## 到公开实现的逐字段对应

1. 六相初值来自 `orbit_field` 的 \(q,p,w,b\) 和独立时间戳 \(a+1\)。真实材料位置为 728 至 735。只改指定源、角色、端口的初始余时，原始质量 1 的槽合并时正加。闭域总正质量 48。全域未改变地址和邻接。
2. `full_step` 给 `repair_one` 的比较参数在八个材料地址各放一个不同的接触标签，使 `dirty` 包含全部八行。该比较参数只决定工作集合。被实际推进的状态仍是原 \(s\)，材料字段全部重算并断言大小为八。非材料无库存，完整 5,832 个 \(b\) 先按轮换表计算，材料行由更新后的实际值覆盖。墙行原样保留，始终为零。
3. 旧核逐行从所有实际前驱接收真实到期份额。\(r=1\) 交接，\(r>1\) 以验证过的逆加差变为 \(r-1\)。同拍新发射写入另一在途表，不可能回到本拍输入。每个材料点用本拍自主轮换后的接触值和交接后的三类 \(q\)，调用公开 `burst` 逐组执行。只有 0 开门，完成一组即反馈 1，故实际次数为 0 或 1。正扣量恰是对应三个角色各一份。释放直方图在 0 项为 1，故端口发射的角色等于端口编号。
4. 完整行事件转成 `groups:v:0`、`commit:v:j:j`、`handoff:v:j:j`。每拍每标签至多一行，碰到同一在途槽的多份质量已经合并，按合并后的正质量交接。没有事件的标签为零。累计账本和真实时间戳调用正加。接触、角色轮换用固定表；标签、索引、排序、断言和摘要属验证层。
5. 正加的第一次请求调用旧 `Positive.add` 的四点两路径图，用固定 BRC 核的二次幂读出两条路径总质量，内核有自己的精确有理数实现。命中有序参数对缓存时复用同一已算正值。逆加差先给非负候选，再由同一正加接口验证。直接沿边投递已有单位不另声称一次加法。主路径未调用旧 `verify.tick`，也未用普通整数状态模拟器取代公开 BRC 逐拍核。最大加法计算只作解析预测和观察核对。
6. 每一含起点的状态逐项比较所有 \(q\)、带剩余时间的正 `pending` 字典、所有墙行、全部接触值及真实时间戳。每拍比较完整具名增量和累计量。另在实际场列表中查第一对相隔 6 拍的相等场，核对更短周期均不成立、此后全段相隔 6 拍一致，并与原六相做完整字段比较。由确定性，若新环与原环有任一公共点，两环必相同，故只需比较新环入口与原六相。各比较不以 hash 相等代替字段相等。
7. 终段六拍再核对全部 56 个具名累计偏置。组数与承诺数相对基准的缺额是 \(G^0(h)-G^0(h-3L_i)\)，其中 \(G^0\) 计数基准释放时刻。交接用 \(h-\delta_j\) 替代 \(h\)。这一终段已跨过清空后的必要回看长度。形如 `same_field_deficit_9` 的场能在同一时钟与原场相同，同时每个累计标签都少 9。

## 成本解释及未做项目

[实测](cost.json) 的时间字段来自单核顺序运行。缓存字节是按对象身份去重的可达 Python 大小，峰值 RSS 包括解析计算、全场历史及验证。首次 BRC 正加和缓存复用合计包括逆加核验、初始注入、核对原相位和账本；逆加核验是它们中的子项。9 位只指这批逐拍 BRC 加法的最大输入或输出位宽。图的边权为两个非负参数及单位，二步矩阵中无其他更大值，四步全零。大日期解析观察另计。单个案例保存至多 257 个全场用于查首次重复，完成后释放。输出是一份可重算的汇总及逐例预测数据，不含全部逐拍场。未比较局部更新与全核的端到端速度，也未申请旧任务验收。若要确认原包行为，需要在同一固定原件上逐拍以相同输入、同一字段合同做第三路对照。
