# 旧区间上的任意正幂网格：准确重聚合

本包只重用第11轮已保存的普通素数核 G 的80位向外区间，不重新生成素数、对数或核值。解析判据由主研究稿负责，本包验证固定12窗上的选点、源区间成员关系和正权预算。

## 固定规则

- ε=1/16，X=2^k，m=2^ceil(k/16)。
- 理想对数中点 y_j=X·2^((2j+1)/(2m))。
- 舍入到旧平方根网格 h=2^floor(k/2) 的最近节点；准确中点相等时取左点。
- 每次出现的权重均为1/m。重复节点按出现次数保留。
- 预算为 A_±²=(1/m)Σ_j G(n_j)_±²/n_j。

选点比较全部使用整数：
(2n+h)^(2m) 与 (2X)^(2m)·2^(2j+1)。
没有以浮点或近似指数判断节点。每个选择保存左右相邻中点的准确幂比较见证。

## 已完成的结果

12个窗口中 k=1,...,12，因此这批固定输入恰好每窗m=2；理论定义的m会随k继续增长，例如k=17时m=4。

共24次节点出现、24个不同中心，所有原区间下端严格为正。12窗的负平方预算全部准确为0。

| X | 选中的旧节点 |
|---:|---|
| 2 | 2, 3 |
| 4 | 4, 6 |
| 8 | 10, 14 |
| 16 | 20, 28 |
| 32 | 40, 52 |
| 64 | 80, 104 |
| 128 | 152, 216 |
| 256 | 304, 432 |
| 512 | 608, 864 |
| 1024 | 1216, 1728 |
| 2048 | 2432, 3456 |
| 4096 | 4864, 6912 |

最大窗口只取2个旧节点，准确Fraction计算后，其正预算的严格向外显示为：

0.25534531502179616961111404606022823
≤ A_+² ≤
0.25534531502179616961111404606022824。

完整Fraction端点、80位向外整数端点及逐窗结果保存在certificate.json。这里采用1/m和分母n_j，与前轮帽权预算是不同的定义，不能直接比较数值大小来声称能量证书改善。

## 文件及复算

- reaggregate_log_midpoints.py：只使用Python标准库。
- fixed_input_excerpt.json：24个选定原区间的完整记录及准确选点见证。
- certificate.json：12窗新预算、原始来源和所有成本计数。

用本包摘录自足复算：

    python reaggregate_log_midpoints.py

如需重新检查摘录与原证书的逐项相等及网格成员关系：

    python reaggregate_log_midpoints.py --source-certificate /path/to/r11_prime_trapezoid_certificate.json

首次执行已用实际原证书完成SHA核对、旧rows[k].nodes成员核对和完整G记录复制。随后只用摘录独立复跑一次，产生的certificate.json逐字相同。没有执行原证书生成器。

## 固定来源

Repository: awdawmip/enterprise-math

Commit: 26e4da82e916de0191dc55181ff70de1b92e7fdf

Path:
research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/prime_trapezoid/prime_trapezoid_certificate.json

Source SHA-256:
9bed9ef6da3cbd533bfca52b1141735a7cbcb4814b37a84245131e86d681de00

Source Git blob:
16308188384b6d45fa6bdd2428104514d743a762

新增素数筛、对数求值、G求值、旧生成器执行、浮点选点决定，全部为0。有限区间正性与本次准确重聚合不承担无界算术量词。
