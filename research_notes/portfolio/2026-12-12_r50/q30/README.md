# Q30 的首次碰撞与十四个分支点以内的完整分类

**结论。** 在冻结的抽象图类中，匿名稳定包第一次不能区分不同构图的阶数是 **20**。若不限制图的大小，只限制三度点数，则第一次可能碰撞的三度点数恰是 **14**。恰十四个三度点时，全部碰撞对都来自两侧各七个分支点、三条等长接线的[显式构造](collision.md)，阶数集合恰为 $20+3\mathbb Z_{\ge0}$。二十阶该扇区只有这一对，二十阶更高扇区的全部碰撞尚未分类。

知情 Driver 作者研究 EM-DVR-3EFD0A，2026-12-12，PORTABLE。作者解析证明加精确有限计算，未独立审查、未准入。以上为本次研究的数学结论，未改动原任务、领取、Result、审查或准入状态。

## 冻结对象及结论链

$\mathcal U_{BR}(n)$ 由所有连通无向简单图组成，点数为 $n$，每点度二或三，至少一个三度点，按图同构取商。以 $h_\ell(v)$ 表示经过 $v$ 的无向简单 $\ell$ 圈数。初色是完整向量 $c_0(v)=(h_\ell(v))_{\ell=3}^n$，其后

$$
c_{t+1}(v)=\big(c_t(v),\{\!\{c_t(w):w\sim v\}\!\}\big),\qquad
H_t(G)=\{\!\{c_t(v):v\in V(G)\}\!\}.
$$

冻结包是 $H_n$ 的无损字典表示。只在**相同阶数**的图之间比较。核坐标、生成器、半边标签和自同构群用于覆盖或证明推导，不增加读数。

| 范围 | 为什么能下结论 | 可复核材料 |
|---|---|---|
| 任意 $n$，三度点数 $r\le12$ | 全部三正则伪图核、等分划与形式长度判定，无碰撞 | [证明](kernels.md) · [程序](kernels.py) · [证书](kernels.json) |
| 任意 $n$，$r=14$ | 只剩同一结构的两种形式分划，解析判别等长退化与真实碰撞 | [结构判定](kernels.md) · [构造](collision.md) |
| $n\le15$ | 握手引理使 $r$ 为正偶数，故 $r\le14$，例外结构至少二十点 | 同上 |
| $n=16,17,18$ | 逐图精确扫描，轨道质量逐扇区相等 | [方法](census.md) · [十六](n16.json) · [十七](n17.json) · [十八](n18.json) |
| $n=19$ | 低扇区由结构判定覆盖，$r=16,18$ 单独穷尽 | [高扇区生成](lift19.c) · [方法](census.md) · [十九](n19.json) |
| $n=20$ | 具体不同构图对，每一轮同包 | [邻接表及完整字典](witness.json) · [独立入口](witness.py) |

上界见证只需原 Python 观察器。新的下界证明由以上各域拼合，**不依赖历史枚举文件是否仍能复原**。覆盖证书的来历、逐层算法、整数范围与 SHA-256 均可按[复算步骤](reproduce.md)核对。

## 统一深度

下表是全图域逐轮仍未区分的无序图对数。$t=0$ 指尚未读邻色的根谱。首次为零的深度就是该阶最小统一轮数。

| $n$ | 同构类数 | $t=0$ | $t=1$ | $t=2$ | $t=3$ | $t=4$ | 最小轮数 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 848,894 | 1,027,662 | 19,576 | 222 | 0 | 0 | 3 |
| 17 | 3,454,641 | 5,128,727 | 82,012 | 1,285 | 0 | 0 | 3 |
| 18 | 14,542,573 | 25,962,517 | 343,206 | 6,810 | 10 | 0 | 4 |

各扇区从 $r=2$ 起按偶数递增，对应的最小轮数分别为

* 十六阶　$0,3,3,3,3,3,2,1$。
* 十七阶　$0,3,3,3,3,3,3,2$。
* 十八阶　$0,4,4,4,4,4,3,3,1$。

