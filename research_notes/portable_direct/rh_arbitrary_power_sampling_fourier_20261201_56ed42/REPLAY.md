# 本轮依赖、固定输入与复算

日期：2026-12-01。作者上下文：`EM-DIRECT-56ED42`。

本包有两个实际计算入口：普通素数原固定核 G 的对数中点重聚合，以及第13轮固定无限平滑核 F 的有限 Fourier 求值。数学证明分别见 `arbitrary_power/ARBITRARY_POWER_SAMPLING.md`、`fourier/FINITE_FOURIER_REALIZATION.md` 和 `fourier/FINITE_PRECISION_REVIEW.md`。`curvature/UNIFORM_PRIME_RETURN.md` 是另一份解析证明，没有新增大型数值生成入口。

已完成的计算范围是：原核的12个保留窗口，以及 Fourier 的 k=1,2,3,4。另已完成使用默认固定摘录、显式指定 k=1 的 Fourier 小样本复算。一般大 k 的实现尚未验证，有限证书不承担无界算术命题。

## 1. 运行环境与真实默认参数

原核重聚合仅用 Python 标准库：整数、`fractions.Fraction`、JSON 和哈希。Fourier 使用 `mpmath.iv` 向外区间算术；现存证书记载 mpmath 1.3.0、65位十进制工作精度，本轮 Python 为3.12.14。

两个入口的 `--help` 均已实际调用，以下默认值另由脚本 parser 逐项核对：

| 入口 | 参数 | 实际默认值 |
|---|---|---|
| `arbitrary_power/reaggregate_log_midpoints.py` | `--source-certificate` | 不指定；只读固定摘录 |
| 同上 | `--input` | 脚本所在目录的 `fixed_input_excerpt.json` |
| 同上 | `--output` | 脚本所在目录的 `certificate.json` |
| `fourier/certify_fourier_smoothing.py` | `--source-certificate` | 脚本所在目录的 `fixed_input_excerpt.json` |
| 同上 | `--max-k` | **4** |
| 同上 | `--dps` | **65** |
| 同上 | `--output` | 脚本所在目录的 `fourier_certificate.json` |

“默认摘录 k=1 小样本复算”指使用默认输入文件并显式传入 `--max-k 1`。它不是无参运行；无参运行的上限确实是4。以下命令从本研究包根目录执行，并明确把输出写到另一个目录，保留包中已有证书。

```bash
mkdir -p /tmp/em20261201-replay
python arbitrary_power/reaggregate_log_midpoints.py --help
python fourier/certify_fourier_smoothing.py --help
```

## 2. 原核对数中点：准确重聚合

```bash
python arbitrary_power/reaggregate_log_midpoints.py \
  --output /tmp/em20261201-replay/arbitrary_power_certificate.json
```

固定 epsilon=1/16，X=2^k，m=2^ceil(k/16)。理想中心为

\[
y_j=X\,2^{(2j+1)/(2m)},\qquad 0\le j<m.
\]

舍入到第11轮旧网格 h=2^floor(k/2) 的最近整数节点；相等时取左点。选点只比较整数幂

\[
(2n+h)^{2m}\quad\text{与}\quad(2X)^{2m}2^{2j+1}.
\]

程序复核每个选择的左右中点幂见证，从已保存的完整 G 区间记录计算

\[
A_{k,\pm}^2=\frac1m\sum_j\frac{G(n_j)_\pm^2}{n_j}.
\]

精确端点使用 Fraction，并另给80位向外整数端点。重复点按出现次数保留；本批实际没有重复中心。

已完成结果：k=1,...,12，24次观察、24个不同中心，每窗2点，所有原 G 区间下端严格为正，12窗负平方预算全部准确为0。m会随k增长，本批每窗2点不代表无限范围只有2点。

第一次执行已经对实际原证书核验 SHA-256、旧 `rows[k].nodes` 成员关系以及完整 G 记录相等。随后只用固定摘录复跑，输出证书逐字节相同。可用下式比较本次复算结果：

