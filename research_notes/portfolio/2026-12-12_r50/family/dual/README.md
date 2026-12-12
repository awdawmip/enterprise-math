# Family129 放开双出后的两个上界

项目线 `EM-DVR-3EFD0A`。知情作者的数学材料及内部复算，未作正式登记或独立审查。词固定为 aab，公开具名出口仅有一个，位置在右侧。所有动作两两可辨，探针按完整 R37 原包计。记 $f$ 为最小固定面板大小，$d$ 为最优自适应最坏深度。双出项是在两个隐藏格出发都右出的同一个隐藏动作，按动作数计。

- **任意多项双出。** [十七态解析证明](seventeen.md) 表明若 $s=17$ 且 $d\le2$，则 $f\le16$。结合 [R47 的左侧上界和统一展平界](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_notes/portfolio/2026-12-05_r47/family/upper/README.md)，单个公开具名出口的 $(f,d)=(s,2)$ 容量至多 16。作为历史参照，下界 11 由 [R48 的公开右出口表](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_notes/portfolio/2026-12-05_r48/family/README.md) 给出。此处的上界证明不判定 12 至 16 态的可达性。
- **至多一项双出且出口在右侧。** 本页的[有限归约](reduction.md)和证书排除恰一项双出时超过十一态的 $(s,2)$。无双出时，见[十三态证明](../analytic/README.md)、[十二态十一未决块](../eleven/README.md)和[十二态十二未决块](../eleven/full/README.md)。与 R48 无双出的十一态表合用，至多一项的容量恰好是 **11**。恰有一项时，本页只给出上界。十七态解析证明独立于以下有限证书。

## 恰一项双出的复核账目

令 $k$ 为未决首答块数。归约中的 C、R、Q 分别指特殊状态的两个公开格都出界、在位置 1 先到内部隐藏格而特殊状态不是 $q$、特殊状态就是 $q$。表内每格给出状态重命名后通过第 3 节分配条件的行列数，以及第 4 节解析筛选后需要布尔证书的行列数。

| $(s,k)$ | C | R | Q |
|---|---:|---:|---:|
| (13,12) | 13,668 → 20 | 21,288 → 79 | 22,140 → 447 |
| (12,12) | 504 → 18 | 1,116 → 114 | 1,116 → 132 |
| (12,11) | 27,380 → 353 | 49,066 → 924 | 52,118 → 4,530 |

[orbits.py](orbits.py) 枚举的 188,396 份分配由 [crosscheck.py](crosscheck.py) 换一个顺序重建。后者逐块确定人数和基准数，再逐个基准填原地列。记第 $g$ 块基准数和原地数为 $h_g,a_g$。枚举中
$$
 a_4+a_6-h_8-h_9,\quad a_5+a_7-h_{10}-h_{11}
$$
各非负，和恰为 C 型指示数，因为这两组原地动作只来自相应的 $D$ 基准和可能的 C 型特殊基准。两套程序逐份比较得到的分配集合，结果见 [crosscheck.json](crosscheck.json)。摘要对每份分配的 $H$ 列后接 $A$ 列，每项用一个字节，逐份按字节序排序后拼接取 SHA-256。两种枚举共用数学归约。

[screen.py](screen.py) 由来源块排除 151,696 份，由物理集合排除 17,120 份。另由共问的一对、三块共问、涉及两个基准的三块共问、不相交的两对分别排除 10,491、1,890、18、564 份。余下 6,617 份由 [dual_formula.py](dual_formula.py) 编码并全部推出矛盾。总计 623,332,465 个公式子句，132 条追加环条件和 792,627 个证明子句。有 2,100 份只需初始单位传播。详见 [certificate.json](certificate.json)。

## 从公式重建和重放

[分段摘要](numeric_segments.json)给出九个分支按原顺序分成的 28 段明文的准确字节数、行数和 SHA-256。仓库以可复算的源码与摘要保存证据。生成原始记录需要 Python 3、`python-sat==1.9.dev27` 的 Glucose4 和本轮 [eleven](../eleven/README.md) 中的公共组件。采用 C++17 编译器运行逐步复核。请在本目录执行，第一次指定一个尚不存在的输出目录。

```sh
python3 -B rebuild.py traces | diff -u certificate.json -
python3 -B rebuild.py traces --verify-only | diff -u certificate.json -
python3 -B crosscheck.py | diff -u crosscheck.json -
python3 -B seventeen.py | diff -u seventeen.json -
```

[rebuild.py](rebuild.py) 为每个分支调用一次 [prove_dual.py](prove_dual.py)，得到九份以分支号命名的 `.jsonl`。每行是 `[序号,H,A,cuts,proof]`，原始文本的数字和数组之外只用固定的环条件名 `"cycle"`。序号从 0 起，含先被解析筛掉的分配。紧凑 JSON 用 ASCII 和单个 LF，按原顺序拼接。全部明文共 54,924,039 字节，按段核对格式和字节，再按分支复算整表摘要、原公式及证明。已有明文时，第二行只需标准库和 C++17，无需安装 SAT 求解器。后两行只需标准库。

[check_dual.py](check_dual.py) 先运行 [RUP 控制样例](../eleven/check.py) 和 [R48 无双出正例](../eleven/control.py)，后者只检查公用部分。继而逐份重建两列及各份必要条件。每份保留的分配必须恰有一次匹配。追加条件用 [cnf.py](../eleven/cnf.py) 和 [dual_formula.py](dual_formula.py) 重建。[rup.cc](../eleven/rup.cc) 对每个证明子句临时加入它的全部反文字并要求单位传播导致冲突，撤销临时假设后才加入该子句。末尾要求无临时假设的冲突。

单个分支也可以直接生成并核验，或用 `--stdin` 从明文重放。下例只检查 20 份证明。换用求解器版本或环境时证明字节可能改变，严格的摘要比对会失败。此时可以用后两种方式重新判断逐步推出矛盾是否成立，不能将新字节当作原记录。

```sh
python3 -B check_dual.py 13-12-C
python3 -B check_dual.py 13-12-C --stdin < traces/13-12-C.jsonl
python3 -B prove_dual.py 13-12-C | python3 -B check_dual.py 13-12-C --stdin
```

纯数学论证与有限归约的主要复核点分别是十七态证明中各次共问的有效性，以及真实表在特殊状态两处都能公开出界或先经过隐藏格时是否仍满足所用的每一条必要条件。RUP 只验证重建后的布尔矛盾。
