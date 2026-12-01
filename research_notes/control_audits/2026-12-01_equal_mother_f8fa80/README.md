# 母问题等额科研资源分配：实现与验收

指令：`EM-EQUAL-MOTHER-RESOURCE-20261201`。性质：控制与资源分配变更，不产生新数学结论或研究 CLAIM。

用户要求永久开放的每个母问题得到同等科研支持。本次将现有定时科研入口改为母问题等额时隙：全局最少已服务与在途份额优先，同层随机；子任务数量、旧全局优先级和已保存前沿不增加母问题份额。每个真实自动化运行最多一个名义 600 秒时隙，480 秒开始保存。正式研究、获准 portable 科学、实际数学审核和定向公开成果吸收共用预算。

## 依据与覆盖

- 当前待派发 inventory：`INV-3184faea89d7947d4f2a0f813b7c0007`，观测于 `2026-12-01T11:20:18.156885+00:00`，Source `7a19cc17df741f4f41277b9b60484009dccc4dd3`。
- 349 条候选全部有明确资源归属：323 RESEARCH、26 GOVERNANCE；publication 错配和未映射均为 0。
- 78 个科学资源账户，75 个当前有候选任务或 portable 入口，3 个保留 OPEN 与同等权益、等待准备可执行单元；另 7 个纯治理账户不制造科研份额。资源账户并不把 legacy 父标签提升为 formal Objective。
- [完整归属与证据说明](mother_problem_mapping.md)；运行时 map 为 `research_controls/mother_problem_allocation_map.json`。所列 portable 自动化绑定仅证明最近观察到的科学归属，不把 lane 永久绑定为某题所有者。

## 实现

规范入口为根目录 `research_resource_allocation_policy.json` 与 `docs/MOTHER_PROBLEM_EQUAL_SHARE.md`。`tools/research_equal_share.js` 是现有 functions.exec 可直接执行的无 IO 计划器，Python CLI 为可选入口。共享 `research_controls/mother_problem_service_ledger.json` 只按 GitHub blob CAS 变更，初始为空，不回填未观测的历史算力。

计划器分 reserve、start、finish 与明确取消/中断状态，沿真实平台 run_id 保证重试幂等。已开始而未产出仍计一份服务；未开始的取消不伪报服务。预算计划不授予 Task、CLAIM、角色、review 或数学接纳权。正式授权、已有 owner、来源隔离与科学冻结输入沿原协议执行。旧 native 后端不需要部署新接口；实际接线由已更新的现有 worker 完成。

本次同时更正 AGENTS、自动研究中英入口、普通控制中英入口、portable 与 continuation 规则、current_control_authority、dispatch contract，以及 Heartbeat World 的资源优先语义。原方法与证据要求继续在所得母问题预算内使用。

## 已完成的本地验证

- [回归验证记录](verification_report.json)：10 项有针对性的测试全部通过；每项操作比较 Python 与无 IO JS 的完整计划。
- [集成核验](integration_report.md)：完整当前 map/inventory 可读，真实 GOVERNANCE 科学归属边缘可选择，计划仍不授权执行。
- 独立且明确标为 SYNTHETIC 的一整轮含 75 reserve、75 start、75 finish：75 个可分配母问题各一份，inflight 归零，暂不可用和纯治理组为零。模拟不是实际科研消费。
- 实际 functions.exec V8 已成功加载纯 JS 并生成丢弃的合成计划；无需 Python、Node 或另一个后台服务才能分配。

## 实际部署证据与验收边界

本实现提交仅证明 Source 已发布。实际自动化 prompt-only 更新及读回应查看后续 `automation_rollout_receipt.json`；不把本地提案、测试或文档当成真实 worker 已消费。原 title、schedule、时区、相位、enabled、模型字段与已有身份均保留，暂停的 R5 只准备新提示并保持暂停。

实际验收观察真实 reserve/start/科学材料/finish 或如实中断的链，以及下一次运行重新分配。每轮保存前沿而不要求母问题完成。没有当前合法低水位单元时，协调准备该母问题的真实单元，不能偷偷回到已超额旧题。

计量范围是同等名义科研时隙，单独记录实际墙钟经过时间与超时；平台未提供的精确 token、CPU/GPU 用量不被推算成已证实相等。角色可执行性、平台延迟和合作式截止仍需实际运行核验。

## 账本维护

V1 保留运行记录以维持幂等，不能直接删去终态 run 或重置 epoch。现有积压 Driver 应关注账本增长；建议 256 KiB 提醒、512 KiB 进入维护。真正归档前需可核验的 scheduled_for、按 worker 的旧运行截止线和旧客户端必须拒绝的新版账本协议；先发布不可变归档并读回，再 CAS 切换，保持所有母问题累计、活跃/未知运行与未解决保存欠项。这是后续维护条件，当前空账本无需归档；本次未声称已经实现归档。
