# 模 4 平方和的最小仿射包络、显式同余与整数格基

日期：2026-11-30。研究范围：外部辅助代数环 `Z[x]/(x^8+1)`；不作原生 X6 结构提升。本文继续此前模 4 完整覆盖和 12/32 计数证明，把此前由有限枚举支持的 32/64 最小仿射包络提升为闭式代数定理，并提供可直接使用的八维整数列基。

既有来源：

- 模 4 完整覆盖与原精确数据：Enterprise Math commit `4c194125f802c6d5704c94c8b32fb2507a8b3bfd`，`research_notes/portable_direct/2026-11-30_power_round85_intake/mod4_frobenius_note.md`、`mod4_frobenius_result.json`。
- 12/32 闭式计数：commit `30e785e20230722a30847e6377224d5504b30957`，同目录 `mod4_frobenius_closed_count_proof.md`。

## 1. 对象与结论

令

\[
R=\mathbb Z[x]/(x^8+1),\quad R_m=R/mR,
\quad\pi=x-1\in R_4,\quad\varepsilon=x-1\in R_2.
\]

有

\[
R_2=\mathbb F_2[\varepsilon]/(\varepsilon^8),\qquad
\pi^8=2(1+\pi^4),\quad\pi^{16}=0\quad\text{于 }R_4.
\]

固定单位

\[
z=1+z_1\varepsilon+\cdots+z_7\varepsilon^7,\qquad z_i\in\mathbb F_2.
\]

令 \(Q(a)=\widetilde a^2\pmod4\)，并定义

\[
F_z(u)=Q(u)+Q(z/u),\qquad C_4(z)=F_z(R_2^\times).
\]

以 \(c_0=F_z(1)=1+Q(z)\) 为基点，定义

\[
H_z=\langle C_4(z)-c_0\rangle_{\mathrm{add}},\qquad
E_z=c_0+H_z.
\]

**定理。** \(E_z\) 恰好由下节显式线性同余刻画，且

\[
\boxed{|E_z|=32\ (z_1=0),\qquad |E_z|=64\ (z_1=1).}
\]

更具体地，作为加法群，

\[
H_z\cong
\begin{cases}
\mathbb Z/4\mathbb Z\oplus(\mathbb Z/2\mathbb Z)^3,&z_1=0,\\
\mathbb Z/4\mathbb Z\oplus(\mathbb Z/2\mathbb Z)^4,&z_1=1.
\end{cases}
\]

将 \(H_z\) 提升为 \(\mathbb Z^8\) 中的完整逆像格 \(L_z\)，则

\[
\boxed{[\mathbb Z^8:L_z]=2048\ (z_1=0),\qquad1024\ (z_1=1).}
\]

