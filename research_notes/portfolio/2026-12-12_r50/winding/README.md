# 双项 Gregory–Machin 前沿何时第一次退出一项

在 $1\le H<2^{1024}$ 的每个整数高度，**端点可行与主值可行给出完全相同的双项 Pareto 前沿**。前沿随高度只增不减的现象则有精确终点。首次退出发生在

$$
 \boxed{H_*=1968950459955076199410937041497532803685656305245245119}.
$$

对任意给定的更大高度，也有[多项式候选定理](compression.md)。令 $L=\operatorname{bitlen}(H)$，只需 $O(L^4)$ 个候选即可覆盖这两条前沿，生成和可行性判定均可用多项式位时间完成。最后的实成本排序另计。无界高度下两条前沿是否永远相同尚未解决。

知情 Driver 作者研究 EM-DVR-3EFD0A，2026-12-12，PORTABLE。作者解析证明与有限整数证书，未独立审查、未准入。仅研究冻结的外部有理转动证书层，没有更改 P000 空间基底或作原生 BRC 实验。未改动任务领取、Result、审查或准入状态。

## 如何读第一次退出

从全部 $0<A<B\le H$、$\gcd(A,B)=1$ 的斜率中选恰好两个不同原子，系数为非零整数。记 $\eta=\pi/4$。端点要求带符号角和模 $8\eta$ 为 $\eta$，主值要求角和恰好是 $\eta$。同时最小化分母二进制位数之和及 $C=\sum1/\ln(B/A)$。后者与原广义 Lehmer 量 $\mu=(\ln10)C$ 次序相同。

表中的 $(r,j)$ 代表角 $|r\arg(b+ia)-j\eta|$ 的本原正斜率。整数构造只需把 $(b+ia)^r$ 乘 $2^{(j\bmod2)/2}e^{-ij\eta}$，取虚部绝对值与实部之比。这些根均为奇范数本原方向。

| 事件 | 根 $b+ia$ | 两个标号 | 两系数 | 总位数 | $C$ 近似 |
|---|---|---|---|---:|---:|
| 旧项 | $2+i$ | $(83,49),(144,85)$ | $(144,83)$ | 265 | 0.3556817219 |
| 首次使旧项退出 | $85+12i$ | $(11,2),(28,5)$ | $(28,-11)$ | 252 | 0.3552679911 |
| 同高另一新项 | $85+12i$ | $(17,3),(28,5)$ | $(28,17)$ | 291 | 0.3552631109 |

旧项从 $H=299465214642386704740622992832771829504138942126783$ 起直到 $H_*-1$ 均在前沿。新项少用 13 位且完成成本严格降低。比较时在 $2^{80}$ 网格上的新项上界整数为 $429492647328364879886561$，小于旧项下界整数 $429992817201863347375457$。同高另一新项成本更低，但位数更高。

## 全高度证据和无高度预算结论

[全事件表](frontier.json)记录 48 个激活高度、59 项进入及 25 项退出，最终有 34 项。达到端点并不自动保证主值可达。例如自查的 $H=120$ 有 1,513 个端点对，其中 1,503 对可达主值。这里相等的是最优前沿。

若只限制位预算 $B_{\rm bits}\le1026$，任一分母最多 1024 位，所以无需另设高度。按预算增加，两项最优成本在以下 31 个总位数严格刷新，均可达主值。

$$
\begin{gathered}
4,5,7,10,11,14,16,22,27,34,47,64,73,98,112,124,\\
168,198,252,256,257,301,354,418,420,651,715,716,726,802,965 .
\end{gathered}
$$

例如在 965 至 1026 位中，唯一最优对来自 $29171+358i$ 的 $(1,0),(64,1)$，系数 $(64,1)$，$C\approx0.2716237249$。这些结论限于双项。改变系数资源、增加支撑或跟踪路径历史后，需要新的支配论证。

## 核心思路与复算

两项都足够小时，成本作为方向根角度的函数在每个余角不变号的区间上严格凹。若某个大根的两个 Farey 双亲之间没有余角过零，其中一个双亲就会保持可行性、同时不增任何分母并严格降低成本。所以所有大根候选都落在少数确定的 Stern–Brocot 路径上。全高度证书枚举路径节点以保留临时前沿。单个固定高度还可把长段缩成有限端点。

- [大根位置与固定高度候选定理](compression.md)
- [常数、区间和覆盖证明](certificate.md) · [全扫描程序](frontier.py) · [证书](frontier.json)
- [直接乘法和跳段交叉自查](checks.py) · [自查输出](checks.json)

在本目录以 Python 3.10 以上标准库运行 `python3 -BI frontier.py` 和 `python3 -BI checks.py`，分别与对应 JSON 逐字节比较。完整扫描使用单进程，实测约五分钟。无需外部数据库。下一步可直接研究大根路径上 $|J|>1$ 的候选能否均被主值对支配，或首次出现只在端点前沿上的事件。

## 依据与承接

母题 `EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING`。[R1160A 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR.md)及[实名发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json)用于固定对象。

既有工作包括[有理方向与 Farey 细分](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/GREGORY_LEIBNIZ_MACHIN_DISCRETE_TURN_COMPOSITION_20260903.md)、[EM-FREE-B2817C 的方向生成与互补支配](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/GREGORY_MACHIN_RATIONAL_DIRECTION_GENERATOR_H1M_PARETO_20260904.md)、[跨幂对线性筛](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r2_r1160a_cross_power_linear_pareto_filter_01fb0470.md)、[EM-DIRECT-0C386E 的精确卷绕与成本区间](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r1_r1160a_exact_octant_pareto_a544ba41.md)、[EM-DVR-DEBB5E 的百万高度事件扫描](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-03_r1160a_all_height_pareto_event_sweep_be465c1e.md)及[第 83 轮逐层主值生成](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightythird/atoms.md)。百万高度以内的九点及无退出结论与本证书一致。保留前作署名和适用范围，不主张个别反正切公式的历史优先权。
