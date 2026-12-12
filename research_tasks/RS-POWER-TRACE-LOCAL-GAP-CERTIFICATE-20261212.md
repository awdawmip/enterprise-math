<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-TRACE-LOCAL-GAP-CERTIFICATE-20261212",
  "title": "从局部迹表认证周期行内的长空段及跳转收益",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "周期行秩跳转已证明正确。原 A、B 只在离线完整半支持诊断后确认无内部多点收益，N=35 的已知单位宽单点右半控制可跳段。怎样从局部小表或已付费流前沿低成本认证新的多点跳段仍开放。",
  "next_action": "固定判别时允许读取的信息和成本，给出可核验的行内多点跳过证书，或构造具有同一可见摘要而内部收益不同的实例。以父单遍、既有秩跳转和窄窗逐迹判定为参照。",
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-TRACE-LOCAL-GAP-CERTIFICATE-20261212",
  "parent_objective_id": "OBJ-POWER-RESEARCH-TRANSFER-20261124",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "NEW_DIRECTION",
  "parent_task_id": null,
  "successor_gate": null,
  "parent_objective_generation_id": "OG-F544DAB4BAD84437CB9D",
  "identity_lane": "POWER_TRANSFER",
  "source_refs": [
    "https://github.com/awdawmip/enterprise-math/blob/b4c35e771d1a308fce309189d178058c1c118b5c/research_notes/portable_direct/2026-12-05_power_modular_trace/EM-DIRECT-FCB02A_return.md",
    "https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_recovery.md",
    "https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_validation.json",
    "https://drive.google.com/file/d/1QaqCtQ_umDeBYYvG_0BZGsGvNP8VrWi_/view?usp=drivesdk",
    "https://github.com/awdawmip/enterprise-math/blob/9c39d09c68bb0314f556216d9d125536ef7a52ff/research_tasks/FACTOR_BLIND_QR_CRT_PREFIX_INDEX_COST_20261013.md"
  ],
  "dependencies": [],
  "evidence_status": "DIRECT_RESEARCH_CHECKPOINT_20261208_OPEN_QUESTION_NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 用局部迹表认证周期行内可跳过的长空段

## 要回答的问题

给定四个局部单位迹支持的有序投影和查询区间，能否在没有遍历完整半支持的条件下，从局部表或已经付费取得的流前沿，提前证明某些行内有多个连续待处理点可安全跳过？确定证书在哪些输入上值得使用，计入证书本身的成本。也可以对精确定义的一类可见信息证明其辨别能力的边界。

## 接手位置与已知界

从 [POWER 第 25—31、33 节](https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_recovery.md) 接续。对可逆的局部因子 \(x\)，令 \(S_m(N)=\{x+Nx^{-1}\bmod m\}\)。使用四组完整局部支持及既定 CRT 投影，\(U\) 是左半规范和，\(V'\) 是裁剪后的右半周期提升。在规范窗口 \([c,c+W)\) 内保留同一组的整数和及实际周期偏移，不能混用不同见证。这里是辅助整数迹观察，原生 X6 的语义沿用项目定义。

父版本单遍合并。秩跳转版本在右流越界或活动队列为空时安全前移。对短窗口或长窗口余段，行头更新节省为 \(K-r+E\)，其中 \(K\) 是跳过的逻辑点数，\(r\) 是实际修复行头数，\(E\) 是未再访问的左尾段长度。已有充分条件 \(G_V\le W+\delta_U\) 排除左侧内部逐行多点收益，交换两侧给出右侧条件。\(G\) 是半支持的最大周期间隙，\(\delta\) 是行内最小周期间距的有效下界。原 A、B 双向满足，positive 仅左侧条件失效。失效本身不能证明有多点收益。旧 \(G\) 来自离线完整遍历，不能作为新选择器的免费输入。

固定 \(N=35\)、模数 \(13^e,17^e,8,1\)、窗口 \([12,13)\) 的单点右半族是机制控制，已有 \(e=2\) 行头更新 8108→71。直接逐迹判定在宽度一时只查一个整数。只放大指数、重报这一族或只靠终端尾段节省，都没有解决新问题。

## 首次可执行工作与交付

先写清判断时能读到的局部量、已访问行头和付费索引，再给一个可核验的正证书或可见信息相同而跳转收益不同的实例。升序删除严格小于阈值的点，降序删除大于或等于阈值的点。证明有限裁剪、跨周期、等号和空队列处理正确，保持精确整数提升、唯一输出以及原本可用的因子重建。

正面结果须对一个新声明的非退化输入族证明至少一次内部同一行跨过两个以上待处理点，或给出可核验的累计 \(K-r>0\) 下界。优先考虑两半支持均非单点且允许窗口位置或宽度变化的族。给出何时采用或放弃跳转的明确条件。比较父单遍、原秩跳转与新方法，窄窗再与逐个整数做局部判定比较。对构表、投影、排序、索引、判别、二分、堆修复、候选输出、额外空间和位成本逐项计费。区分内部收益与 \(E\)，区分单次和有依据的摊销。若只证明逻辑工作量变化，按该层报告。

若证明某类局部摘要不能区分正反例，须明确摘要、允许的补充访问及不可能性量词，给出可复核构造或下界。仅仅一次变慢、原充分条件的逆命题失败或全表重扫，不足以排除其他证书。若当前分支已等价于逐项扫描，给出成本等价或反例，保存最小剩余缺口后停止这条分支。

## 复算依据和范围

从 [验证数据](https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_validation.json) 的 gap_seek_extension.fixed_window_comparison 和 offline_cyclic_gaps 读取既定分组、方向、输入及端点。原 A、B、positive 的候选数为 86024、115818、18398，内部节省 \(K-r\) 为 0、0、812，终端 \(E\) 为 0、0、3。改动枚举路径时，核对全列表排序哈希、数量、最小值和因子结果。保留原划分作对照，另选划分需独立标记并计费。原 A、B 不要求违反已证的禁跳条件。

取得 [冻结原型和此前数据](https://drive.google.com/file/d/1QaqCtQ_umDeBYYvG_0BZGsGvNP8VrWi_/view?usp=drivesdk) 后按 README_REPRODUCE.md 恢复父包，入口为 evidence/gap_seek/probe/four_list_stream.py。归档 SHA256 为 b62f28bdf82c9ae8cd3a76d10e4f80ad97e1b74700ee099de5fcb6effc380fc2。返回证明或限定障碍、算法描述、成本比较、可复算输入和证据位置，清楚注明未解决的范围。

本题首次把 [直接研究记录](https://github.com/awdawmip/enterprise-math/blob/b4c35e771d1a308fce309189d178058c1c118b5c/research_notes/portable_direct/2026-12-05_power_modular_trace/EM-DIRECT-FCB02A_return.md) 中的行内跳转判别问题登记为独立任务。该记录没有前置正式 Task 或已接纳 Result。既有 RS-FACTOR-BLIND-QR-CRT-PREFIX-INDEX-COST 研究公共平方剩余轮的前缀 rank/select，此处固定已有周期流，研究在其运行前或运行中可得的多点跳转证书。可独立于附加模通道的块筛选继续。
