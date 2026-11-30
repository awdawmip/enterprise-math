# POWER 模 4 平方和覆盖：12/32 类与导数二分的闭式计数证明

日期：2026-11-30。

本笔记独立补充此前 `mod4_frobenius_note.md` 与 `mod4_frobenius_result.json`，不修改原有限枚举证据。原材料已由主会话保存到 Source commit `4c194125f802c6d5704c94c8b32fb2507a8b3bfd` 的 `research_notes/portable_direct/2026-11-30_power_round85_intake/`。

以下证明完整解释模 4 平方和集合的 12/32 类计数及导数二分，不依赖重新枚举 16,384 个单位对。此前 32/64 仿射加法包络的分类仍以原精确有限计算为证据，本笔记不把它也升级为闭式证明。

## 1. 定理

令

\[
R=\mathbb Z[x]/(x^8+1),\qquad R_2=R/2R,\qquad R_4=R/4R.
\]

对 \(a\in R_2\)，定义

\[
Q(a)=A^2\in R_4,
\]

其中 \(A\) 是 \(a\) 的任意提升。因为

\[
(A+2B)^2-A^2=4AB+4B^2=0\quad\text{于 }R_4,
\]

此定义与提升无关。它保持乘法，且对单位有 \(Q(a^{-1})=Q(a)^{-1}\)。

对任意单位 \(z\in R_2^\times\)，令

\[
F_z(u)=Q(u)+Q(zu^{-1}),\qquad
C_4(z)=F_z(R_2^\times).
\]

若 \(z=f(x)\)，则

\[
\boxed{
|C_4(z)|=
\begin{cases}
12,&f'(1)=0\text{ 于 }\mathbb F_2,\\
32,&f'(1)=1\text{ 于 }\mathbb F_2.
\end{cases}}
\]

更精确地：

