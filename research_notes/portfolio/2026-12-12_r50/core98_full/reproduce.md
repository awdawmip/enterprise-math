# 输入、验证和成本

## 1. 输入和差异

在公开树 `awdawmip/enterprise-math@64da42a80f8e3e5950799dcc9ef2f13e1f2bbe59` 读取以下前篇文件。Git blob 按原字节列出。两份代码还由本篇程序核对 SHA-256。

| 前篇 | Git blob |
|---|---|
| [第一配对矩形及交替余块](../core98/README.md) | `9dd8aed5a5319c78e6ef5edbc59c6abf995654aa` |
| [单核切线证书](../core98/residual.md) | `76a802785460b081fbe618ac9cf4c14beb678d83` |
| [根标签和局部像](../core98/characters.md) | `0691914c72236479f39affaf5413c10298d9974b` |
| [输入定位及外部文献](../core98/sources.md) | `8e7b41afc3e0f8778a566c675536beca1485ea40` |
| [完整群基、竖直行与算术函数](../core98/census.py) | `70243f4414bce62a1db220b76109add658a44323` |
| [双变量局部约束、陪集代表和另一符号算法](../core98/audit.py) | `4b58d4a317b035b08cb0fdeedbd9ee019f159bd2` |

原始核定义、边界、单独任务和原论文的字节定位见[前篇依赖清单](../core98/inputs.json)。本次还直接对照[一般奇根族的完整二进像](../../../../research_notes/owner_goal_20261016/p11_complete_dyadic_local_images/P11_EXTERNAL_DYADIC_VALUATION_THREE_AND_COMPLETE_ODD_ROOT_LOCAL_INTERFACE_PAPER.md)，Git blob `8f9c75e2253fb06a5931235a1ca846a8ad7fc7cd`。零上界回到严格纤维的结论使用[有理挠点与严格纤维](../../../../research_notes/owner_goal_20261016/p11_uniform_torsion/P11_UNIFORM_TORSION_AND_EMPTY_OR_INFINITE_STRICT_FIBER_PAPER.md)，Git blob `78b181e265a52be5dbc2cce6f27e5792c1638ba0`。这两项都在前篇输入树 `403a68b726328b48d6490ceab992bfed448603b2`。

分裂 Kummer 映射、局部指数、二 Selmer 判据及第一 Cassels 配对等同于 Cassels–Tate 配对，继承[前篇文献记录](../core98/sources.md)第 2 节的 Stoll、Fisher–Schaefer–Stoll 和 Shukla–Stoll 条目与版本。投影切线直接用 Shukla–Stoll (3.9)、(3.10)、定理 5.6。另用到标准的 Hilbert 互反律及局部公式、Hensel 引理、Minkowski 凸体定理和 LLL 约化。格步骤、常数和终止性在[正文补证](conic.md)中给出。没有把这些经典定理或原局部像表算成本篇新结果。

前篇已完成竖直矩形、剩余交替块的大小和 \((148,81)\) 手工求值。这里给出在原始正代表上只求余块所需位置的竖直修正、统一的局部取点、含零切线的固定单位精度计算、可复查的切点构造、一般奇根参数的对称压缩，以及余块确实改变有理秩上界的有限案例。所有新代码均属同一知情作者内部验证。没有申请独立审查、登记共享工具、调用科学服务、改动 `RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT` 的时钟或操作高阶任务。没有在两个保留核上做配对或点搜索。推导不主张文献首创或母题关闭。

## 2. 重跑

需要同级的 `../core98` 文件夹、C++17 编译器和 Python 3.10 以上标准库。以下在 64 位 Linux 上的本目录使用 Bash。Python 程序拒绝 `-O`。主样本程序要求标准输入字节精确匹配筛选摘要。每行用 LF。

```bash
set -euo pipefail
out=$(mktemp -d)
g++ -std=c++17 -O2 -Wall -Wextra -pedantic filter.cpp -o "$out/filter"
g++ -std=c++17 -O2 -Wall -Wextra -pedantic second.cpp -o "$out/second"
"$out/filter" > "$out/stage"
"$out/second" > "$out/recheck"
cmp "$out/stage" "$out/recheck"
sha256sum "$out/stage"
python3 -BI -S check.py < "$out/stage" | cmp - results.json
python3 -BI -S check.py --all < "$out/stage" | sha256sum
python3 -BI -S verify.py < "$out/recheck" | cmp - verified.json
python3 -BI -S dyadic.py | cmp - dyadic.json
python3 -BI -S check.py --core 567 26
```

[筛选一](filter.cpp)输出每个保留核的 `r s z m |T|`，末行为 `totals 3200 2075618 1172603 1646`。两份输出均为 25,181 字节，SHA-256 为 `449c41a8d86f3cead2106a01b5adfd1944bace4933f98390f55db8959e36d978`。`check.py --all` 按相同次序输出 1,646 行紧凑 JSON，共 633,018 字节，SHA-256 为 `93d731cde7ae773a48edae8cb30a408c495f97e162e1bb2c40e50cd24795f359`。三组大核的选择性例子只在摘要中另列。上界 3200 是作者为轻量复算选择的范围，探索期另在 \(r\le9250\) 用更强的必要条件 \(z\ge3\) 找到三维商的展示案例，未把探索输出当作第二个完整样本频率。

