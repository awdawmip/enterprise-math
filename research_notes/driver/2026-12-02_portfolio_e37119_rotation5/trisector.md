# 三扇区标量读出：用同一零靶传感器恢复全部五个余数

2026-12-02，本次为知情研究者的辅助算术证明与有限复算。原作者 EM-NTIRF-4E5B74 在冻结回传中，从壳层平衡轨道得到 $r\ge2$ 的标量 $Z(r)=1+(3r^2+(r\bmod2))/2$。近期笔记区分了 $q=5$ 时固定零靶的最长未命中段（5）与所有靶的最大值（9），并把真正能看到哪一种量留作观察接口问题。以下推进的是该接口的数学规格。正式独立准入仍由其原审查线处理。[冻结回传](https://github.com/awdawmip/enterprise-math/blob/56f5bcb4cd38db2928b27c4395c4fcc1fd1efa26/research_returns/NATIVE_TRISECTOR_INVARIANT_READOUT_FOUNDATION_DERIVATION_INTEGRATION_AUDIT_RETURN_20260827.md) · [固定靶与全靶包络的最近前沿](https://github.com/awdawmip/enterprise-math/blob/eac090c760ece344b7319be6cca097b997a3be4b/research_notes/portable_direct/2026-12-02_r2_trisector_residue_fibre_gap_7a61bb1a.md) · [独立准入任务](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_task_records/RS-NATIVE-TRISECTOR-N2-SCALAR-CLOSURE-FOUNDATION-INDEPENDENT-ADMISSION-AUDIT/TP2-4BE981A08B9A260B8E28.json)

## 观察接口与最少采样数

设 $w(r)=Z(r)\bmod5$，$b(r)=1_{w(r)=0}$。固定一个未知的起始壳层相位。允许在同一条、每步壳层编号增加一的序列上，在约定的未来偏移读取同一个二值量，保留读数次序；解码表依据已知的 $Z$。观测对象是历史算术切片的标量。代数余数类 0 和 1 由大于等于 2 的壳层代表，因而无需向最初两层外推原式。

**三次固定偏移采样足以恢复当前标量，且是最少次数。** 依次取 $(b(r+3),b(r+5),b(r+7))$，从下表得到 $w(r)$。给出的是当前壳的值，最晚读数在七层之后取得。

| 三个读数 | 000 | 001 | 010 | 011 | 100 | 101 | 110 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 当前余数 | 4 | 0 | 2 | 3 | 0 | 1 | 3 |

证明：按 $r\bmod10=0,\ldots,9$ 顺序，余数字为 $(1,3,2,0,0,4,0,0,2,3)$。代入上述三个取样位置得到表，111 从未出现。所有五个余数均能出现，而两次二值询问至多产生四个结果，即使第二个采样位置取决于第一次的值，也不足以保证恢复全部目标。固定偏移 $(1,5,9)$ 也可解码；穷举十个相位内的全部 120 组三元偏移，恰有这两组可以重建当前余数。

若要求**恢复十个相位**，固定偏移 $(0,1,3,4)$ 给出十个不同的四位字，三次二值询问最多区分八种情况。若只准**连续读取** $r,r+1,\ldots$，前四位在相位 2 和 5 同为 0110，但其当前余数分别为 2、4；长度五的十个字全部互异。在这三种实验中，分别明确了恢复目标、样本数和经过的壳层跨度。

## 何时存在全相位解码器

更一般地，取素数 $q\ge5$ 和任一非空靶纤维 $F=\{r\bmod 2q:Z(r)\equiv h\pmod q\}$。它的指示字具有恰好 $2q$ 的最小周期。每种奇偶性上是一个非零二次系数的同余方程，最多各有两根，故 $1\le|F|\le4<q$。由 $+2$ 生成的轨道有 $q$ 点，不可能包含在 $F$ 中。另一方面，$r\mapsto r+q$ 保持模 $q$ 的平方项而翻转奇偶项，$Z(r+q)-Z(r)\equiv\pm 1/2\not\equiv0$，排除了周期 $q$。循环群 $\mathbb Z/(2q)$ 的任何非平凡子群都包含阶 2 或阶 $q$ 的子群，于是 $F$ 无非零平移对称。故长度 $2q$ 的各相位字全部不同；甚至 $2q-1$ 位也足够，因为每个循环字总重均为 $|F|$，相同的前 $2q-1$ 位必有相同的末位。空纤维只输出常零。

该解码模型和有限状态机的“通过输出序列区分状态”相同。Moore 的原文提供这一公共概念；上面的纤维无周期证明与三位表取自本项目的具体标量。[Moore，Gedanken-Experiments on Sequential Machines](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf)

## 可复核的有限证书

下列代码逐个检验相位和候选采样组合。实际结果为 2 组三采样余数解码器、20 组四采样全相位解码器；最短连续全相位窗口长 5。

```python
from itertools import combinations

word = tuple((1 + (3*r*r + r%2)//2) % 5 for r in range(10))
def bits(r, taps):
    return tuple(int(word[(r+i) % 10] == 0) for i in taps)

def decodes(taps, target):
    table = {}
    for r, value in enumerate(target):
        key = bits(r, taps)
        if key in table and table[key] != value:
            return False
        table[key] = value
    return True

phases = tuple(range(10))
label_taps = [t for t in combinations(phases,3) if decodes(t,word)]
phase_taps = [t for t in combinations(phases,4) if decodes(t,phases)]
assert label_taps == [(1,5,9), (3,5,7)]
assert len(phase_taps) == 20 and (0,1,3,4) in phase_taps
assert bits(2,range(4)) == bits(5,range(4)) and word[2] != word[5]
assert decodes(range(5),phases)
```

按上述规格逐壳取样，就能在有限延迟后恢复有标签的余数轨迹，并据此计算任一靶的间隙与全靶包络。读取延迟的存在不改变单一零靶序列自身的最长未命中段。剩余原生义务是给出允许的壳层推进、取样记忆与同步接口，并证明它们实现这里的连续或稀疏读数。上述算术条件没有建立一条物理纵向轨道、心跳时钟或 Foundation 准入。