- \(f'(1)=1\) 时，\(F_z\) 的每个非空纤维均有 4 个元素，共 32 个纤维。
- \(f'(1)=0\) 时，有 8 个大小为 8 的纤维，以及 4 个大小为 16 的纤维，共 12 个纤维。

## 2. 两个局部链环及估值约定

令 \(\varepsilon=x-1\) 于 \(R_2\)。由于特征为 2，

\[
R_2\simeq\mathbb F_2[\varepsilon]/(\varepsilon^8).
\]

定义截断估值

\[
\nu_\varepsilon(a)=
\begin{cases}
\min\{j:a_j\ne0\},&
a=\sum_{j=0}^7a_j\varepsilon^j\ne0,\\
8,&a=0.
\end{cases}
\]

单位具有形式

\[
u=1+u_1\varepsilon+\cdots+u_7\varepsilon^7,
\]

所以单位群有 \(2^7=128\) 个元素。

在 \(R_4\) 中令 \(\pi=x-1\)。将 \(x=1+\pi\) 代入 \(x^8+1=0\)，模 4 得

\[
0=(1+\pi)^8+1
=\pi^8+2\pi^4+2.
\]

因此

\[
\pi^8=2(1+\pi^4),\qquad \pi^{16}=0.
\]

\(1+\pi^4\) 是单位，故 \(2\) 等于 \(\pi^8\) 乘以一个单位。

**链环说明。** \(R_4\) 是以 \(1,\pi,\ldots,\pi^7\) 为基的自由 \(\mathbb Z/4\mathbb Z\)-模。任一非零元素都可写成“\(\pi^r\) 乘以单位”的形式，其中指数 \(0\le r\le15\) 唯一，单位因子不要求唯一：

- 若标准展开中存在奇系数，取最低的奇系数位置 \(r<8\)。比它更低的偶系数项，利用 \(2=\pi^8(1+\pi^4)^{-1}\)，都具有大于 \(r\) 的 \(\pi\) 次数。因此提取 \(\pi^r\) 后剩余常数为奇数，是单位。
- 若所有系数均为偶数而元素不为零，先提出 \(2\)，再用上一种情形，得到 \(r=8+s\)，其中 \(0\le s\le7\)。

此外，\(\pi^r\ne0\) 对 \(0\le r<16\) 成立；对 \(8\le r<16\)，可由 \(\pi^r=2\pi^{r-8}(1+\pi^4)\) 及上述自由基直接看出。因此 \(R_4\) 是长度 16、剩余域 \(\mathbb F_2\) 的局部链环，极大理想由 \(\pi\) 生成。

定义

\[
\nu_\pi(A)=r\quad\text{若 }A=\pi^r\cdot\text{单位},\qquad
\nu_\pi(0)=16.
\]

特别地，

\[
\nu_\pi(2)=8,\qquad
\nu_\pi(AB)=\min(16,\nu_\pi(A)+\nu_\pi(B)).
\]

不同估值的两项相加，其估值等于较小者。

## 3. 平方提升映射把差的估值加倍

**引理 1。** 对任意 \(b,c\in R_2\)，

\[
\boxed{\nu_\pi(Q(b)-Q(c))=2\nu_\varepsilon(b-c).}
\]

这里右端在 \(b=c\) 时取 \(2\cdot8=16\)，与左端的零元素约定一致。

**证明。** 若 \(b=c\)，由提升无关性得 \(Q(b)=Q(c)\)。否则取 \(b,c\) 的任意提升 \(B,C\)，记

\[
r=\nu_\varepsilon(b-c)<8.
\]

约化 \(R_4\to R_2\) 将 \(\pi\) 映到 \(\varepsilon\)，而其核 \(2R_4\) 的非零元素估值至少为 8。因此任意这些提升均满足

\[
\nu_\pi(B-C)=r.
\]

又因为 \(B+C=(B-C)+2C\)，且 \(\nu_\pi(2C)\ge8>r\)，故

\[
\nu_\pi(B+C)=r.
\]

从而

\[
Q(b)-Q(c)=(B-C)(B+C)
\]

的估值恰为 \(2r<16\)。证毕。

该引理还说明 \(Q:R_2\to R_4\) 是单射。尤其，普通模 2 平方会合并的单位信息，在这个模 4 平方提升中仍有区别。

## 4. 平方和的碰撞恰好等价于一个线性核

固定单位 \(z,u\in R_2^\times\)，令

\[
w=z/u^2,\qquad a=w-1.
\]

任意另一个单位都唯一写成 \(ut\)，其中 \(t\in R_2^\times\)。由 \(Q\) 的乘法性，

\[
\begin{aligned}
F_z(ut)-F_z(u)
&=Q(u)(Q(t)-1)
 +Q(z/u)(Q(t)^{-1}-1)\\
&=\frac{Q(u)}{Q(t)}
  (Q(t)-1)(Q(t)-Q(w)).
\end{aligned}
\]

前面的系数是单位。利用引理 1 与 \(R_4\) 的长度 16 估值，

\[
\begin{aligned}
F_z(ut)=F_z(u)
&\iff
2\nu_\varepsilon(t-1)
+2\nu_\varepsilon(t-w)\ge16\\
&\iff (t-1)(t-w)=0\quad\text{于 }R_2.
\end{aligned}
\]

写 \(t=1+\delta\)。单位 \(t\) 与 \(\delta\in\varepsilon R_2\) 一一对应，且特征 2 下 \(t-w=\delta+a\)。于是

\[
\boxed{
F_z(ut)=F_z(u)
\iff
\delta(\delta+a)=0\quad\text{于 }R_2.
}
\]

特别地，每个纤维的大小等于

\[
K_a=\ker\bigl(
\varepsilon R_2\longrightarrow R_2,\quad
\delta\longmapsto\delta^2+a\delta
\bigr)
\]

的大小。该映射在 \(\mathbb F_2\) 上线性；这给出了纤维为何成幂次大小的直接原因。

## 5. 核大小只取 4、8、16

**引理 2。** 设 \(a\in\varepsilon R_2\)，并记

\[
s=\nu_\varepsilon(a)\in\{1,\ldots,8\}.
\]

则

\[
|K_a|=
\begin{cases}
4,&s=1,\\
8,&s=2,\\
16,&s\ge3.
\end{cases}
\]

**证明。** 当 \(1\le s<4\) 时，乘积条件

\[
\nu_\varepsilon(\delta)
+\nu_\varepsilon(\delta+a)\ge8
\]

恰好等价于

\[
\delta\in\varepsilon^{8-s}R_2
\quad\text{或}\quad
\delta\in a+\varepsilon^{8-s}R_2.
\]

确切地说，若 \(\nu_\varepsilon(\delta)<s\)，乘积估值为 \(2\nu_\varepsilon(\delta)<8\)，不可能成立；若其大于 \(s\)，则需要 \(\nu_\varepsilon(\delta)\ge8-s\)；若其等于 \(s\)，则需要 \(\nu_\varepsilon(\delta+a)\ge8-s\)。

两个余类因 \(s<8-s\) 而不交，每个含 \(2^s\) 个元素，所以

\[
|K_a|=2^{s+1}\qquad(1\le s<4).
\]

当 \(s\ge4\) 时，任何 \(\delta\in\varepsilon^4R_2\) 都满足乘积条件；若 \(\nu_\varepsilon(\delta)<4\)，则 \(\nu_\varepsilon(\delta+a)=\nu_\varepsilon(\delta)\)，乘积估值小于 8。因此

\[
K_a=\varepsilon^4R_2,\qquad |K_a|=16.
\]

这也包括 \(a=0\)、\(s=8\) 的情形。证毕。

## 6. 导数二分与闭式计数

将固定单位 \(z\) 写为

\[
z=1+z_1\varepsilon+z_2\varepsilon^2+\cdots+z_7\varepsilon^7.
\]

若 \(z=f(x)\)，则

\[
z_1=f'(1).
\]

这个导数值在 \(R_2\) 上良定：模多项式 \((x+1)^8\) 及其导数在 \(x=1\) 处均为零。

任意单位

\[
u=1+u_1\varepsilon+\cdots+u_7\varepsilon^7
\]

在特征 2 下满足

\[
u^2=1+u_1\varepsilon^2+u_2\varepsilon^4+u_3\varepsilon^6.
\]

于是对 \(a=z/u^2-1\)，其前两个系数为

\[
a_1=z_1,\qquad a_2=z_2+u_1.
\]

### 情形 A：\(f'(1)=z_1=1\)

对所有 128 个 \(u\)，均有 \(\nu_\varepsilon(a)=1\)。由引理 2，每个纤维都有 4 个元素，故

\[
|C_4(z)|=\frac{128}{4}=32.
\]

### 情形 B：\(f'(1)=z_1=0\)

七个系数 \(u_1,\ldots,u_7\) 可独立选择。因此：

- 恰有 64 个 \(u\) 满足 \(u_1\ne z_2\)，此时 \(a_2=1\)、\(\nu_\varepsilon(a)=2\)，其所在纤维大小为 8。
- 另有 64 个 \(u\) 满足 \(u_1=z_2\)，此时 \(\nu_\varepsilon(a)\ge3\)，其所在纤维大小为 16。

一个映射的像大小等于对所有定义域点求所在纤维大小倒数之和；每个纤维在该求和中恰贡献 1。因此

\[
|C_4(z)|
=\frac{64}{8}+\frac{64}{16}
=8+4
=12.
\]

这同时证明有 8 个大小为 8 的纤维和 4 个大小为 16 的纤维。定理得证。

最后，所有单位 \(z\) 的 \(\varepsilon\) 系数 \(z_1,\ldots,z_7\) 同样独立，所以导数为 0 和为 1 的单位 \(z\) 各有 64 个。由此得到全部 128 个单位的闭式分类：

| \(f'(1)\) | 单位 \(z\) 数 | 平方和纤维结构 | \(|C_4(z)|\) |
|---|---:|---|---:|
| 0 | 64 | 8 个纤维大小为 8；4 个纤维大小为 16 | 12 |
| 1 | 64 | 32 个纤维大小为 4 | 32 |

## 7. 与现有结果的关系

此前的提升无关性与双向覆盖定理已经保证 \(C_4(z)\) 精确描述固定 \(Z\bmod4\) 下所有单位因子对的平方和。本文进一步给出了像大小的闭式原因：

1. \(R_4\) 中的平方差将 \(R_2\) 中的差估值加倍；
2. 固定乘积的平方和碰撞化为 \(\delta^2+a\delta=0\) 的核；
3. \(z\) 的一次 \(\varepsilon\) 系数决定核是统一大小 4，还是大小 8 与 16 各覆盖 64 个定义域点。

证明对所有单位 \(z\) 成立，无系数高度限制，无随机条件，也不依赖复嵌入数值近似。它仍只是本模 4 同余覆盖的结果，不单独证明完整整数因子恢复、几何切片完备性或运行时间收益。

当前 POWER 比较基线仍为 Round 85 提交 `2937bc216e6ade1645d9581d783b8b1e51587604`；[R82 的模 2 指数 128 子格函数](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py) 尚不是本文的模 4 覆盖构造。
