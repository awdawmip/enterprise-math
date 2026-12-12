# 素数融合的无前提通道判别与正整数对唯一恢复

母题 58　`OBJ-PRIME-FUSION-MACHINE-CHECKED-THEOREM-PACKAGE`。2026-12-13（北京时间），`EM-DVR-3EFD0A` 的 PORTABLE 知情作者稿和隔离 Lean 复算，待独立核验。这里讨论 T7/T8 的整数算术，使用冻结稿的固定高斯、艾森斯坦投影。没有修改已登记的定理、原包、PR 或正式审查记录。

## 1　从一个自然数恢复带次序的正整数对

对任意 $a,b\in\mathbb Z$，令
$$
 N=a^2+b^2,\quad C=a^2-ab+b^2,\qquad H=NC.
$$
三者均非负。记 $\mathcal S(h)$ 为 $h$ 等于两个**不同**自然素数的积。这里的“域”指已经给定加法及乘法的环满足 `IsField`。

**无前提判别。** 下列条件在整个整数平面上等价。

1. $\mathcal S(H)$。
2. $N,C$ 都是素数。
3. 两个固定商环 $\mathrm{ZMod}(N),\mathrm{ZMod}(C)$ 都是域，且 $N\ne C$。

任一条件还推出 $(a,b)=1$，从而原包的有序 CRT 给出
$$
 \mathrm{ZMod}(H)\ \simeq\ \mathrm{ZMod}(N)\times\mathrm{ZMod}(C)
$$
以及两个指定商环的域结构。这一步保留通道位置。单有无序的两域乘积不提供几何上的通道标签。

**恢复判据。** 已知 $\mathcal S(h)$ 时，记两素因子为 $n>c$。则存在 $a>b>0$ 满足 $H(a,b)=h$ 当且仅当
$$
           3n-2c=U^2,\qquad 2c-n=V^2\qquad (U,V\in\mathbb Z).
$$
此时解唯一。对不预设 $\mathcal S(h)$ 的输入，[Edges.lean](Edges.lean) 中的 `gate_iff_unique` 把左边定义成**存在**上述因子分解和平方根，右边是 $\mathcal S(h)$ 且存在唯一的严格有序解。只要求存在唯一的严格有序解会丢失素性条件。例如 $(a,b)=(4,2)$ 给 $H=20\cdot12=240$。

取两个非负平方根时，恢复公式为 $a=(U+V)/2,\ b=(U-V)/2$。例如 $h=91$ 给 $n=13,c=7$，有 $U=5,V=1$，故整数对为 $(3,2)$。这里的唯一性针对整数对。模 $91$ 的定向根有四个，融合多项式的全体根有八个。

在上面的 $240$ 例中，正解给 $C<N\le2C$，故 $N$ 是 $(\sqrt{240},\sqrt{480}]$ 内的约数，只能是 $16,20$。前者 $3N-2C=18$ 失败，后者两平方根为 $6,2$，故确实只有这一个严格有序解。这一反例是对逻辑范围的手算检查。

## 2　边界与证明

* 对所有自然数 $n$，`field_iff_prime` 证明 `IsField (ZMod n) ↔ n.Prime`。$n=0$ 的环是整数环，$2$ 没有逆元。$n=1$ 的环只有一个元素。余下情况使用冻结稿的有限整域特征论证。
* $(a-b)^2\ge0$ 及 $(a+b)^2\ge0$ 给 $N\le2C,\ C\le2N$。若 $H$ 为两异素数之积，则 $H\ge4$，而任一通道至多为 $1$ 时有 $H\le2$。又 $N=C$ 会使两异素数之积是平方。形式证明从 $p\mid N^2$ 得 $N=pk$，由 $N^2=pq$ 得 $kN=q$，迫使 $N=q$ 从而 $p=q$。满足这三个边界后可用冻结稿的 `dualPrime_iff_squarefreeSemiprime_mul`。
* 反向如 $N$ 为素数，则 $N=C$ 不可能。否则 $ab=0$，$N$ 是整数平方。于是双素自动给异素及 $\mathcal S(H)$，并由 $\gcd(N,C)=\gcd(a,b)^2$ 推出本原性。以上分别见 `dual_iff_semiprime`、`fields_iff_semiprime`、`primitive_of_semiprime` 和 `product_of_semiprime`。
* 正整数对满足 $N-C=ab>0$，所以 $N,C$ 的标签按大小唯一确定。两个对角恒等式给 $(a+b)^2=3N-2C$ 和 $(a-b)^2=2C-N$。严格有序时两个根都正，取根后坐标唯一。反向从整数根取绝对值，两平方和为 $2n$ 保证同奇偶，平方差 $4(n-c)>0$ 保证两个坐标为正。冻结稿给出正解。若两坐标相等则 $C$ 为平方，和 $c$ 的素性矛盾。必要时交换坐标。这就是 `unique_strict` 和 `gate_iff_unique` 所用的存在与唯一性论证。