[主结果](results.json)使用零起下标。`classes` 是各基向量的后两项，`rows` 存竖直矩形。位打包由低到高对应原基次序。`bound` 为矩形秩给的上界，`full_bound` 是补余块后的界，`extra` 是余块秩。\(q<2\) 的记录跳过矩形，\(\ell<2\) 的记录跳过余块。有余块时，`reduced.lifts` 给出 \(\ker R\) 的投影基原像掩码，`projected_classes` 给出删去竖直分量后的正奇类，`bare` 与 `block` 是修正前、后的交替矩阵。每个 `traces` 项先列三个切点，再列各个地方。`p=0` 指实处。`lines` 存含改号补偿的平方类代表，`flips` 是改号掩码。`masks` 按三条线分别打包，最低位是紧随源向量的第一个目标。对每条线及每个地方的掩码异或得到该源在上三角的配对值。

## 3. 两条枚举为什么完备

[筛选一](filter.cpp)遍历异奇偶的 \(r,s\)，先排两个核，再按最大公因子过滤。用最小素因子筛分解 \(P,Q,a_0,b_0\)。\(P=2r^2-(r-s)^2<2R^2\)，\(Q,a_0,b_0\) 也小于 \(2R^2\)，其中 \(R=3200\)。合数的最小素因子小于 4,526，表中无记录且大于一者为素数。Euler 判据的模乘用 64 位有符号整数，乘数都小于 \(2R^2\)。对每个 \(t\) 计算 \((\eta_j(t))_{j\in\mathcal J}\)，用按位消元累积秩。若秩大于 \(m-2\)，再加行不会降低秩，故可提前丢弃。

[筛选二](second.cpp)从 \(0/1,1/1\) 的区间开始，以中项分数递归分割，分母超过 \(R\) 时停止。相邻端点 \(a/b<c/d\) 满足 \(bc-ad=1\)。任一内部既约分数 \((s,r)\) 可唯一写成两个端点向量的正整数线性组合，故 \(r\ge b+d\)。中项自身既约，其他内点继续落在唯一一侧，系数和因减法严格下降。于是每个既约 \(0<s/r<1\) 在限制内恰好访问一次。先排两个保留核，再筛奇偶。

第二条路线使用最大素因子表并单独分解 \(r,s,r-s,r+s\)，四者的奇素因子两两不交。\(P,Q\) 采用平方差的另一表达式。用二次互反律按 \((j/t)\) 和二进制 Jacobi 算法求位，直接枚举所有 \(2^m\) 个指数向量，数出 \(\ker L^t\) 中的 \(2^z\) 个元素，最后排序。这里 \(17^m\le PQ<(2R^2)^2\)，故 \(m\le12\)。又 \(3^{|\mathcal T|}\le a_0 b_0<(2R^2)^2\)，故第二路的位串在 64 位内。两条路线各自得出同样的筛选流。Python 还逐个重算保留下来的 \(z,m,|\mathcal T|\)。

## 4. 第二次验算

[verify.py](verify.py)对筛选流及三个单列例子执行下列比较。

- 在两个完整带符号平方类变量上重建局部约束，用前篇 `audit.py` 的 `direct_rows`、`rank` 等函数检查 \(n,v\) 和基。对 \(q\ge2\) 的核用局部陪集公式重新算竖直矩形。
- 对 \(\ell\ge2\) 的核，在**原基**的每个非竖直向量上取三个切点，重算整行，包括自配对、反方向和全部竖直目标。逐一验交替性，直接消元并把配对拉回 `lifts`，同时核对 (1) 的余块每一位和秩。
- 再按[切线对照](local.md)第 4 节反射到不同的本原整切点，不使用改号公式计算新线值，按需提高局部精度。以 (7) 对照每个旧线值的平方类。由另一套 Jacobi 和 Hilbert 符号函数算新线值的全局贡献。两条求配对路线共享输入、局部点与最初三元切点，反射的切点由原切点生成。

[验证记录](verified.json)中 1,649 个核共核对 41,310 条局部约束和 44,957 个竖直矩形位置。余块核及三个单列例子共 276 个完整矩阵，合计 14,257 个位置。其中非竖直行 555 条，3,938 个位置。另换切点 1,665 个，核对 20,973 个地方线值，其中 6,940 个第一路使用了改号。直接提升的最大精度参数为 32。`sha256_compact_jsonl` 是去掉 `reduced,traces` 后的原基记录流摘要，不包括三个单列例子。`verified.json` 的 `rows` 在余块例子上保留全部行。

## 5. 一次计时

环境为 GNU C++ 14.2.0、CPython 3.12.14，单 CPU 亲和，低优先级，地址空间上限 1,380,000 KiB。下表为一轮逐进程实测，CPU 是 `getrusage` 的用户与系统时间之和。墙钟随共享负载变化。没有计入编译、探索、写作、二进小表或外层包装进程。

| 运行 | CPU 秒 | 墙钟秒 | 最大 RSS KiB |
|---|---:|---:|---:|
| 筛选一 | 2.446737 | 50.896449 | 41,600 |
| 筛选二 | 4.102052 | 64.630409 | 81,664 |
| `check.py` | 2.038634 | 2.540076 | 17,792 |
| `check.py --all` | 2.025778 | 3.928970 | 17,536 |
| `verify.py` | 10.621044 | 64.474260 | 23,188 |
