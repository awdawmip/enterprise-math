# 原件、结论状态与路径语义

本页评价[冻结综合](https://github.com/awdawmip/enterprise-math/blob/84ccdcba0525155be29e8a0f89a4b05885e76686/research_notes/20260906T122500%2B0800-x6-layer-frobenius-multiresolution-progress.md)的科学陈述。原文 Git blob `b5154af019d4f7d437341562e4b22b0b2d327304`。下表标记指本稿中的证明或有限复算层级，均无正式审查含义。

| 冻结综合位置 | 状态 | 依据与界限 |
|---|---|---|
| §1 正向 X6 最短路径 | VERIFIED_EXACT | 六轴有序步字的端点与逐层 CWM，见下 |
| §2 标量计数及周期 | VERIFIED_EXACT | 壳数全为 4 的倍数，周期仍由乘法阶控制。未声称排除一切编码 |
| §3 首缺陷与前缀 | VERIFIED_EXACT | 素幂逐级下降 |
| §4 本原端点 | VERIFIED_EXACT | 三轴壳的 Möbius 反演 |
| §§5–6 Lucas 与形式项数 | VERIFIED_EXACT | 多变量展开在折叠前计数 |
| §6 稀疏种子有时改善 | REPRODUCED_FINITE | 对称与非对称三项式相对二项式表现方向不同，不能推出最优分支数 |
| §7 任意卷积、低阶相关 | VERIFIED_EXACT | 有限域大小条件及原例逐项核实 |
| §8 比值所处陪集 | VERIFIED_EXACT | 仅限奇素宽、可逆剩余类和该局部信息 |
| §8 特定调度的微弱收益 | NOT_REPRODUCED | 无冻结输入、排程和原表 |
| §9 约数商、§10 分圆及总维数 | VERIFIED_EXACT | 保留方向与位置，逆映射有条件 |
| §§9–10 两次增益 | REPRODUCED_FINITE | 重新抽样，逐例配对。原记录的小数点精度与样本身份均不可恢复 |
| §10 任意线性栈实验 | NOT_REPRODUCED | 未扩充观察器；独立均匀随机行的单次基准可证明 |
| §11 小差成簇、随机位置也能保留 | REPRODUCED_FINITE | 另有 [实际幂严格下界](gap.md) |
| §11 原热点排名 | NOT_REPRODUCED | 原位置和训练协议未保存 |
| §12 固定命中的近线性尺度 | REPRODUCED_FINITE | 本批倍增网格与敏感性，未证明实际幂的必要宽度 |
| §12 通用路线相对经典对照无优势 | REPRODUCED_FINITE | 仅在记录的同机实现与测试族。保留 §13 对通用突破的否决 |

## 正向分支如何到达 gcd

取六个正向单位端口，半径 $n$ 的最短历史是恰 $n$ 次移动的有序步字。端点为六轴非负计数 $a$，重数为 $n!/\prod a_i!$。每条边赋单位正质量，沿路径用 `cwm_propagate`，同端点用 `cwm_recoalesce`。每个活端点的计数、总质量都等于重数，主导单路质量为 1。逐字历史可由端口字、长度和端点约束重新枚举，层间按有序拼接。种子 $1+X$ 只取前两轴，给它们位移 $0,1$。另两个种子只取前三轴，给位移 $0,1,s$，其中 $s=2,3$。位移 3 是观察标签，一步仍只走一个单位端口。这里是正向面上的路径族，未改写全空间的原子规则。

对 $R$ 固定，以位移和模 $R$ 分桶，保留各桶命名。位移随拼接相加，故总质量在桶间按循环卷积传播。进一步只看总质量模 $N$，仍对加法和乘法相容，公开指数 $N$ 的读数即 $f^N\bmod(N,X^R-1)$。这是声明未来操作下的商。它不保存原步字、主导质量、绝对支撑或其他未来查询。复算程序保留生成规则与层标签，未显式物化大层。

若 $r\mid R$，则 $X^r-1\mid X^R-1$。降到该商时第 $j$ 桶恰为 $\sum_{k\equiv j\bmod r}a_k$，等于直接在 $r$ 层取幂。对 $d\mid R$，先折至 $d$，再模首一 $\Phi_d$。分圆系数有正负，故把正负端口分别用正质量累计，在读数端作差。$\prod_{d\mid R}\Phi_d=X^R-1$ 给出总维数 $R$。在每个 $\ell\mid N$ 素特征上，若 $\ell\nmid R$，多项式无重根，分量由 CRT 可逆。因变换是方阵，其整数行列式在每个该特征非零，故模 $N$ 可逆。反之若 $\ell\mid R$，$\Phi_1,\Phi_\ell$ 在模 $\ell$ 后有公根 1，不能独立指定这两块取值，完整线性变换不可逆。对受限幂像的可识别性另见旧文。单项 gcd 见证恰是两素数域中零标志的异或。

[kernel.py](kernel.py)从原仓库只读调用带符号路径的最短步数和重数，以及正质量 CWM。六轴 $n=1,\ldots,11$ 逐层核验 12,375 个端点，48,048 次单位边扩展。三种种子、$n=2,\ldots,11$、$R=4,9,10,12,15$ 及所有约数合计 600 组商层和分圆余式，均与直接逐次乘法一致。[kernel.json](kernel.json)保存计数。大批量 C++ 运行的是以上证明的模算术观察器，无原生大规模路径执行声明。

## 其余恒等式的逐项依据

* §2 在 $n\ge1$，选 $k$ 条非零轴、符号和正合成，壳大小 $\sum_{k=1}^6\binom6k 2^k\binom{n-1}{k-1}=4n(2n^4+20n^2+23)/15$。各项为 4 的倍数。若计最短历史，把正合成替换为到这 $k$ 轴的满射字数，以容斥整理为 $\sum_{j=1}^6(-1)^{6-j}\binom6j2^j j^n$。模素数 $\ell>6$，每个系数非零。任一周期 $T$ 给六个连续的零差，Vandermonde 可逆推出每个 $j^T=1$。
* §3 设 $\ell^a\parallel N$。$\binom Nj=(N/j)\binom{N-1}{j-1}$ 使前 $m$ 项的最小赋值至少为 $\max(0,a-\lfloor\log_\ell m\rfloor)$。取 $j=\ell^{\min(a,\lfloor\log_\ell m\rfloor)}$，因 $N-1$ 的低 $a$ 位全满，Lucas 给出等号。故 $1\le m\le N$ 的前缀 gcd 正是 $N/\gcd(N,\operatorname{lcm}(1,\ldots,m))$。最小素因子处第一次下降一个该因子。脚本对 $2\le N\le256$ 检查 32,895 个前缀。
* §4 三轴带符号壳同理计为 $4n^2+2$。按坐标 gcd 反演，$n>1$ 时常数项消失得 $4J_2(n)$。在不同素数积上 $J_2(N)=(N+1)^2-(p+q)^2$，可求根恢复因子，反向同样直接。
* §§5–6 在特征 $\ell$，按 $n$ 的各位 $n_i$ 展开 $\prod_i(\sum_j X_j^{\ell^i})^{n_i}$。每位无进位，系数为单位，项数 $\prod_i\binom{n_i+s-1}{s-1}$。取 $s=6$ 即原层。模 $q$ 时只有一位 $p$，模 $p$ 时由 $q$ 的各位决定。单变量并项和折叠可能再删去项，形式计数不提供观察成功率。
* §7 域大小至少 $R$ 时，每一非零向量的未来零位事件是其各循环移位对应的超平面之并。两并集相同，则任一超平面须等于对方某一张，否则至多 $R$ 个真子空间不能覆盖它。计数即证，临界等号时所有子空间共有原点。零向量与 $R=1$ 可直接分开。故等价类仅含非零倍数和平移。相关恒等式由展开 $k$ 重卷积、以首项位移为基点令其余位移作差得出。原 $\mathbb F_3$ 例的二、三阶相关逐项相等，输出分别为 $(1,0,1,0,1,0)$ 与全 2。
* §8 对奇素宽 $r$ 且 $(r,N)=1$，若只给 $N\bmod r$，可逆分解中令 $p\equiv u,\ q\equiv Nu^{-1}$ 即得 $p/q\equiv u^2/N$。局部可能值恰 $(r-1)/2$ 个，不对固定整数 $N$ 的实际分解数作断言。§10 若固定向量在两域均非零，独立均匀随机行单次命中率为 $1/p+1/q-2/N$。三个实测种子均满足，因 $f(1)$ 在两域非零。

## 输入清单与研究归属

除顶部直接冻结的综合外，使用 [66f3b5693fecfe1d357dd15552c8e34731383640](https://github.com/awdawmip/enterprise-math/tree/66f3b5693fecfe1d357dd15552c8e34731383640) 中的下列原件。按名称链接到完整路径。旧检查点归属 `EM-EMF6D046-5A2844`，旧出版者 `EM-DIRECT-X6P9A2`。射影及幂推前两份为 `EM-ENTERPRISE-9C9163` 作者研究。本稿沿用既有对象和负结果，新增回文条件的射影类、常数及实际幂的分段下界与新样本。相关任务前置关系维持原状。

- [交接 §§1–5](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_handoffs/X6_FACTOR_LAYER_20260909/START_HERE.md)
- [研究综合冻结清单](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_handoffs/X6_FACTOR_LAYER_20260909/source_manifest.json)
- [任务 §§0–4](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/X6-FAC-AUDIT-20260909.md)
- [原出版与归属](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_task_records/X6-FAC-AUDIT-20260909/TP2-A791A4490CC57388583C.json)
- [旧贡献清单、未完成项](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_artifacts/mcp/X6-FAC-AUDIT-20260909/MCP-c618a61189764f23846a391a08518a1a/4d86c67ec5e92bcea603/_checkpoint.json)
- [前检两节，96 个小例](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_artifacts/mcp/X6-FAC-AUDIT-20260909/MCP-c618a61189764f23846a391a08518a1a/4d86c67ec5e92bcea603/X6_FAC_SMALL_96_PREFLIGHT_20261117.md)
- [前检及 16 组基线摘要](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_artifacts/mcp/X6-FAC-AUDIT-20260909/MCP-c618a61189764f23846a391a08518a1a/4d86c67ec5e92bcea603/x6_fac_finite_audit_summary.json)
- [§§1–3 全空间射影与二阶矩](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/X6FAC_ONHOUR_PROJECTIVE_OBSERVER_NULL_20261202_8d938b98.md)
- [Exact power pushforward theorem，均匀输入](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/X6FAC_ONHOUR_POWER_PUSHFORWARD_NULL_EXACT_20261202_e31d53a6.md)
- [§§1–3 均匀理想残差](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/2026-12-03_r4_x6fac_uniform_ideal_observer_rank_5624f708.md)
- [三个公开承诺族，随机单位种子](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/seventeenth/frobenius.md)
- [§§一至三 分圆核与受限幂像](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/twentysecond/frobenius.md)
- [§§1–2 全模数的幂像](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredtwentythird/powers.md)
- [既有前沿和审计边界，低阶相关延伸](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/X6_FAC_OBSERVER_20260909/RETURN.md)
- [原生约束与 P000 启动](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/definitions/EM_FOUNDATION_STARTUP.json)
- [正质量 CWM](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/src/enterprise_math/brc_weighted.py)
- [最短步数与路径重数](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/experiments/x6_signed_native_spatial_v16_20260905/signed_brc.py)
- [groups[72]](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_controls/mother_problem_allocation_map.json)