## 3　原稿与核验边界

* 来源为 [EM-PFF2-711F6F 的冻结稿](https://github.com/awdawmip/enterprise-math/tree/72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3/EnterpriseMath/PrimeFusion)和[返回说明](https://github.com/awdawmip/enterprise-math/blob/72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3/research_returns/PRIME_FUSION_F2_LEAN_RECONSTRUCTION_DUAL_PRIME_FORMALIZATION_RETURN_20260903.md)。[治理任务](../../../../research_tasks/DRIVER_PRIME_FUSION_F2_REVISION_REVIEW_INTEGRATION_20260909.md)所指 `RR-80665B86477BADFB81AD` 与 [原构建所测提交](https://github.com/awdawmip/enterprise-math/commit/a413be9df26c0b2093c2048fa8e50ce27db1fdf1) 在这九个模块和总入口上没有差异。本文附加的两个文件不参与冻结稿的历史构建。
* [源文件摘要](sources.sha256)锁定九个模块、总入口、工具链和两个 Lake 文件。Lean 4.33.0-rc2，提交 `d8b18978322de05a8f3dba51ef03cf5461676c17`。mathlib 提交 `87adeaebd370a3b6a41ac4f044fddd4bf81803ad`，其余依赖见冻结的 `lake-manifest.json`。
* 本次两个隔离版本都把 `Channels.lean` 首行 `import Mathlib` 替换为[二十个具体导入](imports.txt)，在新临时目录先后编译九个模块、总入口和两份附稿。每次启用 `-DwarningAsError=true`。所给两份输出只证明这种精简导入下的复算结果，不能据此声称全库原样构建或合并检查通过。
* [第一份输出](selected.json)保留所有原证明。总入口列出的 21 项声明只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。额外查模 91 的三条原声明，每条另依赖各自的 `native_decide` 生成公理。[Direct.lean](Direct.lean) 另起三个定理直接用 `decide +kernel` 复算相同集合及不等性，三条都没有该额外依赖。
* [第二份输出](kernel.json)把临时副本 `MixedLocus.lean` 内三处 `native_decide` 都换为 `decide +kernel`，提高这三处的计算额度，再从头复算。两份结果都列出 34 项，即原总入口 21 项、三项原算例、三项直接复算和 `Edges.lean` 七项。差异恰为三项原算例的额外依赖。第二份中 33 项各用上述三项，另一项 `mixed_sixth_eq_two_rootIdempotent_sub_one` 仅用 `propext` 和 `Quot.sound`。这里只对明确列名的声明统计。

## 4　重新运行

使用含冻结提交对象的 Git 仓库。在本目录执行。若本地尚无该对象，可先执行 `git fetch origin 72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3`。下面的 `lake exe cache get` 需要可用的 mathlib 缓存服务。也可在相同工具链下从源码构建依赖，保留原有锁文件。两次执行 [replay.py](replay.py) 本身只读取本地源和依赖。

```bash
set -euo pipefail
D="$PWD"
R="$(git rev-parse --show-toplevel)"
F=72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3
W="$(mktemp -d)"
git -C "$R" archive "$F" EnterpriseMath/PrimeFusion EnterpriseMath/PrimeFusion.lean \
    lean-toolchain lakefile.toml lake-manifest.json | tar -x -C "$W"
cd "$W"
sha256sum -c "$D/sources.sha256"
lake exe cache get
lake env python3 -BI -S "$D/replay.py" "$W" | cmp - "$D/selected.json"
lake env python3 -BI -S "$D/replay.py" "$W" --kernel | cmp - "$D/kernel.json"
```

若自行准备依赖，须让 `lean` 在 `PATH` 上可用，并将 `LEAN_PATH` 指向完整的匹配依赖目录。核对程序在临时目录编译本包，要求全部列名命中，拒绝许可集之外的依赖，并检查第一份中三条原算例各有相应的额外公理。已构建完整 Mathlib 时可另加 `--all-mathlib` 核对保留首行的版本，其输出的 `mathlib` 字段相应改变。本文没有替代题目所要求的独立审查或执行合并。
