# 冻结两盒帽权的多项式适配器（独立作者检查）

对应任务机任务：`RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204` 的盒核后端。不登记 Task/CLAIM/Result/Review。

## 结果

用冻结证书中 J=2/3/40 的真实帽权宽度重建整数多项式 `P_J(z)=∏p_j(z)`：系数与原生 `convolve_hats` 逐项相同，质量、一阶矩、二阶矩精确成立；J=40 的 648 网格、21120 次更新、2416 位分母与已发布证书一致。成本结论是负面的：多项式更新的次数与位长没有优于引擎 DP，因此只交付解耦的独立验证入口，不声称提速。

## 文件

- `REPORT.md`：对象、恒等式、三实例表、成本与边界。
- `verify.py`：标准库复算，9 项断言。
- `verification_output.json`：运行输出与系数 SHA-256。
- `REPLAY_RESULT.json`：运行记录与文件哈希。
- `.gitignore`：排除 `.work/` 源副本。

## 复现

```bash
python -B verify.py
```

## 边界

未处理连续前缀适配器、真实 ζ 谱包或几何传递；素数源、盒宽费用、指数坐标费用和帽权误差均保持原样。
