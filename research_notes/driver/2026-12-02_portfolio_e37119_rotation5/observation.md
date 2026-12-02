# 未标记的三分靶与未校准的内部相位：联合读出所需的最少标记

2026-12-02。为比较两个现有观察接口而构造独立的乘积实验。两条原任务的物理与基础准入条件仍由各自原件定义。

## 同一观察下究竟有哪些答案

在已有三分算术切片中，给出完整的模 5 周期字，但额外待查询的靶 h∈{0,1,2,3,4} 没有标出。五个靶的最长非命中段依次为 K(5,h)=(5,9,5,7,9)，故共有三个可能答案。这里要求特定靶的值；若问题只要全靶最大值，答案始终是 9。同步传感器解码当前壳层的余数是另一项观察任务。[三分原表](https://github.com/awdawmip/enterprise-math/blob/eac090c760ece344b7319be6cca097b997a3be4b/research_notes/portable_direct/2026-12-02_r2_trisector_residue_fibre_gap_7a61bb1a.md#L25-L39) · [本轮同步解码](trisector.md)

在 W59A 的已知 Dirichlet 观察器候选取 M=3、d=0、m=1。两个内部顶点间的两个定向跳率均为 c>0。只提供每行归一化后的方向比例以及按同一尺度归一化后的谱，故它们对所有正有理 c 相同；若另有校准的绝对往返跳率乘积，则读数为 c²。该模型不提供产生 c=1 的原生定律。[W59A 原模型与尺度族](https://github.com/awdawmip/enterprise-math/blob/9f0185074f311a732ab2eac4f4ab396446b497ae/research_notes/portable_direct/W59A_ONHOUR_BRC_DIRICHLET_GAUGE_20261201_e56cb7c7.md#L21-L38)

将两个实验独立组合，粗观察对 h 与 c 都不变。要求精确恢复 K(5,h)，且输出的速率 ĉ 在容许因子 τ≥1 内，即 c/τ≤ĉ≤τc。附加标记是一次无误读的有限符号，编码可任意依赖输入，解码只能使用粗观察和这个符号。以下计算其信息需求，并不预设原生系统能发出该标记。

## 最少标记数

对给定的有限非空候选速率集 C，令 n_τ(C) 为将 C 盖住所需的最少乘法区间数，每个区间的最大端点与最小端点之比至多 τ²。则联合读出所需标记数恰为 **3 n_τ(C)**。

不同 K 值不能共享标记。对同一 K，同一标记的可能速率集合有共同可接受的 ĉ 当且仅当 max(c)/min(c)≤τ²，这是由所有区间 [c/τ,τc] 有公共交点直接得到的。每个 K 均可搭配全部 c，所以下界为三个覆盖数之和。给每个 K 和覆盖区间分配一个标记，再在公共区间内选一个 ĉ，即达到下界。n_τ 可按升序贪心精确求：取当前最小未覆盖速率 a，一次覆盖所有 c≤τ²a，再继续。任何包含 a 的可用区间都不能覆盖更大的速率，故此步不损失最优性。

例如 C={1,4,16,64}。精确读出需 12 种标记；τ=2 时只需 6 种，各容量类的两个速率代表取 2、32。允许所有正有理 c 且不限制范围时，任一固定有限 τ 都需要无限多标记。若已知靶的容量类并能读出校准的绝对往返乘积，二者的精确标记可构造；若只保留方向比例，一端口的刻度并不从三分算术自动出现。

```python
from fractions import Fraction
from itertools import combinations

capacity = (5, 9, 5, 7, 9)
rates = (1, 4, 16, 64)
def cover_count(tau):
    candidates = [(a, a*tau*tau) for a in rates]
    for size in range(1, len(rates)+1):
        for chosen in combinations(candidates, size):
            if all(any(lo <= c <= hi for lo,hi in chosen) for c in rates):
                return size
assert len(set(capacity)) * cover_count(Fraction(1)) == 12
assert len(set(capacity)) * cover_count(Fraction(2)) == 6
assert all(any(Fraction(c,2) <= rep <= 2*c for rep in (2,32)) for c in rates)
```

两条线因此共用一个可计算的观测充分性判据。真实耦合若禁止某些 (h,c) 组合，必须用实际允许的观察纤维重算；这里没有把两套实验认定为同一个原生载体。
