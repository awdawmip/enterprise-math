# 有理校验与同输入开销

## 绑定与复算

程序使用 Python 3.10 以上标准库，除内存中验证旧入口的可选一步，全部依赖在本仓库。由本目录运行以下命令。成本程序在 Linux 上执行，如指定的处理器不可用，可改成本机有权限使用的一个核。

```sh
python3 -B -S check_kernel.py | cmp - kernel.json
python3 -B -S check_t5.py | cmp - certificates.json
python3 -BI asymptotics/coefficients.py | cmp - asymptotics/coefficients.json
out=$(mktemp -d)
taskset -c 4 python3 -B -S cost.py --timing "$out/timing.json" > "$out/work.json"
cmp "$out/work.json" work.json
```

[导入校验](check_t5.py)还接受一份[原始 T5 文件](https://github.com/awdawmip/enterprise-math/blob/9e6e9abe813aa17a7eff1ee8278e2f0e9f73312c/src/enterprise_math/spectral_precision.py)。本轮两条方式均实跑。额外传入路径时，先核对固定文件及[既有扩展](../../../portable_direct/20261118_fair_queue_6b0fba/twelfth/wallis_t5.py)，再在内存中的原 `spectral_precision` 模块插入两组相对导入，不改原文件。旧入口保留。本次经同一模块运行 `jacobi_certificate`，没有另行调用原有十进制求值程序。

```sh
python3 -B -S check_t5.py /path/to/frozen/spectral_precision.py | cmp - certificates.json
```

最小调用如下。`carrier` 是确定版本的历史适配器，原始三条令牌各步都取单位观察权。缺失源输入时没有另一种演化程序替代。

```python
from bind import history
from t5_jacobi import jacobi_certificate

c = history()
receipt = jacobi_certificate(64, 16, 8, carrier=c, guards=8, compact=True)
assert (receipt.interval[1] - receipt.interval[0]) * (1 << 393) <= 1
```

程序输出精确有理区间、原始有序轨道摘要、第一模态缩放区间、完成相位平方区间、总工作位数、可选压缩位数、矩数、上界三次方、最优平方宽度的保守下界以及 CWM 调用计数。压缩额外损失按[式 (18) 及其后说明](integer.md)另加。计数针对端口操作，不转述为物理步数。

## 确定性检查

- [check_kernel.py](check_kernel.py) 与 [kernel.json](kernel.json) 核对 130 个整系数正交行、400 组精确矩问题，以及 640 次有理迭代比较。辅助点包括 $A=1$ 的极值问题。真实最优值由独立的幂基方程求解。样本中的最大比值约 1.021318，对应 $k=1,d=9,z=1/4096$。另做 24 组四阶系数检验，在 $k=2^{20}$、$d=1,2,4,8$ 和 $z=1/2,1/4,1/4096$ 上，$(R-1)$ 除以 (9) 主项后距 1 均小于 $1/1000$。这些抽样不构成一般证明。
- [check_t5.py](check_t5.py) 与 [certificates.json](certificates.json) 检验 13 组单位三端口输入，每组分别使用未压缩和压缩选择器。$d=0$ 不需要压缩。$q\le16$ 时另从具名步装配三份全链，逐阶核对换位后的顺序主子式，合计 78 个符号。两端点处所有真前缀主子式为正，全阶主子式分别非负和非正。这与首根两侧的二分支相容。全部 26 份完成区间有共同内点，五个非法输入均按约拒绝。较长历史按完整 12 层周期及发生序号指定，不物化 $2^{60}$ 层。
- [渐近附录的核对程序](asymptotics/coefficients.py)另从系数和、范数与正定差式检查关键有限恒等式。没有用浮点拟合来决定临界次数。

## 同输入的程序对照

[计时程序](cost.py)的每条路径使用相同的 $q$、前 $k+2d$ 个相位系数、工作网格 $B$、额外位数 $g=8$ 和带符号 CWM 端口。每次从绑定后实际重建 12 步历史开始，包含端口操作、每级反代、系数构造、交集、最终开方及证书生成。共同模块导入、额外主子式测试、结果比较和存盘不计入。单项式把尾项开始位置移至 $k+2d$，取零阶多项式。稠密法以真实归一矩求解幂基方程进行设计，所得多项式仍走相同的 CWM 证明路径。所有方法各重复四次，循环切换先后，不剔除慢例。

下表时间为进程 CPU 中位毫秒，测试机 Intel Xeon Platinum 8573C，处理器亲和集为 4，CPython 3.12.14。最后两列为区间宽度 $\le 2^{-p}$ 可取的最大整数 $p$。本表每行稠密、精确 Jacobi 和压缩三个方案恰好给出同一个 $p$，但准确宽度不必相等。如此比较没有要求所有方案都达到同一最终位数。

| $q,k,d$ | 单项式 | 稠密 | 精确 Jacobi | 压缩 | 单项式 $p$ | 三种平方余项 $p$ |
|---|---:|---:|---:|---:|---:|---:|
| $2,8,4$ | 2.462 | 3.505 | 3.218 | 3.308 | 20 | 35 |
| $2,16,8$ | 3.154 | 8.529 | 5.390 | 6.149 | 38 | 71 |
| $4,8,2$ | 2.759 | 4.171 | 3.622 | 3.211 | 37 | 47 |
| $8,8,8$ | 7.897 | 108.509 | 96.654 | 12.430 | 119 | 154 |
| $16,16,4$ | 8.178 | 26.073 | 24.350 | 10.075 | 167 | 192 |
| $64,16,8$ | 27.456 | 341.859 | 317.439 | 33.296 | 349 | 393 |
| $2^{20},3,3$ | 8.159 | 25.648 | 24.717 | 9.616 | 352 | 362 |
| $2^{60},2,2$ | 27.833 | 44.980 | 44.277 | 29.032 | 715 | 721 |

[逐次时间](timing.json)同时保留 CPU 和墙钟。[执行计数](work.json)按法记录观察端口和宽度。$q=2$ 的实际输入为准确的整数，端点位数增加时分母仍小，压缩引入的额外卷积反而拖慢。$q=64,k=16,d=8$ 时，缩放网格 463 位，压缩网格 150 位，传给端口的公共分母及整数系数最大位长从 7,813 降到 628。压缩前的多项式设计仍有长整数，不能从这两个数推导总内存缩小相同倍数。$q=2^{60},k=d=2$ 时相应数据为 748 位、258 位、3,509 降至 1,128。

13 组运行的每一份证书都在 [certificates.json](certificates.json) 给出 `phase_grid_endpoints`。除以 $2^B$ 即还原完成区间。`first_mode_scaled_grid` 同样还原 $Y_q$ 的端点。每组的第一条记录为准确系数，第二条为压缩选择。精度统计均按位长和整数比较得到，未评估经典圆周常数或三角函数。