```bash
cmp arbitrary_power/certificate.json \
  /tmp/em20261201-replay/arbitrary_power_certificate.json
```

若另行备有第11轮完整原证书，可再核对摘录来源；这条命令仍不执行旧生成器：

```bash
python arbitrary_power/reaggregate_log_midpoints.py \
  --source-certificate /path/to/r11_prime_trapezoid_certificate.json \
  --output /tmp/em20261201-replay/arbitrary_power_from_original.json
```

本入口新增素数筛、对数求值、G 求值、旧生成器执行和浮点选点决定均为0。新预算使用权1/m和分母n_j，不能把它与前轮帽权预算的数值直接比较来声称证书改善。

## 3. Fourier：先做固定摘录 k=1 小样本复算

```bash
python fourier/certify_fourier_smoothing.py \
  --max-k 1 \
  --output /tmp/em20261201-replay/fourier_excerpt_smoke.json
```

主线程已实际完成这项复算，并读回 `verification/fourier_excerpt_smoke.json`。记录为 PASS：1个窗口、3个新 F 观察区间、8个旧 F_J 区间包含检查，所有新 F 区间下端均严格为正。证书记载耗时2.158秒；这是该次执行记录，不是性能保证。

其输入是本包 `fourier/fixed_input_excerpt.json`，包含309个不同整数的素性标签和28个旧 F_J 区间，源于第13轮完整原证书。主线程已执行逐项解析器检查；本说明整理时也再次读取固定原证书，确认：

- 309个标签等于原 `source_pulses` 去重后的全部标签，重复标签没有冲突，范围准确为2,...,310。
- 28个完整 `F_J` 区间对象与原样本逐项相等；J=1,2,3,4，x=1,2,4,8,16,32,64。摘录只省去了不使用的外层样本元数据。

这项成员与相等检查没有执行生成器，也没有重新计算旧 F_J。旧输入的309个标签和28个区间不是本轮新生成的观察数量。

## 4. Fourier：已有完整 k≤4 证书及可选复算

本包 `fourier/fourier_certificate.json` 已完成并为 PASS。复算命令为：

```bash
python fourier/certify_fourier_smoothing.py \
  --max-k 4 --dps 65 \
  --output /tmp/em20261201-replay/fourier_full.json
```

此处的“完整”仅指固定的k=1,...,4这批输入；不是一般大k验证。已保存的参数与范围如下：

| k | X | q=k+2 | M=64q² | J | 完整整数源包 |
|---:|---:|---:|---:|---:|---|
| 1 | 2 | 3 | 576 | 3 | [2,22] |
| 2 | 4 | 4 | 1024 | 4 | [4,44] |
| 3 | 8 | 5 | 1600 | 5 | [8,88] |
| 4 | 16 | 6 | 2304 | 6 | [16,176] |

每窗观察 x∈{X,3X/2,2X}，合计12个新观察区间，全部严格为正。程序另在首末两窗、J=1,...,4及x∈{X,2X}，执行16个旧 F_J 区间包含检查，全部通过。摘录虽保留28个旧区间，这次完整证书实际用其中16个作交叉检查。

完整记录的计数为304次源项出现、554928次源矩更新、56448次系数 sinc 因子、12个新观察。源项出现按各窗分别计数，重叠整数会再次出现；它不是“不同素性标签”计数。记录耗时46.127秒。新增素数筛、盒子集项和无限尾 Gauss 参数均为0。

Fourier入口会重新计算新方案需要的有限区间对数和三角函数。它重用的是素性标签及旧区间；“未重新筛素数”不表示没有新增数值计算。无限尾和 Fourier 尾由证明中的显式费用支付，证书再核验所用参数的不等式和浮点区间宽度。

Fourier证书带有 `elapsed_seconds`，因此复算不应要求文件逐字节相同。保持相同脚本、输入和运行库后，可去掉该墙钟字段比较其余内容：

```bash
python - <<'PY'
from pathlib import Path
import json
old = json.loads(Path('fourier/fourier_certificate.json').read_text())
new = json.loads(Path('/tmp/em20261201-replay/fourier_full.json').read_text())
old.pop('elapsed_seconds')
new.pop('elapsed_seconds')
assert old == new
print('PASS: all certificate content except elapsed_seconds agrees')
PY
```

