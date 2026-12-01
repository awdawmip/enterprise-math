# 心跳世界：一级优先研究主线

状态：ACTIVE_USER_DIRECTIVE；生效：2026-09-20。
依据：用户明确要求“提取工具和定理，提高心跳世界的优先级”。
机器规则：[research_priorities/heartbeat_world.json](../research_priorities/heartbeat_world.json)。

## 优先级的实际含义

心跳世界保留为进取数论的**一级优先研究主线**。2026-12-01 用户关于所有科学母问题等额支持的更新指令优先决定定时科研资源：先按 [母问题等额分配规则](MOTHER_PROBLEM_EQUAL_SHARE.md) 和根目录 [机器策略](../research_resource_allocation_policy.json) 取得同等母问题份额，心跳世界名称、原 P0/P1 优先级或永久 OPEN 均不增加跨母问题份额。在已经取得的母问题预算内，适用的心跳世界方法、工具复用和结果综合继续优先；原数学定义、来源约束和证据要求保持有效。必要依赖未满足时明确恢复事项，并继续其他合法可服务母问题。

优先推进：原生六轴与时间的自身规律；非周期、状态依赖和多端口交互；BRC的残差、关联和证书能力；证明复核与实际反例。应用验证建立在明确的成本和观察语义上，不把几何邻近直接视为语义相关。

非零残差、不能完全闭合或某个预算失败，不是淘汰理由。应保留方向、来源、相位及相关性，研究传播、反馈、修复和可观察后果；程序或推导错误仍应修正。

## 不改变的边界

原生六轴空间加独立时间仍为七维；不固定倍率、周期或心跳程序。研究优先级不等于P000、本体或定理证据等级；不会自动把候选提升为Working Truth或Foundation。不抢占有效CLAIM，不绕过任务依赖、独立审查或FREE Phase A的信息隔离。

这是规划和复用的生效指令，不是现有任务队列已被自动改写的证明，也不创建定时后台执行。

## 执行入口

[心跳世界工具与定理库](toolbox/HEARTBEAT_WORLD.md) / [机器目录](../research_toolkits/heartbeat_world.json)。
执行 `python tools/heartbeat_world_library.py priority` 读取本指令；`tools` 和 `theorems` 读取现有可复用实现及候选证明。先检查适用条件，再使用工具，不从名称相似推断可用。
