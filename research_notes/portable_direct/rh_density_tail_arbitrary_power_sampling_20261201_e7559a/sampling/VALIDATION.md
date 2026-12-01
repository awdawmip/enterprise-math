# 本分支核验记录

日期：2026-12-01（Asia/Hong_Kong）。

## 执行与输入

已执行：

```bash
python3 certify_arbitrary_power_grids.py \
  --source /workspace/scratch/5c218abfdf6b/research_round12/continuous_sign/quarter_power_grid_certificate.json \
  --output arbitrary_power_grid_certificate.json
```

程序终态 `PASS`。读取的准确原证书 SHA256：
`0032cb6a288baf09fefa7c0580de2960bebef3c255ae462629edff058060dd02`。

原证书为 `EM_QUARTER_POWER_SINGLE_KERNEL_GRID_V1`、`status=PASS`。
本程序复用其80位向外舍入的G整数边界，所有重复中心的区间逐字一致。

## 有限结果

| alpha | 窗口数 | 节点出现次数 | 不同已有中心 | 负节点出现次数 |
|---|---:|---:|---:|---:|
| 1/8 | 12 | 44 | 33 | 0 |
| 1/16 | 12 | 36 | 25 | 0 |

没有新增G值、素数筛或对数值；程序逐个闭整数输出累加新帽权，真实权重计算费用保留。

## 独立组织的有理数核对

另以 Python `Fraction` 直接求

\[
\mu_i=\sum_{n=\max(X,x_i-r)}^{\min(2X,x_i+r)}
\frac{r-|n-x_i|}{r n^2}
\]

并与整数区间累加器生成的区间比较。80个新帽权全部被其生成区间包含。
对两个网格共24个窗口还分别准确核对
\(\sum_i\mu_i=\sum_n n^{-2}\) 和
\(\sum_i\mu_i x_i=\sum_n n^{-1}\)，全部通过。

该交叉核对为同作者团队的两种计算组织，未作为独立 Review。
无界采样定理不由此有限计算推出；其证明及前驱依赖在正文。

## 保留的界限

原固定核的新节点数为任意预先固定的 \(O(X^\alpha)\)、\(\alpha>0\)。
没有证明将 \(\alpha\) 随窗取零的同核普遍判据；第13轮平滑核属于另外的观察对象。
新谱余量用于指数比较，未声称其含未知Theta的常数构成有效有限认证器。
真实无界普通素数负例数量节省仍未被证明。
