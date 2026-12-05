# 第19轮 Dickman 常数：有限核验及冻结记录

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。

## 1. 冻结文件与结果

最终状态为 PASS_INTEGER_INTERVAL，输出

\[
0.38934248<c_{\rm D}<0.38934253.
\]

程序内保留的更细向外区间为
\([0.3893424907806442,\,0.3893425123533089]\)。
证明给所有实数 \(z\ge2\) 的
\[
|b_\infty(W(z))-c_{\rm D}\log z|<200/3.
\]

| 文件 | SHA256 |
| --- | --- |
| PRIMORIAL_DICKMAN_DISPERSION.md | c6d3c526df6911a4e8a0af5d38bf1ce241d6728e4ad47e3238bfc0060aba126e |
| certify_dickman_dispersion.py | 0708f85d9bb2971226eb2fb1cf4ae5db82faa83ea4a70360c3747ee258ce4178 |
| dickman_dispersion_certificate.json | 5da318ff28280ff282f0e97cc655fd580dcd5f3b0d3e88b1b1bf6918437f3aa5 |
| SOURCE_NOTES.md | 65335c82d8f590421c9a3bcb73045b3171a8237a67ee708a82e34aa21403fd05 |
| minimal_moment_probe.json | daffc2560307b7e340c5e2c827643f5d56fa57f13abb48cf34aeefcb6e9e3d34 |

最终证书的 proof_sha256 和 script_sha256 已分别与实际文件字节核对。
第一次区间执行的主稿绑定曾为 null；最终冻结生成已经替换为准确绑定。

## 2. 计算方法与严格支付

程序仅使用 Python 标准库整数与有理数。节点值以分母 \(2^{256}\) 的整数端点
向外包含；没有把浮点误差估计作为证明。

π 由两个64项 arctan 有理级数及交错余项得到。
余弦用区间范围缩减、32次平方变量多项式及 Lagrange 余项。
负指数先缩小输入32倍，使用40次 Taylor 多项式及余项，再作五次区间平方。

求积上端为128。内层 Simpson 步长1/128，四阶导数费用为2/5；
外层步长1/64，四阶导数费用为137/180。每个内层余项先进入节点区间，
外层总误差再独立支付。无穷尾由
\[
\frac{\Phi(128)}{384}e^{-1/32}
\le\int_{128}^{\infty}\frac{\Phi(t)}{t^2}\,dt
\le\frac{\Phi(128)}{384}e^{1/32}
\]
准确包住。

最小能力样本先固定 W=6 的四阶矩多项式，再由16个原除数有序对独立计算。
该实现现已并入同一个正式入口，初次执行记录 JSON 保留；
没有为每个有限样本另保留一套持久程序。

## 3. 实际执行与成本

最终单次主程序包含：

| 已统计步骤 | 次数 |
| --- | ---: |
| 外节点，含0 | 8193 |
| 内层 Simpson 面板 | 8192 |
| 余弦区间计算 | 16384 |
| 负指数区间计算 | 8193 |
| 区间乘法 | 909359 |
| 原有限除数有序对 | 16 |
| 四阶矩有理系数更新 | 80 |

区间主程序本分支实际执行两次：初版计算一次，完成证明及 --output 接口后
最终绑定一次。合计32768次余弦、16386次负指数、16386个外节点、
1818718次区间乘法。W=6样本共执行两次（最初独立一次、最终主入口一次）。

这些数字只计明示步骤，不包括生成 Taylor 系数、arctan 有理和、整数除法、
文件读写等全部工作；不表示全流程位运算复杂度或墙钟加速。
没有运行旧套件，没有新增普通素数 G、素数对数或 ζ 零点查询。

两个探索性浮点调用不构成证据。其一在0附近发生消去并违反解析上界，
已弃用且如实记于 TASK_RECORD；正式区间程序没有该数值输入。

## 4. 复算入口

从完整本轮包根目录，可调用 diagonal/certify_dickman_dispersion.py。
默认生成同目录证书；--output 可指定临时文件，以便与固定证书比较而不覆盖它。
程序不导入旧轮次代码，不需要网络或外部数值包。

工作区实际命令为：

    python research_round19/diagonal/certify_dickman_dispersion.py

重放到指定文件的形式为：

    python diagonal/certify_dickman_dispersion.py --output /tmp/dickman_dispersion_replay.json

## 5. 作者交叉核对和范围

父分支已独立打开 Axler Theorem 6 与 §8 式(61)、Hwang–Tsai §2 原文；
并逐段核查本稿与程序中的补偿常数、全 t 乘积比较、200/3、
两个 Simpson 常数、无穷尾和有限超越级数。
这些是作者团队交叉核对，不称作独立 Formal Review。

本稿通过固定第18轮接口取得实际连续移除块
\[
C_W^{\rm bad}(X)=-d c_{\rm D}\log\log X+O(1)
\]
及保留真实对角的同阶修正。闭整数转移属于父分支另行完成的定理。
其余互素源非对角和混合项仍开放；本分支没有新的原 G 查询、
有限正性上端或 RH 结论。
