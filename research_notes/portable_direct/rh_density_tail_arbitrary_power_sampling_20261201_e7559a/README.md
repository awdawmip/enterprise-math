# 第14轮：原核零密度转移与任意固定正幂采样

先读 `REPORT.md`。原固定核、全部整数背景、普通素数及真实端点保持。

主要结果：全实区间 `1 <= x <= 10^29` 上 `G(x) > sqrt(x)/50`；同核任意预先固定 `alpha > 0` 的正幂节点观察定理；可容许次多项式归一化误差的带负阈值计数判据。

新证书统一重放（仅 Python 标准库）：

```bash
python3 replay.py --previous previous/riemann_finite_height_sign_exception_counts_20261130
```

完整交付包已在上述相对位置保留第12轮378份前驱文件。源码仓库只保存本轮最小科学批次；在源码目录执行时，可用 `--previous` 指定从前驱包提取的目录。三份新证书必须全部 `BYTE_EXACT`；帽权另用准确分数复核。

`recovered_round13/` 是第13轮30份原科学文件的归档副本。本轮没有重跑该轮数值主程序。它的原 `replay.py` 有自身的参数与依赖，恢复不等于新执行。

读取顺序、费用与开放对象详见报告和各分支证明。主成果不是 RH 证明；实际无界负例数量节省及原道路骨架上界仍开放。作者交叉检查不是独立 Review。

包级 `PUBLICATION_RECEIPTS.json` 记录不可变 Source 与 Activity；`PACKAGE_MANIFEST.json` 记录交付内容。数学来源不以流程回执替代。
