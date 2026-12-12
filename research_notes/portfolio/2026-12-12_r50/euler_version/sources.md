# 来源、差异与计算合同

## 1. 直接来源

[输入清单](inputs.json) 以 `awdawmip/enterprise-math` 的提交 `403a68b726328b48d6490ceab992bfed448603b2` 为共同树，列出 36 个实际导入或核指纹的旧文件和额外五项科学文献，含 Git blob、SHA-256 与字节数。复算流程的动态文件读取只用该树内公开材料、本目录程序和 Python 标准库。三程序会调用既有 `originals`，继承 A02 首代原任务、10 月文本和旧正权源文件的固定检查。

| 原文位置 | Git blob |
|---|---|
| [A02 二代刊物](../../../../research_task_records/RS-EULER-RECORDER-A02-FINITE-DURATION-20261012/TP2-1C9E3B8265413835EC24.json) | `f5105e4f9e6450d812177815f8e13c37b2d13656` |
| [A02 二代正文「一次 E 与一次 T 的共同交付」](../../../../research_tasks/RS-EULER-RECORDER-A02-FINITE-DURATION-20261012_G2.md) | `b6c31ea25b82f3410bc60d042a71c131643accf8` |
| [10 月 12 日 RR02 原任务书](../../../../research_tasks/RS-EULER-RR-20261012-02.md) | `9ec8f79bffd0583e1f2bb8d875fb0efa38c00b99` |
| [10 月 11 日 RR02 固定源合同](../../../../research_tasks/RS-EULER-RR-02-ACTIVE-SOURCE-20261011.md) | `26d55961d6f0cfa214abd24b820c02c74bd0cd52` |
| [主原文第 1、2、3、5、7、8 节](../../../../research_notes/chatgpt_direct/20261011_EULER_RELATIONAL_RECORDING.md) | `03cfdf23f8f1a6208b4ac4eb862a1b7ad3811d8b` |
| [12 月 2 日 Euler 共同入口「一个可直接复用的精确边界」](../../../../research_notes/driver/2026-12-02_portfolio_e37119/euler.md) | `f72b258afdea6250767199233c3340fd09c92a46` |
| [第 78 轮第 4 节「一个锁存比特既足够也必要」](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/seventyeighth/aperture.md) | `db074b4238b44f6b621a997aafe7901f3542e011` |
| [第 112 轮第 2 节「把一位记忆换成哪个旧字段」](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredtwelfth/capture.md) | `46495d80ee8d495ea2d8646d6a1ec46cc958cf8b` |
| [第 128 轮「整轮延迟与交错微步」「原事件与资源复算」](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredtwentyeighth/timestamp.md) | `65bfd23462f829f09f7c9d3fdf4204b1ce7a2881` |
| [第 78 轮 source、source_atom、published_cycle](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/seventyeighth/aperture_check.py) | `f2bdf0d548af9b1286a015fb941a7e8ee3defe8f` |
| [第 90 轮 signed_unit_contact](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/ninetieth/recorders_check.py) | `1100fc51bf032d81827585aa108ccd6ea9db5948` |
| [第 128 轮 originals](../../../../research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredtwentyeighth/timestamp_check.py) | `e69c53a865b530a495cb62039ab2edb9d0a70813` |
| [正权核 cwm_edge、cwm_propagate、cwm_recoalesce](../../../../src/enterprise_math/brc_weighted.py) | `3f205696709e847909958a153f8fe10d3f6b70f0` |

原作者候选记录门公开字节与 `a6627d28d1e02f16ec5ca4d5118801c005cca583` 的固定文本相同。S01 对话中 `euler_relational_recorder_evidence.zip` 的指纹为 `e5bdca428c602f7c8ceca1da15eae699c587b16d1c37cfab49fa79127bbb97e6`，长度 127,574 字节。本次未取得该原件。S01、S03、S04、S05 的会话文件指纹仅按 A02 二代任务书引用，未称逐包复跑。第 78、90、128 轮的公开程序作为可执行输入复用。其接触函数和五元组商状态的读写均有明确类型，不能代替未取得的完整源设备。

