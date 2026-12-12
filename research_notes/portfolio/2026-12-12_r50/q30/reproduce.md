# 复算与文件边界

在仓库的 `research_notes/portfolio/2026-12-12_r50/q30` 目录开始。用 Python 3.12.14、GCC/G++ 14.2.0、Linux x86-64 单核复算。所有临时二进制及图流放在仓库外。本目录不收录第三方源码和数百 MB 的图流，按下列源码摘要及参数再生。

## 不用外部图生成器的部分

```sh
set -eu
q30=$(pwd -P)
work=$(mktemp -d)
python3 -B witness.py > "$work/witness.json"
cmp witness.json "$work/witness.json"
python3 -B replay.py --depth
python3 -B kernels.py --max-r 14 > "$work/kernels.json"
cmp kernels.json "$work/kernels.json"
```

[两侧七点构造](collision.md)只需原观察器。`--depth` 检查[仙人掌图](cactus.md)的 36 对定深度见证。`kernels.py` 直接枚举[伪图核及形式长度](kernels.md)，不调用 nauty。`--max-r 12` 可先复算前六个偶数扇区。所有列出的本仓依赖按公共版本 [87fb95d4](https://github.com/awdawmip/enterprise-math/tree/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa) 的文件 SHA-256 固定，入口会拒绝不匹配的指定依赖。

## 十六至十八阶全图域

取得 [nauty 2.8.9](https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz)，按以下步骤生成和校验。`--run` 在临时目录编译 [census.cpp](census.cpp)，调用正权内核生成单位转移表，扫描输入，再用原 Python 观察器和扇区质量代码复核输出。

```sh
cd "$work"
curl -fsSL https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz -o nauty2_8_9.tar.gz
echo 'c97ab42bf48796a86a598bce3e9269047ca2b32c14fc23e07208a244fe52c4ee  nauty2_8_9.tar.gz' | sha256sum -c -
tar -xzf nauty2_8_9.tar.gz
(cd nauty2_8_9 && ./configure && make -j1 geng)
for n in 16 17 18
do
    ./nauty2_8_9/geng -c -d2 -D3 "$n" > "n$n.g6"
    python3 -B "$q30/replay.py" --run "$n" --input "n$n.g6" > "n$n.json"
    cmp "$q30/n$n.json" "n$n.json"
done
```

输入每个图占一行，无头、LF 行尾。下表含各自排除的一个纯圈。

| 阶数 | 行数 | 字节 | SHA-256 |
|---:|---:|---:|---|
| 16 | 848,895 | 18,675,690 | `71070ab20b98f97ba836f2b01660c680fe0a3fb243e42495315f3dca550455c1` |
| 17 | 3,454,642 | 86,366,050 | `ec7ea46b3a0ab33e0c0b9e2d64ae4a470e9c1bd22d45e117379d281d40ba33ae` |
| 18 | 14,542,574 | 407,192,072 | `a3af477df9e0859a680f17ea24e22ab401cc7ffd1408107f2e3bfad85be701d9` |

## 十九阶高扇区

继续在 `$work` 目录操作。生成器使用 [Snarkhunter 2.0b](https://caagt.ugent.be/cubic/) 的三正则图输出和 [lift19.c](lift19.c) 的三个逆构造。每次只生成一个阶数。graph6 字节流的摘要见下。这两种工具仅用于候选生成，最终判定完全由[图流检查](census.md)的不同构判定和固定度轨道质量给出。

```sh
make -C nauty2_8_9 -j1 nautyW1.a
curl -fsSL https://caagt.ugent.be/cubic/snarkhunter-2.0b.zip -o snarkhunter-2.0b.zip
echo 'c5b7911fb5a069df5dbff56037db34ded0baf0fa57d9630919676007fe8b57f2  snarkhunter-2.0b.zip' | sha256sum -c -
python3 -B - <<'PY'
from zipfile import ZipFile
with ZipFile("snarkhunter-2.0b.zip") as z:
    for name in ("snarkhunter.c", "snarkhunter.h"):
        z.extract("snarkhunter-2.0b/" + name)
PY
gcc -O2 -DWORDSIZE=32 -DMAXN=WORDSIZE -Inauty2_8_9 \
    snarkhunter-2.0b/snarkhunter.c nauty2_8_9/nautyW1.a -o snarkhunter
gcc -O3 -DWORDSIZE=32 -DMAXN=WORDSIZE -Inauty2_8_9 \
    "$q30/lift19.c" nauty2_8_9/nautyW1.a -o lift19
./snarkhunter 18 3 s o g > snark18.g6
./snarkhunter 20 3 s o g > snark20.g6
./lift19 snark18.g6 snark20.g6 > n19lift.g6
python3 -B "$q30/replay.py" --run 19 --input n19lift.g6 > n19.json
cmp "$q30/n19.json" n19.json
```

| 来源 | 行数 | SHA-256 |
|---|---:|---|
| 十八阶三正则 | 41,301 | `5ed06a30da5139c6e19b65eac5c84707e24d355e545bc3ab569e9fec60130a28` |
| 二十阶三正则 | 510,489 | `8c29406dd58ffbacf4096d4a6bda7290a7c72c0056804bcd802d72044afbce4e` |
| 十九阶提升流 | 10,625,124 | `aef7f43f3edc86ce950a2682ee6fac89bf375da767c2d80131f5ec7a60110e1c` |

`n19lift.g6` 共 329,378,844 字节。十六个三度点的 9,565,959 项来自删点。十八个三度点的 968,413 和 90,752 项分别来自边细分、双生边的逆替换。只用这条完整流作十九阶证书，生成路线比较时产生的部分图流不进入总数。

## 分段校验

保存完整 C++ 标准输出便于定位差异。以下命令与 `--run` 等价，以十八阶为例。

```sh
python3 -B "$q30/replay.py" --table 18 > table18.txt
g++ -std=c++17 -O3 -DORDER=18 "$q30/census.cpp" -o census18
./census18 n18.g6 table18.txt > out18.txt
python3 -B "$q30/replay.py" --verify 18 --input n18.g6 --log out18.txt > n18.again.json
cmp "$q30/n18.json" n18.again.json
```

`--verify` 只做日志、抽样和质量的后处理核验。独立复现逐图观察需要从图流实际执行扫描。图流顺序若改变，行号、见证选择与日志摘要可能随之改变。SHA-256 只检查字节一致性，所有图同构和颜色相等均由完整有限对象判定。
