# 输入、计时与复核口径

[预先固定的设计](https://github.com/awdawmip/enterprise-math/blob/9f62ec47abc2d64e2dbc8511634554f473eac9ba/research_notes/portfolio/2026-12-12_r50/brc_prefix/design.md)只比较 S、L、K、B 四个既有完整排列。后续的最小覆盖证书与极限命中率计算均不进入计时。原始资料与复核程序位于同一目录，使用仓库的 `src`。推荐在相同主干快照、同一 CPython 小版本上复核。

## 1. 四种复算

在本目录运行

```sh
python3 -B check.py | diff -u checks.txt -
python3 -B laws.py | diff -u laws.txt -
python3 -B minimal.py | diff -u minimal.txt -
python3 -B lattice.py | diff -u lattice.txt -
```

* [`check.py`](check.py) 再生所有输入，对每个 $N$ 和 $1\le m\le1000$ 直接取 `isqrt(m*N-1)+1`。另用行列式和整数平方差公式求全部命中，两组必须相同。逐方案核实首个命中、非平凡因子、阶段计数、过滤及回退去重，再从校准记录重算选路并逐项校验汇总。程序可验证保存的时间如何进入统计，不能再生相同的时钟读数。
* [`laws.py`](laws.py) 不读计时文件，按[命中概率公式](profiles.md)独立计算主项。
* [`minimal.py`](minimal.py) 构造 625 个单命中证书，并对每个做 1000 项直接核实。构造中选定比例、知道因子，因此只用来证明哪些乘子不可删除。
* [`lattice.py`](lattice.py) 用有理数和向外取整的根号逐段证明[格点方向引理](rays.md)需要的有限区间界。

如要在另一机器测量，在本目录运行下面两条命令，`output` 须为新的路径。参数不变，输入和确定性的计数应一致，费用、峰值及选路可变。程序先完成校准并选路，之后才读取留出批的计时结果。新的测量应与原始文件分开保存。

```sh
python3 -B prefix.py output
python3 -B check.py output
```

## 2. 输入与公共后端

[`inputs.csv`](inputs.csv) 包含 `i,fold,arm,a,b,p,q,n`。`fold` 为 `cal` 或 `hold`，`arm` 为 `ratio` 或 `ind`，$N=pq$。每个批、组、比例用单独的 SHA-256 计数器，以 `BRC48-20261212-v1/fold/arm/a/b/序号` 的 UTF-8 字节取摘要，按大端整数解释。从 0 开始，舍弃落入区间宽度最后一个不完整倍数段的摘要，再按余数选待判整数，合数拒绝重取。独立组的 $q\le p$ 重取整对。所有素性检查用试除。各批各组的输入按约定生成，没有先按命中情况筛选。

运行时只给 [`solve(n, order)`](prefix.py) 两个参数。它依次调用以下已有函数。

1. [`ceiling_completion_cost`](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_square_gap_prefilter.py) 以[二分整数根](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/core.py)得到 $(x,x^2-mN)$。
2. `passes_square_residue_filter` 用[常驻模 4032 位表](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_square_gap_tables.py)。
3. 通过者用 `isqrt` 检查差是否为平方，若是则计算 `gcd(x-z,N)` 并验除。若都失败，返回 `(0,0)`，只表示本次即时壳扫描未得到因子。

[前缀库](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_opportunistic_shortcuts.py)中的 `kernel13_order` 本身即调用 `kernel13_prefix`。对所有方案另做一次非计时的排列一致性检查。包括交错的 B 在内，实际前缀之后必须严格等于[结构顺序](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_multiplier_priority_jump.py)删去已用乘子的子序列。

## 3. 还原每个输入的成本

[`batch.json`](batch.json) 的 `environment` 给出解释器、CPU 亲和性、调度优先级、导入开销和进程 RSS 高水位。`compiled` 给出每批每轮每方案从公共上下文创建到完整顺序生成的 CPU 与墙钟费用。`budgets` 是包含首项的前缀长度。`memory` 中 `live` 是生成后保留的追踪字节，`peak` 是生成期间的追踪峰值。`routing` 是校准账本、排序和选择，`routing_charge` 单计写账和选择耗时。超时与中断批计数独立保留。

[`records.csv`](records.csv) 的每行对应一个 `i,tag`。`tag` 取 S、L、K、B 之一。`f,m,rank` 是成功因子、乘子和排名，完全失败时都为零。令 $C_{ij}$ 是该行 `c0` 到 `c3` 的第 $j$ 个数，$G_j$ 是同批同方案在 `compiled` 中的相应 `cpu`。第 $i$ 个输入的全收费均值，单位纳秒，为
$$
 \frac{400\sum_{j=0}^3 C_{ij}+\sum_{j=0}^3G_j}{1600}.
$$
墙钟改取 `w0` 到 `w3` 和 `wall`。两类时钟分别为 `thread_time_ns` 和 `perf_counter_ns`，每次计时从进入求解器之前到返回因子或失败之后。候选选择在批前，预筛、循环遍历、所有平方差、过滤、精验、gcd、失败及回退均在求解器内。预生成的是公共顺序，未预先物化任何输入的乘子求值。实验输入生成、策略位置的轮换和事后校验都不属于求解。计时轮停用循环垃圾回收。每一个 $N$ 的四次方案顺序采用四行平衡轮换，每个方案在每个位置一次。

另有三组列 `pre_`、`prefix_`、`rest_`，分别只含 $m=1$、首段中除首项外的部分、其余结构回退。S 的第二段为空。各组中的 `tries,roots,gcds,hits` 依次为求值数、通过模表后精验数、平方成立后 gcd 数和有效因子数。实际模块在 `eval_ns,filter_ns,root_ns,gcd_ns` 四列中单独计 CPU 时间。这些列来自另一次带探针的重放，未扣时钟调用成本，也未把循环管理费用分摊给某个模块，不能与主时间相加。

`skipped` 是进入回退后，为到达同一停止点而避免的重复求值数，含首项。若首段已命中，回退根本不执行，此列记零。`peak` 是又一次单独重放时，`tracemalloc` 按每次求解开始的当前值重设峰值后，记录的最大增量。把它加上 `live`，再与顺序生成期间的 `peak` 取较大值，得到该次的两阶段追踪峰值。Python 已分配对象、导入和模块共享常量不全在这个数内。进程 RSS 高水位还包含原始记录与仪器开销。

## 4. 汇总与成对差

[`report.csv`](report.csv) 对两批、两个组及其合并分布分别给出全体 `all`、首项失败者 `after_first`、任意乘子可命中者 `hit`、首项失败但全扫能命中者 `after_first_hit`、彻底失败者 `miss`。`early` 是首段命中人数，含预筛。`hit20,hit98` 固定前 20、98 项以便对齐比较。`cpu0_x400` 等于该组在第 0 轮的总收费纳秒乘 400，保留整数精度，其他各轮和墙钟同理。总量和均值先对四轮平均，分位数用每输入四轮平均的第 $\lceil n\alpha\rceil$ 个顺序统计量，最后才按最近整数取纳秒。`cold_mean` 将每个输入按完整单次生成收费，是摊销模型。

[`trade.csv`](trade.csv) 核对前缀收益来源。令 $b$ 为前缀长，结构基线与备选的排名分别为 $r,s$。前缀内命中者贡献净节省 $r-s$。回退命中者的额外试探数恰为
$$
 b-\#\{m\text{ 在首段中且其结构排名小于 }r\}.
$$
因为结构排名 $r$ 的命中项不在首段内。完全失败者两边都试满 625 项，净次数差为零，首段的失败费用依然计入。表中 `early_gain` 为第一项之和，`late_loss` 为第二项之和，`failed_noninitial_probes` 为所有首段失手者在首项以外的首段试探次数。

还有一个可在固定数据上复算的批量条件。保持已测单次运行分布与每次生成耗时不变，记每轮 S、备选在 $n$ 人中的未分摊运行总和为 $X,Y$，各自生成成本为 $g,h$。若改为每 $b'$ 人生成一次，备选低于 S 的 99% 当且仅当
$$
 b'(99X-100Y)>n(100h-99g).
$$
四轮同时成立的正整数区间记作 `lo99,hi99`。改为任何正节省得到 `lo,hi`。上端为 $-1$ 表示无上界，两个零表示空集。这里使用的批量模型改变的仅是预处理分摊，不为另一执行环境保证同样的运行时间。

## 5. 一次性路由成本

账本使用同一个公开 `ShortcutContext`，预期转移数填扫描上限 625，`shadow_tag` 只标识 48 位、$M=1000$、批大小 400。每个候选的 `probe_cost` 记该方案完整收费，`saved_cost` 记配对的 S 完整收费，二者之差的相反数即净节省。`hit` 指首段命中，含公共首项。校准批每输入每轮各入账一次，1600 条记录对应 400 个不同输入。用 `adaptive_trial_plan` 排序后再按预先规定的四轮门槛选择。B 只作另外的对照，未进入选路。

[`checks.txt`](checks.txt) 末两行另给出一次性费用。把整个校准批的四轮四方案全部主费用，加一次记账和选路费用，减去该批只用 S 一次的四轮平均费用，作为相对原基线的一次性增量。以留出批 S 与所选方案的四轮平均成本差作为未来一批的节省，求累计严格超过一次性增量的最小正整数批数。两项原始费用都按四倍纳秒给出，保留精度。若节省非正则没有回收期。这里包含校准用的所有备选运行，但不计事后的审计程序与仪器重放。该数字只在未来批分布及单次成本维持留出观测值的模型下成立。
