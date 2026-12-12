# 精确来源、历史负证据与执行续接

## 1　证据界面

依据[任务](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_tasks/RS-BRC-SHOR-PROJECTED-ALLOCATION-CERTIFICATE-20261002.md)的 Frozen inputs、Hard target、Success 与 Existing-tool coverage 四节。原程序未到手时，任务允许先交符号接口和小域元数据。任务、结果、审查和既有证据等级均未改动。作者 `EM-DVR-3EFD0A` 已知以下旧结果，本稿没有独立审查身份。

| 来源及位置 | 本稿所用内容 |
|---|---|
| [S6 §§1–3](https://github.com/awdawmip/enterprise-math/blob/89ccdcd338fd99f7176ddb2cdfd4e2d5fb4c10e4/research_notes/BRC_SHOR_JOINT_PLAN_S6_A914_20260930.md) | 两条 S5 归属分开，共同基线及联合规划 |
| [S11 计数与等价类、两轮完整成本、来源与边界](https://github.com/awdawmip/enterprise-math/blob/98b1b5750901763c668d54822ea07d597b26222d/research_notes/BRC_SHOR_ALLOCATION_QUOTIENT_S11_46C44DD0_20260930.md)及 [RESULT](https://github.com/awdawmip/enterprise-math/blob/10dde095fef0f67c984ff9d4f034c47b008429d5/research_notes/BRC_SHOR_ALLOCATION_QUOTIENT_S11_46C44DD0_20260930_RESULT.json) | 远端极大域、同型带交换、整体无序掩码、历史第 13、19、24 包 |
| [S12 来源与冻结、新资源证书、检查及实际结果](https://github.com/awdawmip/enterprise-math/blob/f70fffa56cad8d2e993276222df4c27fcc709967/research_notes/BRC_SHOR_EFFECT_CERT_S12_6B33B2CEAEBC_20260930.md)及 [RESULT](https://github.com/awdawmip/enterprise-math/blob/8502bd77ef3a09f64bedfb81840c5904e63f2a41/research_notes/BRC_SHOR_EFFECT_CERT_S12_6B33B2CEAEBC_20260930_RESULT.json) | 附件分支 4096 扩展单元上限、完整类型、最近大包各项 |
| [S13 同输入配对与区别、实际全成本](https://github.com/awdawmip/enterprise-math/blob/5ac417a230d0325c872009724675d132e52fa7c6/research_notes/BRC_SHOR_MARGINAL_COST_S13_9EB73CFB_20260930.md)及 [RESULT](https://github.com/awdawmip/enterprise-math/blob/b889984c9eb7a3e6742246a5f50cc1a1cabfb4d7/research_notes/BRC_SHOR_MARGINAL_COST_S13_9EB73CFB_20260930_RESULT.json) | 沉没/未付费用分离，轨迹变化不能相加影子菜单的局部差 |
| [S14 预测与选择结果、全成本与内存](https://github.com/awdawmip/enterprise-math/blob/56a33d993bc05f53e942b106c61251a60d26a109/research_notes/BRC_SHOR_ONLINE_CALIBRATION_S14_9EB73CFB_20260930.md) | 校准改善未抵达改选 |
| [R6 §§1–3](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_notes/portable_direct/2026-12-01_r6_brc_shor_support_extension.md) | 源支持、延拓、联合见证和全阶段计量 |
| [两带投影 §§1–3](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_notes/portable_direct/BRC_SHOR_PROJECTED_SWAP_ORBIT_FIBERS_20261202_10571d66.md)与 [多带前缀 §§1–4](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_notes/portable_direct/2026-12-02_r1_brc_shor_multiband_prefix_7e77b955.md) | 同型带交换、稳定子、重量前缀与异质价 |
| [既有第十轮的联合延拓、同源置换、收费和全阶段上界](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_notes/portable_direct/20261118_fair_queue_6b0fba/tenth/allocation.md)与[顺序定理 §§1–3](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredthirtieth/order.md) | 同源跨带同步置换，异质价格匹配，按角色分组后的最优接入 |
| [T6 原模块](https://github.com/awdawmip/enterprise-math/blob/403a68b726328b48d6490ceab992bfed448603b2/src/enterprise_math/composition_safe_collapse.py) | 直接调用 `descends_through` 与 `fiber_constancy_witness`，T4 用真实延拓重数，T8 用同一分配的联合关系 |

本稿增加四个整数的逆问题、异型终态重叠公式、随**两带大小分拆**局部改变的循环置换、三个分拆的充分条件、直接相位接入与可分离价的一次汇总，以及无需先展开分配的稀疏式检验。此前已有源类置换和带交换。一般轨道计数、容斥、动态规划、布尔多项式和缓存不作本稿原创主张。

## 2　保留原件边界

- 远端 S11 源程序 `allocation_dp.py` 的 SHA256 为 `4e2a88103fbec9ace91adcf18eef5dfdf4af469348470f7faac8d38b490a8338`。S10 父压缩包为 `a09d07c5a384dc292bada104309fc0a99c3783d59b3ef37a34cd0b79597c5701`。
- S12 附件支程序 `quotient_certificate.py` 的 SHA256 为 `74eb5ef380affc0998c51b767750faad4cbebc07d254ccb87152518c5f7e3f67`。其直接父程序 `compressed_allocations.py` 为 `604347f65b8541239caae3d30ab133bc65f529b26b0121ef7feba5079dc43cfa`，父压缩包 `7daa65dcd31792004f2cb0425b85ae5b5ba3542e201fdea5b67ea98eccb81a9a`。两个 S11 不能交叉充作同一次运行。
- 现有工作树与已检索的研究物料未取得这两份可运行的完整原包。这里仅用公开报告、结果及可验证的工具代码。未推断原件已经丢失。S5-A/W8、S5-B/W16 还保留原身份争议，旧中断与未发布记录按原状处理。
- S11 大预算救回三个管理包，但对 S10 的严格剔除、专属源移除、科学节省均为零，整体仍慢于 full。S12 实际所有大包均被证书拒绝，两预算均零救回、零改选、零科学节省，全部慢于 full。S13 大预算相较继承策略少 446954 个 ONLINE 五维工作计数，仍高于 full 1113557，总时间未稳定胜过 full。S14 没有改选或科学节省。

## 3　原包取得后的预置协议

仅供后续取得原件时核准执行。本次没有原 48 请求实验。下列输入、变体和回退规则在未来任何实际请求计时前锁定。

1. 两支分别验证以上 SHA256、各自父包链、原协议、历史中断和共同 PLAN `dd5b37bd2887317335cb3443c8df03148ea21508e92d0fcc406e88e119087339`。先逐项核对[计数假设](inverse.md)，若实际计量不同，停止该假设下的原包比较并记差异。保持 N21/a2/Q512 外部参考、父系数 65000 与 195000、48 请求、第 37 请求前内部变更、全 10752 联合行、原完整 BRC/Ring 计算及独立原验证和原文输出。已有模板费用保留。沿 P000 及原有科学类型，禁止由布尔管理支持合并科学符号、相位、频带或支路。
2. 每支各跑三个方法 F、O、C。F 为该支 full，O 为该支原策略，C 在该支原始未完成界上加本稿证书。已可完成和原小包路径原样保留。对 C，先验证域、联合静态支持和真实费用合同，再试显式类型投影。仅在 AA 的三种指定分拆上按源描述符字典序试单换位，逐分拆选首个已证者，其余保留。只有原支语义允许时才使用极大域。候选最优见证不得混拼。实际扩展单位必须覆盖所有剖面、合法接入、汇总及按原合同应计入的附加处理。证据不足、超 4096、求证资源无法预先限定或任何静态依赖不明，按原安全界回退或保留未证明的区别。若执行超已证上界，记方法失败并保留诊断，禁止返回部分最小值。
3. 直接从原表达式读取稀疏式或证据；若必须另做无界展开才可取得，停用这一步。静态检验只准使用请求时已知的控制与键名。不得观察未来 PLAN、真实行长、摘要 payload、策略时钟、答案或未选路径反馈。原停用与结构变化恢复规则保留。索引扫描、缓存构造和失效、终态证明、原流程未付费用、回退、输出和核验全部记账。已付管理费不重复参与同一步的边际选择。保留读后改选反事实与整轨迹工作量两本记录。
4. 每支、每预算独立跑六轮，方法顺序 FOC、OCF、CFO、FCO、COF、OFC。依轮号交替先小、先大，分支先后同样轮换。脚本和输入散列在实际启动前固定。每进程含启动、导入、核验、预处理、缓存、管理、科学运算、完整参考和原 JSON 写入、刷新、强制落盘、读回、退出。记录墙钟、进程 CPU、操作计数、实写实读、峰值 RSS、父系数占用、元数据峰值覆盖范围以及所有失败。按包披露救回、严格剔除、摘要读取、改选和失效，再按整轮列科学计数及全费用。未完成和失败的轮次不得补作正收益。
5. 任一完整输出、共同容量、收费或真实标签见证不符即停止该变体。若实际所有回退包仍无法处理且更强界未改变选择，则关闭该变体的调参续集。只有原目标显示净收益后才开启泛化实验，预置改动仅把第 37 请求前的内部叶变更移至第 31 请求前，方法与门槛不变，且先由原全算独立确认输入确实合法。不得用这种变化输入替换当前原目标。

这份执行接口不承诺原 EffectForest 必可写为稀疏式，也未断言真实历史第 19 请求具有所需的三个同步置换。原件到手后最先值得核对的是最近包的计量合同与三处分拆上的联合恒等式。
