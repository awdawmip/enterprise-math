# 第18轮对角分支：核验范围与最终绑定

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。
前驱 Source：`ff0bc590165c4e3859a48123c66cb1131a02ab4c`。

## 1. 最终状态

主证明已完成，有限新证书状态为 `PASS_EXACT_RATIONAL`。
最终证书内的主稿、脚本、父分支联合系数模块三项 SHA256，均与实际文件字节一致。
没有执行旧 main，没有新增普通素数 G、素数对数或 ζ 零点查询。

| 文件 | SHA256 |
| --- | --- |
| `ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md` | `946b73e1b00b1cea8d021a78e80f578a14f363a2af38f07c93f7a42b4aa51bfc` |
| `period_statistics.py` | `13459f45a3819faf278f2094f7a8634d0dd3ec8645f4fb2c569777cb02fa1468` |
| `period_statistics_certificate.json` | `2375a9c843f63e6971671426ec167794bc579fcf491bc6ffd05daf08a32ee6c1` |
| `SOURCE_NOTES.md` | `066dc0299ef77cc99a11bac7785e891be3af1e6fa5018087159097bb0fd44344` |
| `minimal_probe.json` | `4ef63b775358944bda590ccc05560309506277f67b818a73dc92c63639e8244e` |

父分支联合系数模块 `arithmetic/joint_wheel.py` 的接受接口绑定为
`b912ba8ef232e3598fd1e8443610bb301d9463e7279b4c5da74517cdf4b6af92`。
该模块为本轮精确系数输入；证书另从原除数定义计算 LCM 二次型和完整周期值，
并未仅用接口自比。

## 2. 有限证书实际检查

14组固定参数是

\[
(R,W)=(1,2),(2,2),(3,1),(3,2),(5,3),(6,6),(7,6),
(10,6),(13,30),(16,6),(30,30),(32,30),(40,35),(64,30).
\]

每组分别比较准确保留平方均值、被移除系数的 Ramanujan Parseval、原除数
LCM 二次型、单素数环带恒等式和并集上界。完整周期不超过50,000时，再从
\(L_R(n)=\sum_{d\mid n}\lambda_d\) 独立构造全部源值并取平方均值，共10个周期。

有限除数概率还逐项验证
\(\mathbb E\log\max(T,U)-\mathbb E\log T\) 与
\(\tfrac12\mathbb E|\log T-\log U|\) 的准确对数素因子系数相同。
单素数系数和 W=6 的 \(5\log2/36+2\log3/9\) 均作独立固定值核对，
不计算浮点或新素数对数。

每次生成的计数：一次到1920的 μ/φ 筛、14组系数、10个完整周期、
60,556个周期源值、162,104次除数更新。本轮新程序实际执行两次：
初版有限核查一次，最终证明完成后绑定重生成一次。合计两次 μ/φ 筛、
28组系数、20个完整周期、121,112个周期源值、324,208次除数更新。
最先固定预测并独立核验的 \(R=3,W=2\) 六点样本另见任务记录。

这些数字是所列步骤的实计数，不是全流程位运算计数或墙钟复杂度断言。

## 3. 可复算命令

从本轮完整包的根目录运行，`previous` 参数指向冻结的第17轮完整包：

```bash
python diagonal/period_statistics.py --previous previous/riemann_composite_blocks_power_windows_two_box_20261203
```

本工作区实际执行的是：

```bash
python research_round18/diagonal/period_statistics.py --previous deliverables/riemann_composite_blocks_power_windows_two_box_20261203
```

脚本仅导入已冻结的纯有理权、筛和因子辅助函数以及本轮联合系数接口。
它不会调用旧套件的主入口。

## 4. 解析证明核对与结论边界

父分支已逐段核对受限二次型、\(M_{\rho vW}\) 的完整参数范围、
\(\mathfrak s(W)^3\) 费用、内层 Perron 截断、Mellin 两次分部积分及高频尾。
sampling 作者分支独立核对统一加权卷积、增长 W 的离散度余项和实际带符号
\(C_W^{\rm bad}\) 推论，并给出被纳入主稿的 \(\mathfrak s(W)/P=W^{o(1)}\) 加强。
这些记录属于作者团队交叉核对，不是独立 Formal Review。

新主定理是对真实源的无条件解析渐近。它恢复原四分之五安排的
\((d/5)\log X\) 保留对角首项，并在本轮四分之三安排给
\((d/4)\log X\) 首项。完整已支付多项式区间
\(r\ge1/2,\ 0\le w\le r,\ 5r+3w<4\) 内还给
\(C_W^{\rm bad}=-d b_\infty(W)+o(1)\)。含2的轮积最终具有严格负的移除块非对角。

Hooley 零自由区常数没有被数值化；有限有理证书也没有认证该渐近式的有限起点。
未扩大原 G 的已证有限正性区间，未取得剩余互素源块或混合块的所需估计，
未把连续对角转移宣称为离散对角转移，未据此声称 RH。
