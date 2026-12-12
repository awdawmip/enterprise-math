# 复算、旧证据与本次执行

## 不取原包时

从本目录运行 Python 3.10 以上标准库。前三个程序只读本目录精确律和同仓库第 131 轮的二项式检验。它们检查统计结论，不能据此声称重新执行了原生两臂。

```sh
set -eu
python3 -BI angles.py | cmp - angles.json
python3 -BI finite.py | cmp - finite.json
python3 -BI lower.py | cmp - lower.json
```

[angles.py](angles.py)用分母 128 的四拍方向表重放分桶与 Walsh 恒等式。[finite.py](finite.py)读[七栏矩形](rectangles.json)，验证 120 对互斥和全部正确率下界，遍历 32768 个互补代表，核实固定编码精确最优次数。[lower.py](lower.py)用误报概率总和与整数动态规划给出预排奇偶位下界。

## 从冻结原件再生成精确律

原包的访问权限各自沿用。本文不重发原包和工作区解压内容。

| 定位 | 字节 | SHA-256 |
|---|---:|---|
| RP15 独立包（仅限原有访问权限） | 85,191,935 | `c1547e8d87aedcf5549af23d50200b23bbbfdf4641e6d1accdb37da717161b73` |
| 第 VII 轮算子执行包（仅限原有访问权限） | 95,202 | `df9808c2bee3365d46e3f1c2b674245115cad457711c37a1c7ee1b2e88124e78` |

```sh
python3 -BI native.py --rp "$RP15_ZIP" --audit "$DEFECT_ZIP" | cmp - native.json
```

[native.py](native.py)实际按上述整包散列绑定，再检查 RP14_Run 下 1,010 与 150 个固定文件及第 VII 轮包的 8 个载荷。后者同时核字节数、SHA-256 和 Git blob。核文件 Git blob 为 `4e6b3132580e3cd70a20a0d8bd4d28792b961afb`。四拍银行的解压载荷 SHA-256 为 `79491e65feec104f2cdc9de510263efef749d8a1174f9cab4c20146a0171615c`。按原 `load_bank` 和 `bank_from_compilation` 实际核完整列、误差证书和精确四分之一转，读得 $\eta_2=0,\eta_3=1/8,\eta_4=1/4$，计出现次数后 $E=1/2$。每个程序保留 61 维，未由经验支撑缩维。

固定测试输入见 [plan.md](plan.md)。只用相同程序的各前缀真实模列验证候选。对每层 $s=1,\ldots,4$ 各问 $1\le R<2^s$。16 个程序合计 416 个候选，89 个返回，327 个不返回，核验所需 784 次正向列请求。全部前缀返回表均在确定性核验后比对整数阶的预测。候选扫描的信息不交给统计判决器。测量树从原初态开始，只物化正质量孩子，工作标签采用具名列。直接核全部 392 个正孩子的 61 维行平方质量。执行 201 次分支计划，另有 10 个零质量孩子停止。最大正孩子工作标签数 16，格点分母最高 79 位，叶质量分母最高 109 位。

另用同一原字组出全部 30 个非空形式前缀的有序字。每个地址向量逐项核单位范数，另按双进位算 $J_D$ 对照逐地址内积。共 310 次进位计算、2170 个配对内积。形式前缀用于计算内部张量，未把零概率前缀当成可达。用相同的有序字库和初态，所有同深度输入共用这些内积。将其与各输入验证过的真实模标签返回表拼合，逐项与实际两臂的全部前缀质量一致。[native.json](native.json)含完整 16 类叶分数、各深度回返表与成本项。

