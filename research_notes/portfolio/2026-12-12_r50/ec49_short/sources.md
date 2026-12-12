# 依据、依赖与复算

## EC49

[原题书](../../../../research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md)及[刊发记录](../../../../research_task_records/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122/TP2-DB171770183E82051548.json)要求真实锚、一次移相、单位分母类及对短窗供给的实质改进。BRC16943 与 EC49FWS 的冻结文件、七例相位见证、局部允许集以及 R42 锚投影的逐项出处见[此前作者稿来源表](../ec49/sources.md)，有限例见[该稿复算](../ec49/replay.md)。本文沿用[该稿](../ec49/README.md)第 2 节、第 3.2–3.3 节、第 4–5 节的论证及其注明的外部依赖，包括稀疏侧的 Weil 素模 Kloosterman 界。第 3.1 节的短窗式由本稿的[式 (1)](README.md)替换。正文涉及的一切极限都只对所定义的真实锚集合与窗口取，不对原生 X6 动力学作推断。

## 本稿的解析输入

1. Larry Guth、James Maynard，[New large value estimates for Dirichlet polynomials](https://arxiv.org/pdf/2405.20552v2)，v2，2026-04-07，页 1，定理 1.1。所读 PDF 的 SHA256 为 `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae`。若 $|b_n|\le1$、$t_r$ 在 $[0,T]$ 内 1 分离且 $|\sum_{N\le n\le 2N} b_n n^{it_r}|\ge V$，则点数至多
$$
 T^{o(1)}(N^2 V^{-2}+N^{18/5} V^{-4}+T N^{12/5} V^{-4}).
$$
[密度证明](density.md)只在固定一个特征、实部至多 $21/25$ 时使用。这篇论文的第 13.1 节说明了从大值到 $\zeta$ 零点密度的方法。其定理 1.2 与推论 1.3 本身没有给出这里所需的任意特征族计数。[检测证明](detector.md)另给出含导子的四次矩、指数平滑和提升长度的参数选择。靠近实部 1 时，[联合矩阵](density.md)用所有特征共用的多项式及本原性直接处理。
2. Tanmay Khale，[An explicit Vinogradov–Korobov zero-free region for Dirichlet L-functions](https://arxiv.org/pdf/2210.06457v1)，v1，2022-10-12，页 1，定理 1.1 式 (1.2)。所读 PDF 的 SHA256 为 `e232e295f93e4b3be4e33d4a0043145645832316fd765fde89eadfc7b735c136`。对 $q\ge3$、任意模 $q$ 特征、$|t|\ge10$，下列区域中无零点
$$
 \sigma\ge 1-
 [10.5\log q+61.5(\log|t|)^{2/3}(\log\log|t|)^{1/3}]^{-1}.
$$
[区间证明](interval.md)只用同页式 (1.4) 的数量级。导子 1 可用该页 (1.1)，或利用主特征 $L(s,\chi_{0,3})=(1-3^{-s})\zeta(s)$。无导子 2 的本原特征。上述两篇论文均只核对所引原页和适用条件，没有复证其主体定理。
3. 经典的 Dirichlet 特征及 $L$ 函数事实可参看 Davenport，*Multiplicative Number Theory*，第三版，或 Montgomery、Vaughan，[Multiplicative Number Theory I](https://doi.org/10.1017/CBO9780511618314)。使用特征正交与唯一本原来源、Euler 乘积、解析延拓、固定竖条多项式增长、完成函数消极点后的一阶整函数性质与 Hadamard 乘积。对导子 $q$ 的本原 $\chi$，以 $\chi(-1)=(-1)^a,\ a\in\{0,1\}$ 定奇偶，函数方程所取规范为
$$
 L(s,\chi)=W_\chi(q/\pi)^{1/2-s}
 \frac{\Gamma((1-s+a)/2)}{\Gamma((s+a)/2)}
 L(1-s,\bar\chi),\qquad |W_\chi|=1.
$$
在 $|t|<10$ 使用经典无零区 $1-\beta\gg1/\log(3q)$，允许实特征有实的例外零点。若例外零点存在，还用 Siegel 定理的推论 $1-\beta\gg_\nu q^{-\nu}$，任意固定 $\nu>0$。因此正文的全模数短窗均值结论含无效常数，未给最小可用 $x$。这里只引经典定理，没有核对专著中的具体页次。

本文给出所需小幂模数版本的导出与锚应用，不主张一般短区间均值界的首创性或最优模数范围。

## 复算

在本目录运行

```sh
python3 -BI -S verify.py | cmp - checked.json
```

[程序](verify.py)仅用标准库。先以有理数核对各线性指数在区间端点的余量，及二次恒等式和判别式。再在 $\mathbb Z[z]/(z^4-z^2+1)$ 中以导子 $1,3,5,7,13$ 的 21 个本原特征核对 441 个有序对的整周期平均。以 $32\le n<64$ 上的整数测试权和 $1\le k\le4$ 对照先求特征和再乘方与先卷积再附特征的两种精确算法，共 84 例，四重卷积有 34605 个不同乘积标签。[固定输出](checked.json)含程序的 SHA256。有限核对只检验上述算术及系数步骤，解析定理依赖正文证明。
