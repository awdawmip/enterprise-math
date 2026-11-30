# 有限正乘法盒平均分支

先读 `FINITE_BOX_KERNELS_AND_TAIL_COMPRESSION.md`。本分支是作者证明与作者有限复算，不是独立 Review；未证明无界亏缺或真实骨架锚点。

本目录的确定性复算只依赖 Python 标准库及完整前置包中唯一的 `certify_fast_harmonic_energy.py`。旧 helper 仅导入，不运行旧 main。

在当前工作树：

```bash
python research_round13/finite_smoothing/certify_finite_smoothing.py \
  --previous deliverables/riemann_finite_height_sign_exception_counts_20261130
```

在最终归档根：

```bash
python finite_smoothing/certify_finite_smoothing.py \
  --previous previous/riemann_finite_height_sign_exception_counts_20261130
```

将重新生成 `finite_smoothing_certificate.json`。输出记录完整输入与脚本的 SHA-256、旧 helper 的 SHA-256、全部区间整数端点和计算成本。未在证书中使用二进制浮点近似、实指数或概率素性测试。

已通过的范围：28 个 `F_J`，其中 `J=1..4`、`x=1,2,4,8,16,32,64`；1,864 个有效整数源核以截断多项式子集差分、盒样条密度积分两种公式交叉核验。每项保留所有整数背景与实际 `1/n`。筛上界 311，64 个素数对数及 4 个新有理盒对数；总计 68 次有限 atanh 求值、每次 100 项与显式余量。helper 导入的调和前缀与 Bernoulli 生成另计。

解析证明还包括：`R_infinity=4/pi`；直接尾误差 `<L0*x/[3(J+1)]`；尾均值相位校正误差 `<L0*x/(48J^3)`；`J=4r` 时正 Gauss 尾压缩误差 `<L0*x*4^(-r)/(27r^2)`。最后一条只认证解析误差与常数代数，没有实际生成无限尾 Gauss 节点或其矩。