* 模列层共请求 1716 次，其中实际构造 323、缓存命中 1393。懒表自身记录初始化加法列数字重放 1,213,197 次，列查询阶段 801,457 次。原 `stage45` 全局记录在绑定后为 243，新增 1 到 244。该数受原有共享缓存影响，不等价于模列、位连线或所有算子总数。各表计数也未囊括独立置换重验的全部内部操作。
* 另计正路径观察器的 373,408 个表达式请求、19,332 次实际核调用。单图峰值 9 状态、12 条正边，操作数位长峰值 134。按每个有序字内的缓存与使用记录计，规范编码累计 26,513,837 字节。验证未把操作日志当作运行内存峰值。
* 本轮 CPython 3.12 单核两次同律生成，含临时解压、校验及执行约 30 秒。这里没有跑 2,698 次或 13,697 次抽样，次数由整数分布证明。没有重搜反馈字、截断残差、使用近似替换或主张端到端提速。若允许同时读取相同 $N,a$ 与模列，机械扫描已经给出完整类别。

## 继承与新增边界

第 VII 轮与第 III 轮原件的作者贡献归 `EM-DIRECT-6F6B1C93` 等原署名者。第八轮已有原 217 项、1801 次核调用的重演与修订，百万地址项只验证内部量。第十八、六十八轮已有实际返回与尾场接线。第 113 轮给出逐拍公式、全零率及其重备界。第 131 轮给出未知单回返的存在性检测和九例。此处新增所有截断周期的预排识别、任意固定单比特规约的下界，以及同一模数全部四拍类别的有限最优性和七栏证书。

内部反向 $\Delta_R=0$ 与模回返 $c^R=1$ 仍为两个条件。本文从未据其一作地址对删除。原式 (2)–(4) 的实际尾场、正质量下界 $\mu>0$ 与同一完整后续仪器等门限不更动。本文使用未删减的原历史，误差只来自统计判决，未以重备次数替代预处理及单次制备成本。旧任务 `RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930` 及其后继 `RS-SLOWSTRUCT-RETURN-DEFECT-NATIVE-20260930` 的正式状态照旧，本文无独立审查或集成准入权。

## 精确依赖

下列路径链接均含完整 Git 提交，表中另给 Git blob。

