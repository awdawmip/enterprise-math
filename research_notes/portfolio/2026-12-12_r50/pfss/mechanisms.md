# 机制来源、可交换性与停门

## 已知资料

本轮按 `TP2-CED1A3712793223C0ABE` 的[发布记录](../../../../research_task_records/RS-PFSS-JUSTIFIED-NONDEGENERATE-NULL-MECHANISM/TP2-CED1A3712793223C0ABE.json)与[任务书](../../../../research_tasks/RS-PFSS-JUSTIFIED-NONDEGENERATE-NULL-MECHANISM_20260917.md)作作者侧推导，记录和任务书的 Git blob 分别为 `09080e5de3d2e607616c6df7bff13a378149c84b`、`6870ea3bb10d1632b93de2132a7839ebad435a5d`。沿用以下已暴露资料。

- [二阶模型结果 RR-9F084B92BE8261F3A8D7](../../../../research_result_records/RS-PRIME-FACTOR-SEMIPRIME-SHELL-SECOND-ORDER-DENSITY-NULL/RR-9F084B92BE8261F3A8D7.json)、[原摘要](../../../pfss2_20260916_71565a/RESULT_SUMMARY.json)、[固定执行定义](https://github.com/awdawmip/enterprise-math/blob/d54ef30d3d35228b6d1d3cdecfc221d9c1dbcdbc/research_notes/pfss2_20260916_71565a/RETURN.md)和[评审](../../../../driver_reviews/PFSS2_NULL_MISSPECIFICATION_DRIVER_REVIEW_20260917.md)。评审接受 A 在前三个发现尺度退化，以及 A、B 的确切协方差差异。执行摘要 SHA256 为 `f5fdb1d4d00f3e0ffa5247b16e39022d515fbbc70638a72e3f1d5115c7eac0df`。
- [有限窗结果 RR-4760E87D1D3AD2F6AFFA](../../../../research_result_records/RS-PFSSV-FINITE-WINDOW-NULL-IDENTIFIABILITY/RR-4760E87D1D3AD2F6AFFA.json)、[原返回](https://github.com/awdawmip/enterprise-math/blob/aa797af7e05247be440372cc476fe93919f92394/research_returns/PFSSV_FINITE_WINDOW_NULL_IDENTIFIABILITY_RETURN_D67A51.md)和[评审](../../../../driver_reviews/PFSSV_FINITE_WINDOW_NULL_IDENTIFIABILITY_DRIVER_REVIEW_20260917.md)。有限几何约束不能推出唯一概率律。原返回 SHA256 为 `6f5f141c62d6341ac630b97ec011c546046fb4ad8f2a06cd68b666e6255d57d2`。
- [固定设计的对称群与支持秩](https://github.com/awdawmip/enterprise-math/blob/0081ff2aebf04b29d7e29bc7ff57729ce8de5a3e/research_notes/portable_direct/PFSS_INVARIANCE_ORBIT_OBSTRUCTION_AND_EXACT_SUPPORT_RANK_20261202_a2763beb.md)、[重叠投影相容性](https://github.com/awdawmip/enterprise-math/blob/3315496ce07c5a4f9815559fb58984777d1e9226/research_notes/portable_direct/2026-12-02_r1_pfss_overlap_projectivity_e3fac649.md)及[联合区间纤维](https://github.com/awdawmip/enterprise-math/blob/00682674e250615e731c1f042e6ca0f9864326f7/research_notes/portable_direct/2026-12-03_onhour_pfss_joint_fibre_repair_ba7b6c74.md)。这些是作者侧前置分析，本轮使用其结构问题和定义，不将它们升级为正式审查结果。

## 先确定对象

原始对象为带 $X,\eta,p,q$ 和主箱编号的每个合法入射，平方和溢出标签保持既有范围。几何决定某地址能向哪些原读数贡献，真实素性由整数地址决定。合成配置允许另给一个占位 $Z_q\in\{0,1\}$，同一 $q$ 的全部入射共享此位。固定配额的纤维是满足逐项总数的所有配置。允许重读任一冻结主读数或联合读取这些读数，任意有限次重复都用同一配置。

[证书](certificate.md)所用入射列是这些读数的精确充分表示，未用的端点或对角观察仍可从原标签查得。读数差、配额、真实素性与带符号残差各自独立定型。对角观察、改变区间、真实历史或新观察的充分性不由主读数矩阵推出。按 [P000](../../../../p000_reality_foundation.json)、[心跳世界](../../../../definitions/HEARTBEAT_WORLD_NATIVE_X6_TIME.json)、[联合关系观察合同](../../../../definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json)及[残差保真合同](../../../../definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json)使用 BRC 的载体与纤维纪律。任务历史名称中的几何措辞不赋予原生空间新的对象。这里是外部有限组合分析，不从原生公设推出概率、素数可交换性或实际采样机制。

## 候选逐项检查

所有行均处在已暴露发现设计下。没有回溯声称盲性。凡保留原主因子与箱号的候选，即使已有外部随机来源，也都受[六个零行](README.md)限制。

| 候选及来源 | 额外前提 | 保留量与共享地址 | 破坏量或失败原因 |
|---|---|---|---|
| 真实固定素性，或只准真素数位置的删减。源自原对象定义 | 若还要求各层平均总数等于真实总数 | 共享同一 $q$，不占已知合数位置 | 非负亏量的期望为零，全部占位几乎处处固定 |
| 保留完整标签的设计自同构。见前置对称群分析 | 只用保留每个命名入射的置换 | 共享地址、配额及所有列标签 | 轨道内主读数全不变，轨道间权重无来源 |
| A 的格内重排。见二阶任务与返回 | 每个微格及轮筛余类内作条件均匀抽取 | 单次全局抽取，保留地址重用及各配额 | 真实素性和间隙可改变。即便放宽到同配额任意分布，也至少 426 行不动 |
| B 的带内循环移位。见二阶任务与返回 | 每带整体随机移位 210 的倍数 | 全局共享，保留带内轮筛总数和循环间隙 | 可改变与命名区间的对齐及跨带间隙。只用带配额已经至少 189 行不动 |
| 均匀或正加权固定总数。见有限窗结果 | 在共同配置空间上另给交换性或权重 | 全局构造时可保持共享地址与指定配额 | 几何不选择权重。各窗口单独给出的边缘律也未必可拼接 |
| 分行独立重排。对照有限窗评审 | 把同一地址的重复入射当作独立位 | 可保持部分单行边缘 | 若共享处两边均为非平凡独立位，出现不一致的概率为正，不合原载体 |
| 任意外部随机过程再限制到这些地址。任务允许的机制类型 | 须有独立来源及跨窗相容的联合律 | 单一全局过程可保持地址一致，其他保持量视过程而定 | 冻结来源未给出科学依据。即使另补来源，也无法给空箱分配正方差 |

表内 A、B 的数字为不读 $q$ 素性的结构下界，和此前按特定种子抽样得到的常量数含义不同。对于表首行，设真实位为 $P_q$，若要求 $0\le Z_q\le P_q$ 且某有限组满足 $\mathbb E\sum Z_q=\sum P_q$，则 $\sum(P_q-Z_q)$ 非负且期望为零，故该组逐点相等。若只允许这些删减同时要求保留实际总数，不能产生新随机性。

## 一个可区分的交换性反例

沿用已评审有限小窗 $X=100000,\ U=101000$。$419$ 是已核验的共享素数地址。另一个地址 $50189$ 在 $p=2$ 的区间 $[50001,50500]$ 内，满足

$$
50189=31\cdot1619,\qquad 50189-419=237\cdot210 .
$$

两者连模 210 的余类都相同。真素性向量的确定性点质量不在该对换下不变。对换允许改变占位时可作为指定合成机制，不能以余类相同为由断言真实素性具备该对称性。更一般地，若拟用对称群唯一决定条件均匀律，需要在指定支持上的分布不变性与传递性，或另给出不同的识别依据。原有几何只给出可讨论的群，未给出这种分布不变性。

## 返回边界

对保持原 480 项观察要求的全部候选，作者建议 `NEGATIVE_BOUNDARY`。没有可由某一额外概率假设单独修补的缺口，因第 0 箱连轮筛合格的主因子都没有。对任意后继合同，逻辑上至少须先有每个必需读数在共同可行支持上取到不同值的证明，随后还须有独立于已暴露结果的随机机制或分布不变性来源。本文没有删箱、调分母、改设计或提出新检验。对所有未来设计或真实素数现象均不作排除。两层保留数据未访问。
