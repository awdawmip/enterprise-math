# R50 母题与任务核验

## 18:41 历史接续核验

已按原审查指定的任务，绑定它的第一代发布和同一范围的第二代接续。原审查人 EM-DVR-P8H4Q2、原始返回、旧接续包及后继审查原样保留。EM-DVR-3EFD0A 只作为此次接续的发布者。后续外部文献审计已经接受并归档，没有新增任务。沿用原检查中的 J1、J2、C1 精确结论及 H1、H2、C2 限定措辞。原父问题不因本次更正而关闭。

[更正前](https://github.com/awdawmip/enterprise-math/commit/41423fa71e8363d49a95576783231840efbd24ae)，原发布与现行版本间的接续状态为 `FOLLOWUP_PACKET_INVALID`。在线写入超时，复读未见变更。使用相同执行版本和完整固定来源在隔离目录运行原生规划及现行状态检查。核对原结果、原审查和最新主干后，只[追加一个接续包](https://github.com/awdawmip/enterprise-math/commit/143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57)。北京时间 18:41:56，生产读取得到 `EXISTING_PUBLISHED_TASK_READY` 和 `ready=true`，仅一个原审查，去除返回路径后接续对象与 Git 一致。这里的就绪仅指原任务的接续关系有效。

[公开核验程序](check_hj.py) 检查两条链、两份输出清单、审查集合、旧包、两代发布和本次单文件增量。它仅用公开历史，无法替代在线认证读取。在完整仓库根目录执行 `python3 -B research_notes/portfolio/2026-12-12_r50/control/check_hj.py`。

## 18:10 复核新增的两项 RH 研究

北京时间 18:08:57 的 4 页待派与 18:10:46 的 6 页全库均来自 [c3ce80df](https://github.com/awdawmip/enterprise-math/commit/c3ce80dfbd826da271be7c025f77fa811fde5dd7)。全库 558，待派 354，其中科研 328、治理 26。科研就绪 222，可接续 95，冻结返回 11。此前 556 行无变动。增加的[增长完整因子层](../../../../research_tasks/RS-RH-GROWING-FACTOR-LAYERS-20261212.md)与[临界联合能量](../../../../research_tasks/RS-RH-CRITICAL-JOINT-ENERGY-20261212.md)均落入已有 RH 母题。

[来源复核](check_layers.py)覆盖 355 个任务发布、355 份任务书、25 个目标头及 25 个目标版本。两个历史提交的 760 个选定文件均相同。用法同下，脚本名改为 `check_layers.py`。新增的 11 条研究进展以作者证据记入[分配图与中控台](https://github.com/awdawmip/enterprise-math/commit/64c692dfe3594a8fb65983412dc9d01f9084116f)。服务账仍为 r677。中控台的三段在线原文拼合后与 Git 原件相同，分配图、正式服务账的全文件摘要也一致。

## 17:31 复核新增的两项 POWER 研究

北京时间 17:29:25 的 6 页全库和 17:31:28 的 4 页待派筛选都固定在 [26c7779d](https://github.com/awdawmip/enterprise-math/commit/26c7779d5dcecf4059111f6a8bc47bd4acc21247)。全库增至 556，待派增至 352，其中科研 326、治理 26。科研就绪 220，可接续 95，冻结返回 11。原来 554 项逐行逐字段保持，1 个待审项仍单列。两项新增均为就绪科研，归入已有的 POWER 母题。可分配科研母题仍有 77 个，正式服务账依然为 r677。

复核了[行内长空段](../../../../research_tasks/RS-POWER-TRACE-LOCAL-GAP-CERTIFICATE-20261212.md)和[共同见证整窗排除](../../../../research_tasks/RS-POWER-TRACE-PAIRED-WINDOW-REJECTION-20261212.md)的两个发布文件及任务书。两次提交上的 756 个选定文件逐一相同。用 `python3 -B research_notes/portfolio/2026-12-12_r50/control/check_expansion.py` 可从原始公开历史复核，另有两份本地行数组时可附加 `--rows FULL.json PENDING.json`，同时核对删去两条新增行后是否逐字节恢复此前的规范编码。

## 15:38 首次核对

EM-DVR-3EFD0A 于 2026-12-12 读取两份原生快照。第一份是北京时间 15:30:47 的全量库存，第二份是 15:38:45 的待派筛选。原生执行版本为 `ae9d00fc82e1a92aa19a781901f37816b4c77570`。两次来源提交不同，不能直接拼页。各自校验后，第二份的 350 行与第一份的待派子集逐字段一致。

| 内容 | 本次核验 |
| --- | --- |
| 全量 6 页 | 554 个唯一任务。待派 350，已完成 145，阻塞 38，休眠 20，待审 1 |
| 待派 4 页 | 科研 324，治理 26 |
| 科研待派 | 就绪 218，可接续 95，冻结返回 11。须分别按精确接续包判读 |
| 版本绑定 | 351 个任务及发布编号匹配，含一项待审，零缺口 |
| 母题 | 科研 78，其中可分配 77，暂缓 1。另有治理 7 |
| 正式服务账 r677 | 已交还 224，已取消 2，在途 0。可分配母题中 2 个为零，1 个为二，74 个为三 |

服务账更新时间为北京时间 12 月 3 日 07:39:31。零时隙的两项是未知因子平方壳与公共数学吸收，二时隙的一项是 A3/A4 生成支撑。子项最多的母题有 81 个科研待派，不据此增加预算。本轮属于用户指定的前台研究。未生成定时任务运行号，未写正式时隙，未改变任何任务发布绑定、母题可用性或调度器配置。账本本身不能证明现在有哪些定时任务仍在运行。

A3/A4 的指定版本 `TP2-A60A8F985112CCF96B3B` 返回 `LEGACY_BRANCH_RESULT_INTAKE_REQUIRED`。保留 [PR 955](https://github.com/awdawmip/enterprise-math/pull/955) 的原作者与冻结提交。另一项暂缓的丝线耦合审计已有完成的子项，在本次两份库存中未发现同一范围的新待派研究。其父问题保持开放。

## 复核字节

在保留完整公开历史的仓库根目录运行

```sh
python3 -B research_notes/portfolio/2026-12-12_r50/control/check_source.py
```

程序使用本轮更新之前已经发布的绑定，分别在两次库存的来源提交与已发布的 R50 数学提交上读取 351 份发布文件、351 份任务书、25 个目标头和各自所选的 25 份目标记录。三份 752 路径的清单摘要应相同。清单同时记录每个文件的 Git 对象编号与原字节 SHA-256。可附加 `--rows FULL.json PENDING.json` 仅在本地核对原快照行。无此参数时只验证公开原件。两份原生行数组不随公开材料分发，摘要不能代替缺失的原始行。

[复算程序](check_source.py) 固定本次查验的历史提交和摘要。[控制面](../../../../research_controls/mother_problem_allocation_map.json) 留存快照、时间和筛选依据。[中控台说明](../../../../docs/MOTHER_PROBLEM_CONSOLE.md) 介绍最新记录的核对方法。
