# BRC 固定前缀的成对净成本，测量前约定

[原任务及核验口径](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/research_tasks/RS-BRC-LOCAL-PREFIX-NET-VALUE-20261101.md)要求把固定前缀连同未命中与完整回退一起计费。本约定固定一次实验。没有看到结果后再添加比例、候选或参数的步骤。

## 输入

固定 $M=1000$，输入为 48 位二素数乘积，$T=2^{47}$。取所有 $1\le b\le a\le5$ 的互素对，共十对。小整数比来自同奇偶因子对平衡的[结构优先级原理](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/research_notes/BRC_MULTIPLIER_PRIORITY_JUMP_20260906.md)。

两批分别用于校准与留出检验，每批在每对下各生成 20 个结构输入和 20 个独立对照，共 400 个。令 $p$ 在
$$
 \frac65 T b\le a p^2\le\frac85 T b
$$
内的素数中均匀选取。给定 $p$，在相应区间内的素数中均匀选 $q$。

* 结构组要求 $q>p,\ (ap-bq)^2\le36ap$。
* 独立对照先在 $\frac65 T a\le b q^2\le\frac85 T a$ 选取，与 $p$ 不联动，再拒绝 $q\le p$ 的整对。

拒绝重复乘积。用 SHA-256 计数器分别生成各批、组、比例的候选，基础字符串 `BRC48-20261212-v1`。均匀取整数后以素性拒绝采样。生成时不以乘子命中为条件。在线程序只取得整数 $N$ 和公开的位长、$M$ 与批尺寸，两个组共用同一份设置，比例和已知因子仅用于离线核验。结构组用于检验小整数比附近这一局部区域，不代表普通半素数总体。

## 后端与顺序

用已有 [`ceiling_completion_cost` 与模 4032 平方过滤](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_square_gap_prefilter.py)，通过后用 `math.isqrt` 精验平方，再以 `gcd` 和整除确认非平凡因子。固定调用现有 [`brc_opportunistic_shortcuts`](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_opportunistic_shortcuts.py) 的四个完整排列。

| 代号 | 程序 | 首段 |
|---|---|---|
| S | `structural_order` | 仅公共首项 |
| L | `learned_cover_order` | 原有 20 项 |
| K | `kernel13_order` | 原有 `kernel13_prefix` |
| B | `flatten_probe_batches(multiplier_probe_batches(...))` | 开启 kernel，关闭 ratio，quantum 为 4，至结构回退前为止 |

四者都以 $m=1$ 为公共廉价预筛，算入预算和成本。若它命中，候选求值立即停止。否则按各自顺序继续，所有失败都算到命中或扫完 625 项为止。候选全集必须一致，不能重复评价，须独立核验全扫结果。有错先修再比较。只用有限批、有限排列与有限整数算法，无主动超时删样。中断的计时批不混入完整批，须说明并整批重做。

## 计费与选择

每批每方案每轮生成完整排列一次，费用均摊至 400 个输入。含建立公共上下文、方案生成、首项求值、早期停止、未命中与后续回退。库导入和静态常量视为常驻，另记初始加载开销。使用单线程 CPU 时间作为主要指标，同时保留墙钟。重复四轮，每个输入轮换四个方案的位置，各占每个位置一次。保留每输入每轮数据。单独重放分解首项、首段、回退各自的根求值、过滤、精验、gcd 数量和时间，并记录追踪内存峰值。带探针的时间只用于分解。报告全体、首项失败者、完整扫描可命中者和彻底失败者的均值、总量与尾部。

对 S、L、K 用校准批的成对完整成本写入 `RegimeShortcutLedger`，S 自身节省为零。按 `adaptive_trial_plan` 的排序选择第一个满足四轮合计 CPU 成本**逐轮都低于 S 的 99%**的 L 或 K，否则保留 S。B 只作原有交错方案对照。选择只做一次，留出批不调参。另计写账与选路费用。留出批按相同门槛检验方向，并报告 95% 分位变化和两组差异。若未越过门槛，保留实测与无明确增益的界限。将候选生成重新按一次一输入收费只作摊销敏感性计算，不当作另一次独立计时。