| 固定来源 | 使用范围 | Git blob |
|---|---|---|
| [20260929_slow_return_defect_6f6b1c93.md](https://github.com/awdawmip/enterprise-math/blob/ce048414104a0ae74a7924bc6bf936752129a9ba/research_notes/direct_followups/20260929_slow_return_defect_6f6b1c93.md) | 第 VII 轮 §§1–5，回返缺陷、真实尾地址与完整仪器 | `7f84edb442a5fa9a731b31581bafda8bd8386646` |
| [20260929_slow_return_defect_frontier_6f6b1c93.json](https://github.com/awdawmip/enterprise-math/blob/e7555422469f19a3c5765212dc3f37f559c3477e/research_notes/direct_followups/20260929_slow_return_defect_frontier_6f6b1c93.json) | 第 VII 轮 claims 与 execution，旧接口未验证模返回 | `7495d793344a1ff8ac2d4a6307cd3f82179c0e27` |
| [20260927_slow_carry_filter_6f6b1c93.md](https://github.com/awdawmip/enterprise-math/blob/051a57aa522aa464ddf27cd27a87e47056e4d16b/research_notes/direct_followups/20260927_slow_carry_filter_6f6b1c93.md) | 第 III 轮 §§1–2，地址顺序及两进位观察器 | `8585046ae688e42fcb9adcb47a6fd68f54ef307e` |
| [SINGLE_WALKER_QUERY_REDUCTION.md](https://github.com/awdawmip/enterprise-math/blob/951cc16cb09635fae9f93230d96030fdaa2035b3/research_notes/directed_recovery/20260927_C6438C/qft_row_queries/gram_research/SINGLE_WALKER_QUERY_REDUCTION.md) | §§1–2，原始两臂与完整行归一律 | `d1aadae0987d8283fb35615a46013a6fd0eb16e4` |
| [RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930.md) | 原审计任务与证据边界 | `aeb1c7f0cdbf65fe9023352639bf80ea6432be41` |
| [TP2-F010A0E21830942C176B.json](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_task_records/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930/TP2-F010A0E21830942C176B.json) | 正式出版标识与归属 | `80f075b489eea4eda5ba3788361268fd70d7ca52` |
| [RS-SLOWSTRUCT-RETURN-DEFECT-NATIVE-20260930.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/RS-SLOWSTRUCT-RETURN-DEFECT-NATIVE-20260930.md) | 原集成任务的前置门和六类处置 | `628bd543f053a432b86fc973dadf8b7ea3d576bb` |
| [AUDIT_REPORT.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/eighth/AUDIT_REPORT.md) | 前驱作者复核，旧 217 项及限定范围 | `a96ac83f4235c522da537c3acb2050ca136cd9d5` |
| [return_defect.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/eighteenth/return_defect.md) | 实际模列、反馈历史及正负尾场 | `393f628d3f1e79f4e46c7263fc0b9658eeaf99aa` |
| [return_defect_check.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/eighteenth/return_defect_check.py) | 本次直接调用 imports、bind_word、certify、cost | `d797d5de29ab3df1cd3bb40ab8c57f086940eee9` |
| [defect.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/sixtyeighth/defect.md) | §§1–2，二幂剥离与单返尾场 | `d2f2823e12eb71910f77340a3a75abc6a0c028e7` |
| [slow.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredthirteenth/slow.md) | 式 (1)–(5)，逐拍分层与全零率 | `c00526b60848777fc89e63f1b0077145477825e9` |
| [slow.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredthirtyfirst/slow.md) | 式 (1)–(2)，单返检出与九组结果 | `2572cf6e632fbdc0ec00f33ef002164daab48e41` |
| [slow_check.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredthirtyfirst/slow_check.py) | 本次直接调用 native_tree 与 minimum_size | `a4dadb27a6d350a02e8328ca7145692a743d4687` |
| [check_gram_sampler.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/optimization/collision_analysis/check_gram_sampler.py) | load_bank 全量原字入口 | `52d1840d846b6976e94153f2c7f21890e7e8b0d8` |
| [certified_word_compiler.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/new_word_compiler/certified_word_compiler.py) | verify_phase_record 及 error_observer | `26c9b40dace8bd07b4ffb6d22dd0d5a6a26a5fe0` |
| [compiled_streaming.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/new_word_compiler/compiled_streaming.py) | bank_from_compilation 的整列与 exact-quarter 要求 | `e6b412b5d3029932d44354732e1020bd11dfd8ca` |
| [lazy_streaming.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/optimization/streaming/lazy_streaming.py) | 两臂 branch_plan 与 materialize | `e53c72e1393ec4d8a9d47f45d5d830be8ae1ebed` |
| [lazy_modular.py](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/optimization/lazy_modular/lazy_modular.py) | LazyModularColumns 和置换验证 | `e2ae9471bec6b5e92dd2ef059294c1e2892ce8de` |
| [DIRECT_WORD_INTEGRATION_RESULTS.json.gz](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/directed_recovery/20260926_C6438C/direct_word_integration/DIRECT_WORD_INTEGRATION_RESULTS.json.gz) | 原四拍银行及完整误差证书 | `d994d70d461de0c4f906b721d9dfd2ef902c5428` |
| [HEARTBEAT_RP15_FUSED_606AA6D3_20260928.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/HEARTBEAT_RP15_FUSED_606AA6D3_20260928.md) | 独立包入口与 RP14_Run 依赖 | `77c08f755d8bd46f5c062108718b729457ead646` |
| [EM_FOUNDATION_STARTUP.json](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/definitions/EM_FOUNDATION_STARTUP.json) | P000 当前原生语义入口 | `e187042f8b16f974c962609b9c69c457e6a84a02` |
| [HEARTBEAT_BRC_ONLY_ARITHMETIC.md](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md) | BRC 底层及观察边界 | `86ff3369864dd16135f494c643f08f2dcfb2888f` |
