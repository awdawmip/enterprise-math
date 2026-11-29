<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
  "title": "部分S2观测下跨嵌入真实分支的保留条件",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "Round73–75 已有前向S2筛选、Kantorovich局部反演和按根片分层，Round79四嵌入6/6恢复已记录；尚需把锚点局部证书提升为声明误差盒的全部允许原像覆盖，并证明混符号片到整数格的实际分离界。固定1/4陪集及100%逐片拒绝口径不足以支撑此目标。",
  "next_action": "固定实际观测盒、单位/相位范围和原像等价关系，复用现有局部反演，研究带残差与舍入控制的有限覆盖及安全删片条件；优先闭合一个实际有收益的非碰撞族，并保留碰撞邻域的明确回退集合。",
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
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
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/docs/155_CENTENNIAL_5RING_PARTIAL_S2_QUINTET_ZETA8_DEEP_SHELL_AFFINE_ENVELOPE_AND_ARC_JOIN_MONOGRAPH.md",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/1509dd09816f4041d4af1716846eab9e0c61f4ee/journal/power/2026-11-28/20261128T075036%2B0800-mathematical-intake-round72.md",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-TASK-PRECISION-COMPILER-20261124.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/159_CERTIFIED_SUPPORT_FRUSTUM_128B_IFP_HIGHER_KERNEL_VERONESE_ERROR_CERTIFIED_ZETA8_BRANCH_AND_PREFIX1145_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/161_BAREISS_FRUSTUM_IFP_10D_VERONESE_KANTOROVICH_ZETA8_GHOST_FIBER_R290_AND_R856_EC49GCG_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW_ROUND79; OPEN_REMAINING_MATHEMATICAL_QUESTION; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 部分 S2 观测下跨嵌入真实分支的保留条件

## 母问题与输入

给定代数壳层的实际可用观测、精确公共量、系数误差盒、单位/相位范围及分支等价关系，构造覆盖全部允许真实原像的有限候选集合，并证明删除候选的充分条件。原像只需按声明的全局符号、单位或因子交换等价保留代表；量词及等价关系必须明确。

研究从 \(\mathbb Q(\zeta_8)\) 的双嵌入开始，可纳入 \(\mathbb Q(\zeta_{16})\) 的四复嵌入。复嵌入是外部辅助表示，保留联合来源、符号与项目原生 X6 的区别。此任务具体研究代数壳层逆像，区别于既有一般任务精度编译器。

## 已有成果

Round73 已有前向 S2 一致性筛选和碰撞条件识别。Round75 已给出 holomorphic Kantorovich–Landen 局部半径及按平方根片分层；作者60例中，未分层 top-1 被 ghost 锚点胜出31次，分层保留得到60/60真实因子落在候选半径内的记录。Round79 四嵌入恢复在6例带壳层信息的256位输入中6/6成功。上述是已有理论工具及有限实验起点。

局部锚点附近的逆存在/唯一性，与一个完整观测盒的全部原像覆盖不同。Round75 实现仍有固定步数 complex Newton 和相位筛选，局部扰动界需纳入实际 Newton 残差和数值舍入。Round79 的 ghost_sheets_rejected_rate 直接来自因子恢复成功率，不能作为逐片拒绝计数；其浮点分数阈值需要独立分离/误差论证。

## 当前数学问题

设 \(K=\mathbb Q(\zeta_{16})\)，\(S_1\in K\setminus\{0\}\)，并给定精确 \(S_1^2\) 的所有嵌入。若拼接的平方根片由某个 \(T\in K\) 实现，则嵌入单射给出 \(T^2=S_1^2\)，域性质推出 \(T=\pm S_1\)。所以除全局同号外的混符号片一般不属于 \(K\)，不能统一说成 \(K\) 内的固定四分之一有理系数陪集。近似观测下，混片到整数格的定量间距仍须按输入族证明；非成员性本身不提供统一0.25距离。

本题要求在声明观测族内建立有限 patch/候选集合的覆盖，处理局部半径、残差、舍入和允许域边界；安全删片需要证明整片与合法原像域不交或具有效正分离量。可以先完成非碰撞的条件族，并对碰撞邻域保留明确回退集合；也可提出具体遗漏见证、精度阈值或必要分支数结论。方法由研究者据实际结构选择。

## 验收与交接

交付前向关系、可用观测、全体允许原像的范围、候选及其证书，说明覆盖与删除的量词，并给可复算实例或完整有限证据。成功恢复一个真实因子的实验按其实际范围报告；若目标只是每个等价类保留一个代表，应在任务实例中明确。

本代保留第一代任务及来源，更新开放前沿而不重做已有前向筛或局部公式。任务发布不形成执行领取或数学验收。证据和详细来源见 research_notes/portable_direct/2026-11-29_power_round79_taskset_refresh.md。
