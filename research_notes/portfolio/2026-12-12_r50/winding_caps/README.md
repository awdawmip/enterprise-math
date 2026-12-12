# 固定绕数和系数上限的双项成本，含两条逐预算精确解

母题 9，`EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING`。`EM-DVR-3EFD0A` 组织的同轮 PORTABLE 知情作者研究，未独立审查，未准入。本稿保留实际整圈数并单列系数资源。

令 $\eta=\pi/4$，严格本原有理斜率原子为 $B_i+iA_i$，$0<A_i<B_i$，两原子互异。指定整数绕数 $w$，要求
$$
          c_1 x+c_2 y=(8w+1)\eta,\qquad 0<|c_i|\le M,
$$
$x,y$ 是两原子在 $(0,\eta)$ 内的角。按[标准约定](angle.md)，$d=|8w+1|$。预算可同时给最高分母 $H$ 及两分母二进制位长之和 $B$。关注的成本为
$$
           C=\mu/\ln10=f(x)+f(y),\qquad f(x)=1/\ln\cot x .
$$

## 1. 固定圈数可以要求多大的系数

存在某个有限预算的精确解，当且仅当 **$d=M$ 或 $d<2M-1$**。由此每个固定圈数最小可行系数上限可以直接读出。改变高度和总位数后还有以下结果。

| 参数 | 结论 |
|---|---|
| $d=M$ | [定理 4](pell.md)给逐预算的唯一最优原子对。直接取预算容纳的最后一对 Pell 互补原子。 |
| $d=1,\ M=2$ | [定理 5](pell.md)给另一条逐预算精确解。校正项依次是 $1/7,1/41,1/239,\dots$，选择时同时检查该层两个基原子。 |
| $2d\le M$，以及[定理 1](angle.md)的全部严格边界区间 | 最低成本趋于 $f(d\eta/M)$。只限总位数时，最低值超过极限的量等价于 $(M/\gcd(M,d)+1)/(2B\ln2)$。两个预算并用时的锐式见[定理 2](rational.md)。 |
| $d>M$ 且可行，以及转折点和其余内点区间 | 统一校正目标符号后，最优系数最终为 $M,M-1$。最低值趋于严格内点极小，任何有限预算都不能恰好取到该值。成本差的上下指数由一个明确实数的无理性指数决定，见[定理 3](rational.md)。 |

上述渐近均固定 $M,w$。在零整圈、$M\ge2$ 时，必有
$$
         C_{B,\infty}=f(\eta/M)+\frac{M+1+o(1)}{2B\ln2}.
$$
[定理 6](oscillation.md)进一步给出 $M=2$ 时下一个余项的聚点和分布。令 $a=\log_2(1+\sqrt2)$。随着整数 $B$ 增长，
$$
   \frac23 B^2\ln2\left(C_{B,\infty}-f(\eta/2)-\frac3{2B\ln2}\right)
$$
的实聚点是整个 $[3a/2-2,3a+1/2]$，所以不能以单个常数补上 $B^{-2}$ 阶。

## 2. 与前件的关系和限制

[同轮全高度结果](../winding_asymptotic/README.md)允许自由选择绕数，比较同时限制最高分母与最大系数后的端点和主值。这次固定展开角 $w$，先将所有解参数化为一个有理方向，再区分最低成本由一个角趋零还是两个正角共同给出。[前件的固定支撑渐近](../../../portable_direct/20261118_fair_queue_6b0fba/eleventh/machin.md)及[同轮的次阶估计](../winding_asymptotic/budget.md)允许系数上限随预算变化，不能将本稿的固定参数误差直接移过去。

[原交接](../../../../research_handoffs/GREGORY_MACHIN_1160_DURABLE_HANDOFF_20260909.md)、[R1160A 任务及对象](../../../../research_tasks/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR.md)、[实名发布记录](../../../../research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json)、[R1160C 资源任务](../../../../research_tasks/RS-R1160C-GREGORY-MACHIN-RESOURCE-TRADEOFF.md)用于界定目标。保留 `EM-FREE-B2817C` 的[高斯赋值分解](../../../GREGORY_MACHIN_GAUSSIAN_VALUATION_LATTICE_20260903.md)、[互补 Pell 链和极限成本](../../../GREGORY_MACHIN_RATIONAL_COMPLEMENT_PELL_CHAIN_20260904.md)，以及[前件的展开标号与整数判别](../winding/compression.md)。新增处包括有联合预算的全称选择律、不同系数帽的角度转折、次项和离散预算振荡。不主张经典 Pell 恒等式或连分数方法的首创性。仅研究有理转动证书层，未改变 P000 基底或作原生验收。

边界的锐常数使用固定代数数的 Roth 定理，不给有效启动高度。内点的无理性使用 Gelfond–Schneider 定理和奇素数升幂引理，尚未证明这些内点的无理性指数都是 2。分布公式用无理旋转的等分布，可见 Kuipers 与 Niederreiter, *Uniform Distribution of Sequences*。下一步可研究 $M$ 缓慢增长时的统一误差，或先对 $M=3$ 用二项高斯幂的标号和分母精确判别哪些单侧逼近能覆盖所有有限预算。

## 3. 复算

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI -S check.py | cmp - checked.json
```

[程序](check.py)复用 `../winding/frontier.py` 的整数八分圆例程和定向对数界，原理见[有限证书](../winding/certificate.md)。对 $1\le M\le20,\ |w|\le5$ 的 96 个可行选择，用 (1) 的整数展开标号或 Pell 首对构成证书。最高分母至 256，逐原子从互补和一次校正直接生成 6,615 个互补对和 62 个校正选择，对每个候选自己最紧的联合预算，分别按位长和与分母乘积比较。[记录](checked.json)还核验首 512 层的取整位置，以及 (14) 的 23 个仿射区间合并。合并以 $127/100<a<128/100$ 的有理上下端点同时判序。有限比较不替代各定理的无界证明。