## 2. 既有结论和本轮增加的部分

- 主原文给出 \(E\)、同世界相位、正权、源投影保持与原接触数。12 月 2 日共同入口给出宏指令次序的串行公式。A02 二代原任务书已有锁存不变时的前缀归纳，故本稿没有将这条归纳作为新定理。
- 既有第 78 轮已做一次源轮、两接收槽共十个交错，给出固定首槽动作加一位的保真方案。第 112 轮研究了究竟要写首值还是出现过的值，包含同槽接线、源片读口与逆切口问题。第 128 轮已计算任意轮延迟的 12 个标签、未见末阶段时的 31 个终端标签和 36 个计数器态。此前的闭式、穷举与成本不重计。
- 本轮在固定新事件表上区分先取样后接触和边取样边接触，证明即使晚端读完整旧源也有三值与一位的差别。另给出在所有初值上每个门均可逆、准备正确时清理、任意初值时持久残留的精确成本。兼容图判据将临时空间从普遍可逆实现的条件中消去，进而得到 18 个时间标签的唯一分组、五个必需原始位、相对片方向位和固定源位的不同整圈代价。
- [README.md](README.md) 的九步串是新增的候选时序，适用 A02 和 10 月 12 日 RR02 的时间标注、全交错、错误分离、正权以及握手终止义务。10 月 11 日 RR02 可直接核对其指定 \(T\) 和固定事件队列。关于[时间标签](versions.md)的长间隔结果额外规定两个工作块、中间旧源单独演化和启动同步。两种合同分别使用，均非原执行包的任意细分。
- 校准保持时的实测采用一个明确终端通道与工作区清理规则。任意准备上的一位持久协议是另一种终端控制器，程序在每个分开取样世界上同步核对其置换与位值，未把这一末端替代核算成第二次正权演化。反例比较固定初始世界，资源下界是同一通用装置在不同合法输入上必须可逆的推论，二者量词有别。

## 3. 成本、复验及边界

当前三份程序各执行两遍，第二遍对所有公开仓库读入文件取摘要。三份确定性 JSON 均逐字节相符。两份时间文件保留第一遍的实测，含进程启动后的 CPU、读入和输出，另列从 `main` 计到输出后的墙钟，不含写出时间文件本身。单核、Python 3.12.14。

| 路径 | CPU 秒 | 墙钟秒 | 峰值 RSS KiB | 确定性 JSON 字节 |
|---|---:|---:|---:|---:|
| [events.py](events.py) · [计时](events_cost.json) | 112.95 | 139.08 | 16,828 | 90,750 |
| [execute.py](execute.py) · [计时](execute_cost.json) | 77.81 | 103.42 | 16,612 | 1,640 |

[labels.py](labels.py) 做有限置换、轨道、集合及兼容性检验，未另计程序时间。执行选择时间标签时使用预生成的 36 个置换与逆置换表，各行 384 项，另有 384 项的 \(\Delta\) 及时间分组。36 行完整表是本机执行方式，非最省物理存储结论。只按五个位计算 \(\Delta\) 时可用 [labels.json](labels.json) 中 32 项表。反向表仅用于晚端译码，旧源演化在实测时逐个正向微步进行。

正权 \(K\) 的初始路径由 `cwm_edge` 给出，每个源微步、真实单位接触、保持、控制步骤均按声明的事件用 `cwm_propagate` 串接，末端用 `cwm_recoalesce` 汇合。原接触函数中的模 3 控制标签不是质量算术。未经实体认证的控制器置换、供参考保持和版本读取的逻辑端口也没有被说成已实现的原生接触。跨越 n 个接收块的历史下界以事件为单位。与物理时间、能量、自然场和原生探测器的连接仍需另证。