固定摘录的标签最高到310。k=5需要源包[32,352]，已超出标签覆盖；提高 `--max-k` 不会自动补源，程序会在缺少标签时停止。一般大k需要另行取得完整源标签并验证实现，不能由本批有限计算代替。

## 5. 固定科学来源与哈希

完整 commit:path 和文件指纹见 `DEPENDENCIES.json`。本批沿用三个不可变科学前驱：

| 前驱 | 不可变提交 | 本批实际角色 |
|---|---|---|
| 第11轮 | `26e4da82e916de0191dc55181ff70de1b92e7fdf` | 原固定核G、Mellin留数、Lipschitz、RH下平方根界与严格正余量，以及旧G区间 |
| 第12轮 | `11b17f47212ecdbc90b65e8951e4f15ff5c897d8` | 已发表的同核四分之一次方网格、单侧谱指数及异常计数基线 |
| 第13轮 | `ec2e0c96394c64da59b11fcbb7f622711ab4aed4` | 同一个固定平滑核F、支撑和Wallis值、RH判据、既有尾均值/方差支付、有限盒原值 |

两份实际算术输入的不可变路径为：

```text
26e4da82e916de0191dc55181ff70de1b92e7fdf:
research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/prime_trapezoid/prime_trapezoid_certificate.json

ec2e0c96394c64da59b11fcbb7f622711ab4aed4:
research_notes/portable_direct/rh_positive_smoothing_polylog_observations_20261130_e7559a/finite_smoothing/finite_smoothing_certificate.json
```

| 原证书 | 实际字节数 | SHA-256 | Git blob |
|---|---:|---|---|
| R11 G | 794927 | `9bed9ef6da3cbd533bfca52b1141735a7cbcb4814b37a84245131e86d681de00` | `16308188384b6d45fa6bdd2428104514d743a762` |
| R13 F_J | 1962839 | `87d38c90799138bc35758b635d7e3c0e69452e7f956ce7881a2a8d7edb0ab5cd` | `8c23bf1d95edb973c81fde89f93f60b176607ca3` |

本包原核固定摘录的SHA-256为 `de5671c62d2bc168de0c5f2d5cb10c8a29348bc4caae2f6bce4c331f6811d00f`；Fourier固定摘录为 `3236c0937ede5b4fab61caa9b5aadc7a87aee6cf58c141e9aece37ad5d96b1f6`。

已完成原核证书的SHA-256为 `7b30e76a2ac87e87a024ab2d81b585d7198a236dc9379b06d6e68c140a49183c`；完整Fourier证书为 `aa4399d92bf08c404a6beccaf53265f05d3bad60b74e70cd0ff54b6091c2e932`；Fourier k=1小样本证书为 `859fdd559036270cbbef8b08b6d405c98b983662c44b1eeaa065a9698732ffc7`。

本轮另引用的公开数学输入是：Brent–Platt–Trudgian 的无条件按重数零点计数，以及 Montgomery–Vaughan 的实参数区间素数上界。准确论文、公式位置与本轮原文核验记录由 `DEPENDENCIES.json` 和相应证明文件给出。第12轮的有限高度RH验证及其大区间正性计算没有在这两个新入口中重跑或重新使用；其外部输入仍属于原前驱的相应命题。

## 6. 计算与证明的界线

原核入口验证新的离散观察选择和准确重聚合；Fourier入口验证固定有限参数下的另一种取得表达式、误差费用与旧区间包含关系。两个入口均不执行旧证书生成器。

Fourier源扫描仍为O(X)，总算术不能以观察点数代替。第13轮已存在的平滑对象及尾均值/方差思想不作为本轮新结果；本轮实现增量是明确有限 Fourier 分离和相应误差、精度与成本支付。

本批是作者证明与作者有限核验，不构成独立Review或formal Result。实际普通素数源在无界窗口上的最终符号或单侧预算估计仍是尚未证明的算术目标。
