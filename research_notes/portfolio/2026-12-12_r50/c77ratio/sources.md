# 来源、差异与复跑

## 1. 公开输入

以 `awdawmip/enterprise-math` 的提交 `403a68b726328b48d6490ceab992bfed448603b2` 为共同树。下列 14 项逐项核验 Git 对象与本地原文，[inputs.json](inputs.json) 另存路径、字节数和 SHA-256。各项的既往署名及审查范围均保持原样。

| 直接材料 | Git blob |
|---|---|
| [C77 原子刊号](../../../../research_task_records/RS-C77-RATIONAL-POSITIVE-RATIO-20261123/TP2-7352AE047A4BE2383892.json) | `5f7c95a736251589148535104da31a09777a3da8` |
| [C77 正比例任务书](../../../../research_tasks/RS-C77-RATIONAL-POSITIVE-RATIO-20261123.md) | `cbecf147d17b54a6e33f1c69d0a888cfba12123a` |
| [原 C77「两维正则部分」「位数必要性」](../../../../research_notes/divisor_extrema/20261116_c77_arbitrary_stock_pairs/TWO_STOCK_PRECISION.md) | `dd67713b07026321ffc706f2c510ced697b2ba67` |
| [有限核 §1–4](../../../../research_notes/portable_direct/c78_c87_rational_reproof_20261122_af81e5b398b7/FINITE_KERNEL_PROOF.md) | `c75106e269035d8841ea80059d705be4761d5bd8` |
| [有限积 §1–4](../../../../research_notes/portable_direct/c78_c87_rational_reproof_20261122_af81e5b398b7/FINITE_PRODUCT_BOUND.md) | `fcd810c67df217dd30d060a62a46fcc54e8331ef` |
| [近库存原对象与量词 §1](../../../../research_notes/portable_direct/c78_c87_rational_continuation_20261122_af81e5b398b7/NEAR_STOCK_SHARP_REPROOF.md) | `eb61b6d43f841b1a076a9a3ff1af3f22a6a0c613` |
| [有理归一与联合差分 §1–4](../../../../research_notes/portable_direct/c78_c87_rational_continuation_20261122_af81e5b398b7/RATIONAL_NORMALIZATION_AND_DISCRETE_JETS.md) | `5e34a35cc5419d6c5435721071bf4be6ae52e093` |
| [Hermite 插值 §5–6](../../../../research_notes/portable_direct/c78_c87_rational_continuation_20261122_af81e5b398b7/RATIONAL_HERMITE_C2_BRIDGE.md) | `12f4e3e63728e69ee1da1fa41cf190bdab5e5c13` |
| [固定紧片的量化估计](../../../../research_notes/portable_direct/2026-12-02_r2_c77_quantitative_grid_collision_e96375c9.md) | `33202e3da8c5b7573f0f9bb4e4ff7e2b3e449470` |
| [曲率计数 §2–8](../../../../research_notes/portable_direct/2026-12-03_r6_c77_curvature_lattice_collision_rate_1e8e51fc.md) | `b88bf8a6f8bc34e03136a8e61147103bf0f0825b` |
| [R49 七支完整性、边缘值收敛与箱数界](../../../../research_notes/portfolio/2026-12-05_r49/c77/README.md) | `569779b3382914ca6826dcd8de58827b72460a77` |
| [R49 逆支曲率次数](../../../../research_notes/portfolio/2026-12-05_r49/c77/degree.md) | `85d5d8d72b12e48416d5a149a958623d34ec5489` |
| [R49 88 位区间验证器](../../../../research_notes/portfolio/2026-12-05_r49/c77/verify.py) | `ba4a493d0cef3f04147a47a5275b30dd4a2a8c89` |
| [R49 七支证书](../../../../research_notes/portfolio/2026-12-05_r49/c77/certificate.json) | `e3e1dd9d8cc3c26b6806c48883db64f75058a530` |

任务书针对正比例差的全库存高精度充分性及与近库存的拼接。原 C77 的固定比例实分析及后续有理核、差分、插值、正则片与曲率估计均属前件。本轮衍生问题是**临界精度下的局部分布**。R49 已给出两窗的七支完整性、微窗 42 个有向对的曲率、原节点值的全域收敛和临界拥挤下界。本轮重放其验证器，未将七支发现重计为新结果。

新增的联合相位满秩与微窗有限阶证明，给出每箱点数的完整临界极限、实际比例的统一幂次误差、局部锐阈值与两端展开。这些是有限库存整数点计数的极限结论。没有模拟省去三尾，也没有把两个有限箱竞争事件当作独立事件。连续逆支、区间算术、平移格测度和 Fourier 分析均为外部经典辅助工具。没有把库存平面或十四维环面解释成原生空间，仍保留无原生平面的离散六条 Cell 轴和单独定型的时间。未作原生 BRC 执行、领取、正式评审或真值晋升。

依赖的通常分析事实包括实解析隐函数定理、实解析非恒定函数单个水平集零面积、紧集上一致连续、压缩映射原理、Riemann 和、三角多项式一致逼近和支配收敛。有理区间只证明列明的有限代数不等式。数值程序没有替代这些无限极限定理，也没有将全部实参数常数声明为可计算有理数。

## 2. 程序和数值格式

四个入口及 [geometry.py](geometry.py) 均为本轮新作，只用 Python 标准库，不读取实时任务或网络。每个入口对标准输出生成确定性 JSON，失败则抛出异常。不要使用禁用断言的 `-O`。旧 [R49 verify.py](../../2026-12-05_r49/c77/verify.py) 可在原目录另行运行，其原始 88 位结果与所存证书吻合。

| 入口 | 用途 | 输出 |
|---|---|---|
| [rank14.py](rank14.py) | 五组严格求逆和一个 14 阶行列式 | [rank14.json](rank14.json) |
| [taylor.py](taylor.py) | 中心七阶、全微窗八阶隐式系数，逐点证明二至五阶联合满秩 | [taylor.json](taylor.json) |
| [occupancy.py](occupancy.py) | 换基、切块、卷积、闭窗导数控制、两端常数 | [occupancy.json](occupancy.json) |
| [audit.py](audit.py) | 中点格的精确二项矩复算 | [audit.json](audit.json) |

`occupancy.json` 中带 `times_1eN` 的上下整数须分别除以 \(10^N\)。第零项是空箱概率。`basis` 依次存两列和是否反射第二轴的符号。`shifts_at_unit` 是在此换基下的整数对。所有系数以 \(s=1000\Delta\) 为自变量。记录的是 \(ds_*/d\beta\)，若改求 \(d\Delta_*/d\beta\) 须再除以 1000。中点检验的数值只用于算法交叉核对。主结论必须用整个窗口的平均包围。

在本机 Python 3.12.14、单 CPU 亲和及约 1.4 GiB 地址空间上限下，四个入口各双跑，逐字节一致。[复跑计时](timings.json) 给出第二轮的实际字节数、墙钟分项和总耗用。四项合计 CPU 4.3350 秒，墙钟 7.0352 秒，最大单子进程 RSS 11,136 KiB。不含前期探索、R49 旧证书重放或写作。

## 3. 留下的问题

临界积分只在有联合非共振证明的共同窗成立。即便每一对分支都有非零曲率，也不能直接将这一证明移到别的多支区域。全库存的临界比例还要处理其他完整分支集及退化值附近的质量。对本微窗，同步取细箱或逼近转零阈值时，本文只在定量误差小于主项的区间给出等价式。具体有限库存的首个可用规模、最优误差幂次和物理执行时间未给出。下一步可在其他正规分支窗检验联合导数满秩，并比较其精确相位分布能否统一积分。
