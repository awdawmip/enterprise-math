<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129",
  "title": "共同尺度耦合可行域的完整覆盖与整数候选证书",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "Round72 的联合不等式已用于实际求解，现有固定 L1 壳半径尚无逐输入覆盖证书；有用的小宽度子族、同余收紧与候选成本待研究。",
  "next_action": "读取固定 Round72 联合可行域和列状态变换，从实际输入求一个有证明的覆盖范围或识别具体遗漏机制。",
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129",
  "parent_objective_id": "OBJ-POWER-RESEARCH-TRANSFER-20261124",
  "parent_objective_generation_id": "OG-F544DAB4BAD84437CB9D",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "NEW_DIRECTION",
  "parent_task_id": null,
  "successor_gate": null,
  "identity_lane": "POWER_TRANSFER",
  "source_refs": [
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/src/power/weapons/universal_zeta8_16sector_and_coupled_frustum_ifp.py",
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/docs/158_UNIVERSAL_16SECTOR_ZETA8_30B_COSET_SWAPPED_124B_XTR_T6_AND_COUPLED_FRUSTUM_IFP_MONOGRAPH.md",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/1509dd09816f4041d4af1716846eab9e0c61f4ee/journal/power/2026-11-28/20261128T075036%2B0800-mathematical-intake-round72.md",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124.md"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW; OPEN_MATHEMATICAL_QUESTION; NO_NEW_MATHEMATICAL_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 共同尺度耦合可行域的完整覆盖与整数候选证书

## 母问题与输入

研究具有共同尺度变量的整数可行域
\[
P=\{(q,y_1,\ldots,y_{k-1}):L\le q\le H,\quad |Ny_j-c_jq|\le Zq\},
\]
其中 \(N>0,\ 0<L\le H,\ Z\ge0\)，附加同余关系明确给定。输入包括这些数值、实际同余来源以及所用 \(U\in GL_k(\mathbb Z)\)。目标是完整覆盖 \(P\cap\mathbb Z^k\) 或其声明的同余子集，并刻画覆盖宽度、候选数或实际枚举成本。如果 \(P\) 只是原分解问题的外包络，保留外包关系及最后的整除/原关系验收。

坐标固定采用列状态 \(c=Ux\)。行格组合系数使用另一约定时须调整转置。此处是外部辅助整数几何；联合状态、残差及原生 X6 按项目定义分别保持类型。

## 固定起点与独立增量

科学起点固定为 POWER Round72 d34345569a774b8a3662d82b2636e0833bbfb608 的 coupled_frustum_wheel30_pendant_ifp。该版本使用中心附近的有限 L1 壳，通常半径7或8，分区后半径6。当前任务研究这些搜索区域的覆盖性，半径由实际输入与证明决定。

可复用精确体积
\[
\operatorname{vol}(P)=\left(\frac{2Z}{N}\right)^{k-1}\frac{H^k-L^k}{k}.
\]
体积、整数点数、同余纤维大小与算法访问量分别核算。可从支撑函数、整数宽度、分区或其他合适方法开始；方法由研究者依据实际证据选择。

与 RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124 的区别：已有任务研究多项式到格的保根编码及归约精度/认证成本；本任务在给定合法整数变换后，研究共同尺度可行体的完整覆盖和整数候选界。旧任务成果可复用，旧 owner 和原任务范围保留。本任务不依赖该任务先取得新结果。

## 目标与验收

取得声明对象族内的实质覆盖、有效宽度、候选数、终止条件或遗漏机制结论。成果给出适用条件、完整证明或可复算的完整有限证据；若交付枚举方法，证明其声明区域内不漏候选，区分已穷尽与未覆盖。

第一项可用成果可以是对实际 Round72 输入计算严格覆盖半径，核对原固定壳是否覆盖，并给出足够范围或可认证分区。也可以独立交付小宽度结构族、同余收紧、短完整候选表，或反驳一个明确覆盖主张的真实见证。成本按实际维数、位宽、宽度、候选量、变换和验收开销说明。

统一常数半径、全输入多项式复杂度并非本题所有阶段成果的前提。有限窗口、条件族和无界参数的特殊族均按实际命题范围验收。对一个方法的失败保留其精确条件，并说明仍开放的目标。

## 来源与交接

固定源码、专论及此前选题审阅见 source_refs。当前材料属于待研究问题与已有作者证据，任务发布不增加数学验收强度。新版本出现时先比较新增结论与当前未完成范围，复用已完成内容并保存差异；既有科学起点的字节和来源保持不变。