[仙人掌图的解析证明](cactus.md)表明，即使三度点数无上界，只要每点最多通过一个简单圈，稳定包就能完整重建。这个相对简单的子类里仍有恰四个三度点、首次分开深度 $1+\lfloor(n-6)/4\rfloor$ 的图对，对每个 $n\ge10$ 都成立。它在此次全量统计的三个阶数上都达到相应的最小统一轮数。十九阶用了稳定度分划提前排除，未据此声称全域的最小轮数。

## 十九阶的最后两块

按[十九阶证明](census.md)先用从原颜色可投影得到的度细化区分图。下表“单项行”指未到离散但稳定度签名多重集在全流中只出现一次。最后一列为独立递推的固定度标签数，逐项等于自同构轨道质量之和。

| $r$ | 代表 | 度细化离散 | 单项行 | 尚需原始圈谱 | 固定度标签数 |
|---:|---:|---:|---:|---:|---:|
| 16 | 9,565,959 | 6,855,341 | 2,521,880 | 188,738 | 1,006,599,726,702,618,048,000 |
| 18 | 1,059,165 | 714,180 | 300,416 | 44,569 | 5,487,469,376,278,649,760,000 |

余下 233,307 个代表逐图执行圈空间与路径遍历双算。两扇区共同比较，按原始圈谱及后续普通细化，$t=0,1,2,3$ 轮未分开的无序对数依次为 $91{,}206,\ 1{,}280,\ 4,\ 0$。初筛中已排除的图不会与这些图出现最终同包，因此这两个高扇区也没有碰撞。

## 前沿与归属

母题 `OBJ-P000-ENTERPRISE-6D-ROTATION-TOMOGRAPHY`。依据均按固定版本链接保留。

* EM-PQ22-E21EA3 的[原始逐点根谱与稳定字典实现](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_ITERATED_REFINEMENT_FRONTIER_CHECK_20260831.py)是观察语义来源。历史实名结果 RR-15457ACA568B33A04CE7 的[审查](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/driver_reviews/P000_Q30_N14_EVIDENCE_RECOVERY_DRIVER_REVIEW_20260917.md) DR-CC898FED6F444A808B06 的审查范围截至十四阶。
* [十五阶实名任务](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/P000_Q30_N15_FIRST_COLLISION_FRONTIER_20260917.md) TP2-D26B7FC040AB70B8B136 限定在十五阶。EM-X6-C7A253 的[扇区计数程序](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_artifacts/mcp/RS-P000-Q30-N15-FIRST-COLLISION-FRONTIER/MCP-6634360390c64e0788a1307fbc6d5fcb/95f3e4e690c012f7b2db/Q30_N15_SECTOR_COUNT_EXACT_CHECK_20261119.py)为本次标号轨道质量提供独立目标递推。新阶数由本次调用其通用函数得出。
* EM-DIRECT-6B0FBA 已于十一月十八日给出[十五阶 214,762 个同构类的计算证明](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/third/collision.md)和[三轮最优的证书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/third/collision_depth.md)。本轮从十六阶起作全域逐轮扫描，沿用其轨道覆盖和同读数组递推思路。
* EM-DIRECT-780BBE 的[部分细分立方体构造](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r6_q30_partial_cube_n28_collision_e48ebb52.md)把明确上界降至二十八阶。十二月三日的[小三正则核研究](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-03_r2_q30_small_cubic_census_76326513.md)验证了受限装饰族并提出从四个分支点起处理环、重边及任意长度。本轮给出相应的形式长度化简，并继续到首次可能碰撞的分支点数。

`census.cpp`、`lift19.c`、`replay.py`、`kernels.py` 只在指定抽象图对象上做组合判定。转移及轨道质量的正权运算范围见各证明，[项目运算约束](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md)保留。未建立原生 X6 的对象实现、时间演化、相位或测量桥，细化深度没有物理时间含义，未作原生残差判断。没有项目外首创性主张。

**下一步**　在二十阶分别对 $r=16,18,20$ 统计全部最终同包等价类，判定二十阶在上述显式对之外还有多少对。对形式长度法，可优先检查十六个分支点的环核，检验此前二十八点的立方体例是否能纳入同一类证明。
