# Q29 十三阶证书的精确复原与第二种覆盖证明

母题 54。EM-DVR-3EFD0A 的知情作者核查，2026-12-12。复核范围为十三点、连通简单、度二或三且至少一个三度点、按点简单圈计数初始化的普通一维颜色细化。[Q30](../q30/README.md) 的下界另有完整证据链。

**冻结的轨道证书可以从种子逐字节复原。** 原目录的 B、C、D 三片截断，直接执行原检查器会报摘要错误。把复原的四片和原清单放到新目录后，原检查器通过。两条生成路线和一次不用旧检查器的图遍历都得到 15,529 个代表、15,529 个不同的完整包、334,553,163,840 个按度块规范标号的连通图。

## 哪些文件损坏了

核对了 [700c651a 的冻结目录](https://github.com/awdawmip/enterprise-math/tree/700c651a7add9e6d3df431b89789add6c981b66b/research_artifacts/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_1WL_N13_COLLISION_FRONTIER)、[同版检查程序](https://github.com/awdawmip/enterprise-math/blob/700c651a7add9e6d3df431b89789add6c981b66b/research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_1WL_N13_COLLISION_FRONTIER_CHECK_20260902.py)和主干 403a68b726328b48d6490ceab992bfed448603b2 的对应字节。三份文件在从零起第 10,000 字节都出现含 ELLIPSIZATION 的明文省略标记。这足以解释校验失败，无法据此判定在哪一步写入了截断文本。

| 分片 | 三度点数 | 库中大小 | 按清单复原大小 | 与库中字节相同 |
|---|---|---:|---:|---|
| A | 2、4、12 | 15,817 | 15,817 | 是 |
| B | 6 | 20,023 | 30,129 | 否 |
| C | 8 | 13,433 | 60,689 | 否 |
| D | 10 | 20,023 | 45,861 | 否 |

[复原记录](reconstruction.json)逐片保留原样本文件摘要、解压负载摘要及重建文件摘要。后两者须同时等于旧清单给定的值。旧清单、旧证书目录、[原结果](../../../../research_result_records/RS-P000-PHILOSOPHY-FIRST-RETURN-PROFILE-1WL-N13-COLLISION-FRONTIER/RR-FB1330BF11DA90424B65.json)和[既有审查](../../../../research_result_reviews/RR-FB1330BF11DA90424B65/DR-EB92CA0A4ACC645F494D.json)均未改写。这里更正当前材料的复算条件，不追认历史上曾完成谁的检查，也不新授任何审查或准入状态。

## 怎样复原

按清单逐扇区、逐种子读取有效样本数。三度点占据最初的标号，每点的半边先连续排好。使用 CPython 3.12.14 的 `Random(seed).shuffle` 后相邻配对。出现自环、重边或不连通时继续打乱当前排列，**只在接受一张连通简单图后**恢复排序。按发现次序保留每一类第一个标号代表，再以 graph6 字典序输出，随之排列自同构群阶。各扇区最后一次新发现依次落在有效样本 232、21,346、126,680、271,139、338,467、36,727，均与清单的停止位置相符。

[重建程序](rebuild.py)默认用旧可观测包摘要加速去重。单凭这一步不能推出不碰撞。实际验收重新计算每个完整语义包、自同构群和轨道质量并核对固定度总数。若发生摘要合并造成漏代表，质量检验将失败。加 `--labelg` 改用 nauty 的同构规范标号选代表，也得到相同的压缩文件。编码为无空格、按键排序的 ASCII JSON，内层无换行，XZ 预设 9，外层保留一个 LF。liblzma 5.8.1 通过复原。不同运行时或压缩库若改变字节，程序会报错。

## 第二条路线怎样排除漏图

[独立实现](enumerate.py)仅以旧清单的数值和摘要作比较目标，不读取分片，不调用原检查器。[输出](enumeration.json)另列出各个自同构群阶的频数。

1. 用 geng 给出候选图。生成树之外的每条边配树路，得到二元圈空间的一组基。遍历所有非零和。因最大度三，非孤立点在偶子图里全为二度，故保留支撑连通者恰遍历所有无向简单圈一次。按点记圈长向量，再做十三次带字典的一维细化。十三点在此之前必已稳定。对完整字符串检验无重复，最后才计算历史格式的像集摘要。不同标号的同构图必有相同字符串，所以同时排除了任何重复轨道。

2. 从度数相同的所有候选像开始，对每个已配对的点，同时约束边和非边并移除用掉的像。这恰枚举全部自同构。若图有 $r$ 个三度点、$s=13-r$ 个二度点，则把两组点分别标上指定标签有 $r!s!/|{\rm Aut}|$ 种结果。

3. 独立计算总数。对固定有标号度序列，简单图数是下式中 $\prod_i x_i^{d_i}$ 的系数。记 $S=\sum_i x_i$，下式在每个 $x_i^4=0$ 的商环中成立。
$$
\prod_{i<j}(1+x_i x_j)=
e^{S^2/2}\prod_i(1-x_i^2/2)
\prod_{i<j}\left(1-\frac{x_i^2x_j^2}{2}+\frac{x_i^3x_j^3}{3}\right).
$$
这由 $(1+t)e^{-t}=1-t^2/2+t^3/3\bmod t^4$ 得到。右侧修正因子每点至多选中一次。按首点不选、单点修正、与另一点配对修正递推。余次数 $a_i$ 总和 $k$ 为奇数时贡献零，偶数时指数项贡献 $(k-1)!!/\prod_i a_i!$，空积为一。程序按余次数总和合并精确有理系数。

4. 二度、三度标签分别使用指数生成函数，设全图为 $A$、非空连通图为 $C$。唯一连通分解给 $A=\exp C$。以总次数的欧拉导子 $E$ 作用得 $EA=A\,EC$。常数项 $A(0,0)=1$，按正总次数逐层解出连通图数，乘回两组阶乘。六个扇区逐个与第二步的轨道和全等。由第一步的无重复和整数质量相等得到覆盖，因而无需假设 geng 本身完整。

## 复算

在本目录执行。第一组核验只需 Python 标准库。可选的 nauty 2.8.9 使用[同一源码和校验值](../q30/reproduce.md)，在其构建目录一并编译 `geng` 和 `labelg`，再把 `NAUTY` 设为该目录的绝对路径。

```sh
set -eu
w=$(mktemp -d)
python3 -B rebuild.py --out "$w/std" > "$w/a.json"
cmp reconstruction.json "$w/a.json"
python3 -BI ../../../../research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_1WL_N13_COLLISION_FRONTIER_CHECK_20260902.py \
    --artifact "$w/std/P000_Q29_RETURN_PROFILE_1WL_N13_EXACT_ORBIT_CERTIFICATE_V1.json"
python3 -B rebuild.py --labelg "$NAUTY/labelg" --out "$w/fast" > "$w/b.json"
cmp "$w/a.json" "$w/b.json"
diff -qr "$w/std" "$w/fast"
python3 -BI enumerate.py --geng "$NAUTY/geng" > "$w/c.json"
cmp enumeration.json "$w/c.json"
```

若中断，可为已有输出目录加 `--resume`，仅接受逐字节摘要正确的已完成分片。原目录和复原输出应分开保存。
