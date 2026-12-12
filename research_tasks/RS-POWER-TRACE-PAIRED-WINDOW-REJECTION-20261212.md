<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-TRACE-PAIRED-WINDOW-REJECTION-20261212",
  "title": "保留逐值数值窗口和共同模见证的整块排除证书",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "模 37、41、43 对同一候选的筛选有效，旧联合包络在原 2 点块只识别 27、43、0 块，4 点块均为 0。尚缺保留窗口所属右值及共同配对、能在全部候选形成前使用的可计费证书。",
  "next_action": "先用任务书中的两对小例检查窗口归属和共同见证，再固定表示及允许访问，证明整块拒绝的可靠性并与原包络、逐点和逐候选检验同口径比较，或给出限定模型的必要信息界。",
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-TRACE-PAIRED-WINDOW-REJECTION-20261212",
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

# 保留每个右值对应窄窗口的联合模筛选

## 要回答的问题

能否在逐个枚举全部候选配对之前，安全排除同一右周期行的一整块值，同时保留每个右值对应的左窗口以及三个模通道要求的同一对见证？给出有成本界的证书，或证明某类压缩在声明条件下必然失去足够的判别力。

## 精确关系

沿用 [POWER 第 26、29、32、33 节](https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_recovery.md) 的辅助整数迹观察。\(U\) 为左半规范支持，\(B\) 为同一右行中连续的周期提升值块，\(E_0\) 是此次查询的整数周期偏移。对 \(v\in B\) 记

\[
I_v=[c-v,c+W-v),\qquad T=E_0+u+v.
\]

只有在不存在同一对 \(v\in B,\ u\in U\cap I_v\)，使每个 \(q\in\{37,41,43\}\) 都有 \(T\bmod q\in S_q(N)\) 时，才允许拒绝整个块。局部集合为 \(S_q(N)=\{x+Nx^{-1}\bmod q:x\in(\mathbb Z/q\mathbb Z)^\times\}\)。可保守保留不确定块并交给逐项检验。若声称精确判空，还须证明反向蕴含。保持 CRT 共同来源、周期偏移、唯一输出和整数重建，沿用项目的原生 X6 与辅助观察之分。

先核对以下抽象配对例，随后自行选择表示。取 \(N=35,c=E_0=0,W=1,U=\{0,12\},B=\{-12,0\}\)。两个合法数值配对都给 \(T=0\)，在模 37 下不通过。把窄窗并集与 \(B\) 再做笛卡尔积会引入 \((u,v)=(12,0)\)，其 \(T=12\) 在三个通道都通过。丢失窗口所属右值的标签会漏掉一次可行的整块拒绝。这个例子只检验配对语义，未要求它来自完整 CRT 半支持。另应覆盖各通道通过的配对互不相同、半开端点、负提升和跨周期情形。

## 已知结果和对照

此前将每个 \(I_v\) 合并为宽包络 \([c-\max B,c+W-\min B)\)。即使要求三个通道使用同一配对，仍会放入窗口外组合。严格密度障碍只针对已声明的单通道包络。相同原始行顺序、从行首连续分块、尾部不足整块另计，已有完整离线真值如下。每个三元组依次为总块数、真实联合空块数、旧联合包络识别数。

| 输入 | 2 点块 | 4 点块 | 3 个通道过滤后候选数 |
|---|---|---|---:|
| A | 15092 / 7253 / 27 | 7546 / 1738 / 0 | 10835 |
| B | 28224 / 17068 / 43 | 14112 / 5173 / 0 | 13992 |
| positive | 2331 / 896 / 0 | 1134 / 180 / 0 | 2245 |

以 [验证数据](https://github.com/awdawmip/power/blob/788c94ee73e309f145ec10cf6cbe3cd3a230562e/docs/modular_trace_validation.json) 的 gap_seek_extension.offline_structure_diagnostic、offline_structure_controls 和 fixed_window_comparison 为冻结依据。核对候选数量、完整排序哈希、最小值及可用的因子结果。原单点精确检查识别联合零度右值 20938、43900、2916。不得在实际输出中遗漏尾块。新增划分单列并说明覆盖及代价。

## 交付与停止条件

给出证明、可执行伪代码或原型、复算数据和完整成本。新算法须说明如何在判定前取得信息。对比旧联合包络、逐点精确检验、基础候选逐对短路过滤。计入预处理、索引存储、窗口定位、位运算、配对及模判断、保留块的回退和完整输出。分别报告块数和右值数，列出可拒绝总量、实际识别、漏拒与误拒。安全性要求误拒为零。已有离线全半表和全部配对只作真值，若使用此类工作则必须付费并明确其用途。

正面交付应在相同成本口径下，证明一类输入上能提前安全识别旧包络漏掉的空块，量化避免的配对工作以及取得这些判定所需的代价。原固定窗口或另行说明的新完整支持族均可检验。有识别增量但未获净收益时，保留实际边界。另一种有效交付是对明确的标签、摘要或索引模型给出不可区分实例、必要信息量或成本下界，指出哪一种联合关系必须恢复。若方案先枚举全部真实配对再判空，或只是重现旧宽包络，记录具体退化原因后停止该分支。单次计时或上述已知反例本身不足以完成问题。

[冻结证据和原型](https://drive.google.com/file/d/1QaqCtQ_umDeBYYvG_0BZGsGvNP8VrWi_/view?usp=drivesdk) 的 SHA256 为 b62f28bdf82c9ae8cd3a76d10e4f80ad97e1b74700ee099de5fcb6effc380fc2。按 README_REPRODUCE.md 恢复父包，离线对照入口为 evidence/gap_seek/structure/trace_structure_probe.py。保留数学推导、代码、输入以及结果的可复用位置。

本题首次将 [直接研究记录](https://github.com/awdawmip/enterprise-math/blob/b4c35e771d1a308fce309189d178058c1c118b5c/research_notes/portable_direct/2026-12-05_power_modular_trace/EM-DIRECT-FCB02A_return.md) 中的联合配对问题登记为独立任务。来源没有前置正式 Task 或已接纳 Result。既有公共平方剩余轮前缀索引任务保留原范围。本题可以从父单遍流直接开展，无需等局部间隙任务完成。
