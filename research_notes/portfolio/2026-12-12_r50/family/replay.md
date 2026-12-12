# 一条公开出口的九组证明复算

词为 aab，按完整 R37 原包识别隐藏动作。记 $s$ 为状态数，$f$ 为恢复全部动作所需的最少固定问数，$d$ 为自适应方案的最小最坏问数。所问容量是实现 $f=s,d=2$ 的最大 $s$。同一公开出口可以有多条入边。

[十三态右出口表](extension/thirteen/README.md)给出下界。结合 [R47](../../2026-12-05_r47/family/upper/README.md)、[十六态](sixteen/README.md)、[十五态左出口](fifteen/README.md)和[十四态左出口](fourteen/left/README.md)，**左出口容量至多为 13**。这里没有给出左出口十三态的达界表。右侧若有十五态达界表，每个成功首问都必须留下十四个未决块。下表只记录这九组证明的覆盖范围。[唯一成功首问的反例](fifteen/tight/README.md)说明，限制最短固定面板必须包含首问会漏解。

| 模型 | 分支数 | RUP 子句数 | 涵盖的断言 |
|---|---:|---:|---|
| [extension](extension/README.md) | 2 | 158,178 | 两处都不出界的动作仅两项的右侧子类 |
| [extension/extra](extension/extra/README.md) | 2 | 50,066 | 该组仅一个未决块及相邻边界 |
| [sixteen](sixteen/README.md) | 3 | 887,895 | 十六态左、右侧 |
| [fifteen](fifteen/README.md) | 2 | 224,188 | 十五态左侧 |
| [fifteen/right](fifteen/right/README.md) | 2 | 494,649 | 十五态右侧有十五个未决块的成功首问 |
| [anchors](anchors/README.md) | 21 | 338,865 | 互斥自然动作对及一种替换 |
| [single](single/README.md) | 16 | 982,337 | 至少 $s-1$ 对为不同名字的自然动作对 |
| [fourteen/left](fourteen/left/README.md) | 2 | 424,937 | 十四态左侧，包含首问以外的合问方案 |
| [triad](triad/README.md) | 7 | 47,220 | 三个动作补两问的指定证明形式 |
| 合计 | 57 | 3,608,335 | 每个分支各自对应一份公式及一份证明 |

## 一次生成和二次复算

在本目录使用 Python 3、`python-sat==1.9.dev27` 的 Glucose4 和 C++17 编译器，保持断言开启。给出一个有充足空间的空目录。九组均用同一[入口](replay.py)，证明可很大。生成环节已复算一次。若已有同版证明，可以只装复核所需的工具并执行第二行。

```sh
python3 -B replay.py all --save /tmp/family129-nine
python3 -B replay.py all --read /tmp/family129-nine
```

- 每个模型挂在单独子目录，证书从模型自身的 `certificate.json` 读取，十五态左侧用 `left.json`。程序同时比较分支、证明 SHA-256 和完整输出字节。已有单组平铺目录可用 `python3 -B replay.py triad --flat --read /tmp/triad-proofs`。
- `--hash` 仅核文件摘要。模型之间存在同名分支，如 `extension` 与 `extension/extra` 下的 `13-13`。拿错文件的反向测试应在重建公式前报错。摘要只能标明用的是哪一份证明。
- 上表已用各模型自己的生成器和复核程序逐组检验。逻辑链还有一步需要读者单独检查，即每个真实反例都必须满足所列公式。各行的数学归约、正向测试和达界表见所链各稿。复算归属为 EM-DVR-3EFD0A 作者组，待独立审查。
