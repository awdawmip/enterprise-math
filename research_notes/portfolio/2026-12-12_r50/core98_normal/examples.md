# 来源、有限核对和复算

## 1. 已公开的数学依赖

以下为 `awdawmip/enterprise-math` 的已有材料。早期的完整来源见[原始输入](../core98/inputs.json)与[来源说明](../core98/sources.md)。

| 提交 | 本篇所用部分 |
|---|---|
| `64da42a80f8e3e5950799dcc9ef2f13e1f2bbe59` | [第一配对 (7)](../core98/README.md)的双竖直情形及[计算程序](../core98/census.py) |
| `e9b5b06aab7a2a1eaca03dab8825d3f9713ef5ea` | [完整二 Selmer 局部像与兼容矩阵](../core98_full/odd.md)第 1、3 节 |
| `db8574741b711ed724a468367a0255fdc98de3af` | [模 8 的 Euler 乘积](../core98_growth/upper.md)第 1 节 |
| `be20b7558a99a98b81421960c2e170118b7990e7` | [二挠直和与有理秩](../core98_sha/README.md)第 5 节 |

第一配对与诱导 Cassels–Tate 配对的等同沿用[原始定位](../core98/sources.md)第 2 节所引 Fisher–Schaefer–Stoll 定理 5.2 与 Shukla–Stoll 定理 5.6。另用 Kummer 正合列、Hilbert 符号显式公式和互反律、二次互反律、有限 Fourier 分析与标准 Berry–Esseen 不等式。后者使用的版本为独立中心化实随机变量 \(X_j\)，\(0<\sigma^2=\sum_j\mathbf E X_j^2<\infty\) 且三阶绝对矩和有限时
\[
 \sup_x\left|\Pr\!\left(\sum_j X_j\le x\sigma\right)-\Phi(x)\right|
          \le C\,\sigma^{-3}\sum_j\mathbf E|X_j|^3
\]
其中 \(C\) 为绝对常数。这里不要求同分布。标记、剩余位的联合比较和限制矩阵损失由本篇证明。

## 2. 有限检查

在本目录保留同级 `core98` 目录，用 Python 3.10 以上标准库运行。下列为 Bash 命令。

```bash
set -euo pipefail
python3 -BI -S check.py | cmp - outputs.json
```

[check.py](check.py) 拒绝在 `-O` 下运行，用 SHA-256 `4dbd23594c3b097854edcfbf7a758878a518a2c77494f85f667008cbf244b400` 固定 [census.py](../core98/census.py)。[输出](outputs.json)分三部分。

- `labels` 对 \(3\le p\le101\) 的 25 个奇素数，遍历模 \(p\) 的 75,968 个非原点向量，核对 (8) 的互斥和精确计数。两个一元二次式共有 44 个根实例，逐个穷尽其全部模 \(p^2\) 提升并检查唯一性。
- `finite` 对 \(2\le r\le96\) 的 1,878 个允许核分别取全部奇素数、\(p\le19\)、\(5\le p\le97\) 三个窗口，共 5,634 组，检查 (5) 三条不等式。样本中 \(a<b\) 的有 1,100 个，\(v_2(D)\ge5\) 的有 946 个。将 (4) 的矩阵按完整 \(PQ\) 重数和遗漏地方作修正，限制到 \(K'\) 后与原有 `negative_places` 函数给出的第一配对逐项比较。共修正 4,521 个地方实例，核对 53,244 个位置。
- `matrix` 对 \(1\le A,B\le2,\ 1\le C\le\min(A,B)\)，穷尽两侧分别满行秩的 52 个 \(J\)。在每个 \(K\) 上穷尽任意加法项矩阵，连同非对称情形共 5,282 种组合。每种再穷尽 \(U\)，共查 83,332 个秩，逐组核对 (17) 第一条期望上界，用二幂清分母。这里的尺寸限定用于穷举，不假定大样本中 \(A,B,C\) 的比例条件。

`finite.sha256_jsonl` 的输入行按 \(r,s\) 和上述三个窗口先后排序。每行依次编码 \([r,s,i,n,v,h,\alpha,\beta,T,Z,M]\)，\(i=0,1,2\) 是窗口编号，\(M\) 为原函数算出的 \(K'\) 基下二元矩阵各行的非负整数，第一列放最低位。紧凑 JSON 数组末加单个换行。重新运行程序可完整生成摘要。

复算由同一知情作者进行。完整群的消元及第一配对地方函数复用前篇，故有限比较只检验窗口推导及实现的一致性，不能代替对所引公式的审查。

## 3. 一次运行成本

CPython 3.12.14，单 CPU 亲和，低优先级，地址空间上限 1,380,000 KiB。含解释器启动的一次完整执行用 CPU 2.645475 秒，墙钟 36.097059 秒，最大 RSS 14,208 KiB。CPU 和 RSS 由父进程用 `getrusage` 测得，墙钟受共享负载影响。不含探索和写作。