这里 \(z_1=f'(1)\pmod2\) 若 \(z=f(x)\)。全部结论适用于任意该单位 \(z\)，没有系数高度或数值嵌入的假设。

## 2. 最小仿射包络的显式同余

把待筛平方和写成

\[
s=\sum_{j=0}^7s_j\pi^j,\qquad s_j\in\mathbb Z/4\mathbb Z.
\]

下式中的 \(z_i\) 采用 0/1 提升；乘以 2 的括号可先在 \(\mathbb F_2\) 中计算。

### 2.1 当 \(z_1=0\)

\(s\in E_z\) 当且仅当

\[
\begin{aligned}
&s_0\equiv s_2\equiv0\pmod2,\\
&s_1\equiv0\pmod4,\qquad s_3\equiv2z_3\pmod4,\\
&s_6\equiv z_3+(1+z_2)s_4\pmod2,\\
&s_5\equiv2z_5+2(1+z_2+z_3)s_4\pmod4,\\
&s_7\equiv s_2+z_2s_0+2(z_7+z_5+z_3z_4+z_2z_3)\\
&\hspace{33mm}+2(1+z_2+z_3+z_4+z_5)s_4\pmod4.
\end{aligned}
\tag{E0}
\]

可以自由选择 \(s_0/2,s_2/2\in\mathbb F_2\)、\(s_4\in\mathbb Z/4\mathbb Z\) 和 \(s_6\) 的高位，其余系数由同余决定。因此这个仿射集合有 \(2\cdot2\cdot4\cdot2=32\) 个元素。

### 2.2 当 \(z_1=1\)

\(s\in E_z\) 当且仅当

\[
\begin{aligned}
&s_0\equiv s_7\equiv0\pmod2,\\
&s_2\equiv1\pmod2,\qquad s_4\equiv z_2\pmod2,\\
&s_1\equiv2\pmod4,\qquad s_3\equiv2(z_3+z_2)\pmod4,\\
&s_5\equiv s_0+2(1+z_5)+2z_2s_6\pmod4.
\end{aligned}
\tag{E1}
\]

可以自由选择 \(s_0/2\)、\(s_2,s_4\) 的高位、\(s_6\) 的两位和 \(s_7/2\)。因此大小为 \(2^6=64\)。

## 3. 覆盖证明：从乘积与平方和的系数展开推导

写

\[
u=1+\sum_{i=1}^7u_i\varepsilon^i,\quad
v=z/u=1+\sum_{i=1}^7v_i\varepsilon^i,\quad
T_i=u_i+v_i\in\mathbb F_2.
\]

从 \(uv=z\) 和 \(\pi^8=2(1+\pi^4)\) 展开平方，可得：

\[
\begin{aligned}
s_0&=2(1+T_4),\\
s_1&=2z_1,\\
s_2&=(u_1+v_1)+2(T_2+T_5),\\
s_3&=2(z_3+z_1z_2),\\
s_4&=(u_2+v_2)+2(u_1u_3+v_1v_3+T_6),\\
s_5&=2(z_5+z_1T_4+T_2T_3),\\
s_6&\equiv T_3\pmod2,\\
s_7&=2(z_7+z_1T_6+T_2T_5+T_3T_4).
\end{aligned}
\tag{1}
\]

这些等式在模 4 中成立，只有 \(s_6\) 一行仅声明模 2。其中单独出现的 \(u_i+v_i\) 是两个 0/1 整数相加，须保留进位；乘以 2 的括号按模 2 计算。

例如 \(s_5/2=z_5+z_1T_4+T_2T_3\)：将 \(z_5\) 的卷积展开从平方和的交叉项中相消，剩下 \((u_1+v_1)(u_4+v_4)+(u_2+v_2)(u_3+v_3)\)。其余式同样由系数逐项展开得到。

### 3.1 推出 (E0)

当 \(z_1=0\)，有

\[
\begin{aligned}
T_2&=z_2+u_1=:\eta,\\
T_3&=z_3+(z_2+1)u_1=z_3+(z_2+1)\eta=:\theta,\\
T_4&=z_4+u_1(z_3+z_2+1)+u_2(z_2+1+u_1),\\
T_5&=z_5+u_1T_4+u_2\theta+\eta u_3.
\end{aligned}
\tag{2}
\]

其中 \(\eta=s_4\pmod2\)、\(\theta=s_6\pmod2\)。由式 (1)，

\[
r_0:=s_0/2=1+T_4,\quad
r_2:=s_2/2=z_2+T_5,\quad
r_7:=s_7/2=z_7+\eta T_5+\theta T_4.
\tag{3}
\]

同时

\[
s_5/2=z_5+\eta\theta
       =z_5+(1+z_2+z_3)\eta.
\]

最后一条同余可直接由式 (2)–(3) 消元。详细地，记

\[
K_0=z_7+z_5+z_3z_4+z_2z_3,
\quad B=1+z_2+z_3+z_4+z_5.
\]

当 \(\eta=0\) 时 \(u_1=z_2\)，式 (2) 给出

\[
r_7+r_2+z_2r_0=K_0.
\]

当 \(\eta=1\) 时 \(u_1=z_2+1\)，此时

\[
T_4=z_4+(z_2+1)(z_3+1),
\]

从而

\[
r_7+r_2+z_2r_0
=z_7+(z_3+1)(1+z_4+z_2)=K_0+B.
\]

合并为 \(r_7+r_2+z_2r_0=K_0+B\eta\)，乘以 2 即为 (E0) 的最后一式。其余同余已经从式 (1)–(3) 得到。故 \(C_4(z)\subset E_z^{\rm displayed}\)。

### 3.2 推出 (E1)

当 \(z_1=1\)，有

\[
T_2=z_2,\qquad
T_3=z_3+z_2u_1+u_2=:\eta.
\tag{4}
\]

于是 \(s_2\) 为奇数、\(s_4\equiv z_2\pmod2\)。再由式 (1)，

\[
s_5/2=z_5+T_4+z_2\eta
=z_5+1+s_0/2+z_2(s_6\bmod2),
\]

得到 (E1)。至此已证明安全外包和相应 32/64 的大小上界；下面证明该外包确实最小。

## 4. 最小性证明：显式产生全部差方向

令 \(H=\langle C_4(z)-c_0\rangle\)。由上节同余，\(H\bmod2\) 至多一维。参数 \(\eta\) 可以取 0、1，而相应平方和的模 2 值不同，所以恰为一维。

把 \(H\cap 2R_4\) 除以 2，识别为 \(R_2\) 中的 \(\mathbb F_2\)-子空间 \(W\)。有

\[
|H|=2|W|.
\tag{5}
\]

### 4.1 三个通用偶差

对 \(k=4,5,6\)，令 \(t_k=1+\varepsilon^k\)。展开平方可得

\[
Q(t_k)=1+2\ell_k,
\quad
\ell_4=1,\quad
\ell_5=\varepsilon^2+\varepsilon^5+\varepsilon^6,
\quad
\ell_6=\varepsilon^4+\varepsilon^6.
\]

利用 \(Q\) 的乘法性，以及 \((1+2\ell_k)^{-1}=1+2\ell_k\)，有

\[
\boxed{
\frac{F_z(ut_k)-F_z(u)}2
=\ell_k\,(F_z(u)\bmod2)
\quad\text{于 }R_2.
}
\tag{6}
\]

所以式 (6) 的向量都属于 \(W\)。下文的 \(e_j\) 表示系数方向 \(\varepsilon^j\)。

### 4.2 当 \(z_1=0\)，\(\dim W=4\)

取 \(\eta=1\)。此时 \(F_z(u)\bmod2=e_4+\theta e_6\)。式 (6) 的 \(k=4,5\) 分别给出

\[
e_4+\theta e_6,\qquad e_6,
\]

因此 \(W\) 包含 \(e_4,e_6\) 张成的二维空间。

再考虑两个保持模 2 平方和不变的参数变化，故所产生差向量均为偶数：

1. 取 \(\eta=0\)，即 \(u_1=z_2\)，只翻转 \(u_2\)。由式 (2)–(3)，差向量除以 2 后在坐标 \((e_0,e_2)\) 上的投影是 \((1,z_2+z_3)\)。
2. 取 \(\eta=1\)，即 \(u_1=z_2+1\)，只翻转 \(u_3\)。相同投影为 \((0,1)\)。

这两个投影线性独立，又与 \(e_4,e_6\) 的空间独立。因此 \(\dim W\ge4\)。上节显示的包络只有 32 个元素，结合式 (5)，必有 \(\dim W=4\)、\(|H|=32\)，故 (E0) 就是最小仿射包络。

### 4.3 当 \(z_1=1\)，\(\dim W=5\)

此时

\[
F_z(u)\bmod2=e_2+z_2e_4+\eta e_6.
\]

由式 (6)，\(W\) 包含三个线性独立向量

\[
e_2+z_2e_4+\eta e_6,\quad
e_4+z_2e_6+e_7,\quad e_6.
\tag{7}
\]

为了再产生两个方向，对固定模 2 类的平方和点定义高位

\[
r_0=s_0/2,\quad r_2=(s_2-1)/2,\quad
r_4=(s_4-z_2)/2,\quad r_7=s_7/2,
\quad L=r_7+r_4+z_2r_2.
\]

对偶差除以 2 后的向量，线性函数 \(r_0,L\) 均消去式 (7) 的三个方向。

乘积卷积给出

\[
T_4=z_4+u_1(z_3+z_2)+u_1u_2+u_2(z_2+1)+u_3,
\]

再由式 (1) 代入可化为

\[
L=z_7+z_2+u_2(z_2+1)+u_3+\eta(r_0+u_1).
\tag{8}
\]

保持 \(u_1,u_2\) 不变而翻转 \(u_3\)，会保持 \(\eta\) 不变，且使

\[
(\Delta r_0,\Delta L)=(1,1+\eta).
\]

分别在 \(\eta=0\)、\(\eta=1\) 的点进行该变化，得到投影 \((1,1)\)、\((1,0)\)，线性独立。这两个偶差又独立于式 (7)，故 \(\dim W\ge5\)。由上界 64 和式 (5)，\(\dim W=5\)、\(|H|=64\)，(E1) 恰为最小仿射包络。

上述证明只使用恒等式及显式参数变化，不依赖对全部单位的枚举。

### 4.4 加法群结构

两个情形中 \(H\bmod2\) 都恰为一维，所以 \(H\) 中的四阶循环因子恰有一个。结合 \(|H|=2^5\) 或 \(2^6\)，得到第 1 节给出的加法群分解。

## 5. 可直接使用的八维整数列基

在 \(\pi\) 系数的整数坐标中，令 \(e_j\) 为第 \(j\) 个标准单位向量，\(j=0,\ldots,7\)。下列八个向量按顺序作为矩阵的**列**。

当 \(z_1=0\)，令

\[
A=1+z_2+z_3,\quad B=1+z_2+z_3+z_4+z_5,
\quad q=1+z_2
\]

先在 \(\mathbb F_2\) 中计算，再取 0/1 提升。可取

\[
\boxed{
\begin{aligned}
B_\pi=[
&2e_0+2z_2e_7,\;4e_1,\;2e_2+2e_7,\;4e_3,\\
&e_4+2Ae_5+qe_6+2Be_7,\;4e_5,\;2e_6,\;4e_7].
\end{aligned}}
\tag{B0}
\]

当 \(z_1=1\)，可取

\[
\boxed{
B_\pi=[2e_0+2e_5,\;4e_1,\;2e_2,\;4e_3,
        \;2e_4,\;4e_5,\;e_6+2z_2e_5,\;2e_7].
}
\tag{B1}
\]

将 (E0)/(E1) 的常数项相减，所得齐次同余可以逐坐标解出这些八个整数参数，故这些列生成整个逆像格，不仅生成它的一个子格。其行列式绝对值分别为 \(2^{11}=2048\)、\(2^{10}=1024\)。

现有 POWER 使用 \(1,x,\ldots,x^7\) 系数。令

\[
T_{ji}=\begin{cases}(-1)^{i-j}\binom ij,&j\le i,\\0,&j>i.\end{cases}
\]

则 \(T\) 是整数幺模矩阵，表达 \((x-1)^i\) 的系数，所需列基为

\[
B_x=T B_\pi.
\]

任选 \(c_0=F_z(1)\) 的整数系数提升，就有

\[
\boxed{
s\bmod4\in E_z\iff s\in c_0+B_x\mathbb Z^8.
}
\]

可对 \(B_x\) 作整数列 HNF 以匹配既有枚举器接口；HNF 改变基而不改变格。参考代码明确使用列约定，并提供 `hnf_columns()`。

## 6. 搜索覆盖与精确叶节点筛选

已有完整覆盖定理说明：对任意固定 \(Z\in R_4^\times\)，约化为 \(z\)，全部单位对 \(UV=Z\) 的平方和恰为 \(C_4(z)\)。本文给出

\[
C_4(z)\subset E_z=c_0+H_z.
\]

因此整数真解的平方和必在 \(c_0+B_x\mathbb Z^8\) 中。沿这个仿射格搜索不会因为这一步同余筛选漏掉真解。在叶节点再检查精确集合 \(C_4(z)\)，保留 12 或 32 个余类。

最小外包仍严格大于精确集合：分别是 \(32>12\)、\(64>32\)。参考接口将 `affine_contains` 与 `exact_contains` 分开，调用者可以据各自语义使用。搜索几何盒的完备覆盖、预算截断和后续整环验证仍由各自步骤承担。

## 7. 参考实现与已执行验证

`mod4_square_sum_filter.py` 使用精确整数运算：

- 输入八个 \(x\) 基整数系数，读取乘积模 2，并检查其单位条件。
- 构造 `offset`、`basis_columns` 和精确余类集合。
- `affine_contains` 使用本文显式同余，`exact_contains` 使用精确余类集合。
- 核心依赖 Python 标准库；可选 `hnf_columns()` 使用现有 SymPy 整数 HNF。

调用形式：

```python
from mod4_square_sum_filter import build_square_sum_filter

filt = build_square_sum_filter(Z_coefficients)
offset = filt.offset
basis_columns = filt.basis_columns
# 在几何枚举中生成 offset + basis_columns * k。
# 对每个候选平方和 S，执行精确叶筛：
keep = filt.exact_contains(S_coefficients)
```

验证脚本 `verify_mod4_hull.py` 已成功执行，结果见 `mod4_hull_verification.json`：

复算时将既有 `mod4_frobenius_result.json` 放在脚本同目录，或显式指定：

```sh
python verify_mod4_hull.py --prior-data /path/to/mod4_frobenius_result.json
```

| 验证对象 | 已完成范围 |
|---|---:|
| 乘积单位类 | 全部 128 个 |
| 新精确集合与此前保存数据逐项对照 | 2,816 个余类 |
| 显式格产生的仿射余类与成员接口 | 6,144 个余类 |
| 列基与 HNF 的双向整数变换、行列式 | 全部 128 个格 |
| 本文构造的 4/5 个独立偶差与奇差 | 全部 128 个单位类 |
| 仿射外包严格包含精确集合、符号闭合、整数提升、非单位拒绝 | 全部适用检查通过 |

旧独立余类数据的 SHA256 为 `e13e42b1fe681b7abaf7ec94f38a902bf78a42ca5f0e0d4c4cfb455c72749a0a`。验证复用该已保存数据，并检验新接口与新显式基；原枚举文件未改写。数学定理依赖第 3–4 节的恒等式与构造性秩证明，而不是从这些有限实现检查中外推。

当前材料是证明与参考接口，尚未写入 POWER 主求解器，也未据此给出运行时间加速值。原模 2 条件的模 4 提升共 512 类，新最小仿射外包的密度缩减为 16 或 8 倍，精确叶筛再使用其内 12/32 类；实际时间收益需要接入后测量。
