# 单素元三次大筛的平衡端点，两个正项和锐常数

母题 `MP-OAI023-CUBIC-GAUSS`，关联[校正平方](../../../../research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者推导与有限核对，未独立审查、未准入。使用经典复数与 Eisenstein 整数，外稿输入保留 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED`。

**结论。** 在下列解析输入下，对任意单素元系数，从平衡端点 $A=B$ 到 $B^{2-\delta}$，平方能量比一般平方自由列的量级再省一个对数。两类输出都有算子范数的幂误差公式及最佳首常数。平方自由行在端点保持原来的谱。全行在端点另有一族不能删掉的正项，来自原变量上的立方倍数。任意复输入不附坐标、扭转均匀性或角度条件。

## 1. 矩阵与展开

沿用[单素元谱稿](https://github.com/awdawmip/enterprise-math/blob/b84680b5f94fed6a43169d9b0305f405d0146ae8/research_notes/portfolio/2026-12-12_r50/cubic_spectrum/README.md)记号。$\mathcal O=\mathbb Z[\omega],\ \omega=e^{2\pi i/3},\ \lambda=1+2\omega=\sqrt{-3},\ Nz=|z|^2$。除明确列出的全格和分歧因子外，取与 3 互素理想的唯一 $1\bmod3$ 主生成元，分裂的共轭标签分开。$\mu$ 为理想 Möbius 函数。$\chi_\pi(v)$ 是模主素元 $\pi$ 同余于 $v^{(N\pi-1)/3}$ 的三次单位根，非互素时为零，分母乘法延拓。主生成元间 $\chi_a(b)=\chi_b(a)$。归一化 Gauss 和满足
$$
 G(b)=\frac1{\sqrt{Nb}}\sum_{x\bmod b}\chi_b(x)e^{2\pi i\operatorname{Tr}(x/b)},
 \qquad |G(b)|=\mu^2(b),\qquad G(ab)=G(a)G(b)\overline{\chi_b(a)} .
$$

固定 $0<\delta<1/2$，取 $B\to\infty$，$B\le A\le B^{2-\delta}$，$R=(AB)^{2/3}$，$L=\log B$。输入 $b$ 支撑在 $B\le N\pi\le2B$ 的全部主素元，内积对第一位置线性。对固定非负非零光滑径向环带权 $W$，置
$$
 F(b)(a)=\sum_\pi b_\pi G(\pi)\overline{\chi_\pi(a)},\qquad
 \|F(b)\|_s^2=\sum_a\mu_s(a)W(a/\sqrt A)|F(b)(a)|^2,\qquad
 \mu_0=1,\quad \mu_*=\mu^2 .
$$
权支撑在避开 0 的紧环带内。置
$$
 \begin{aligned}
 c_*&=\frac{(2\pi)^{2/3}}{3\Gamma(2/3)},\qquad
 d\mathfrak m(z)=\frac2{\sqrt3}\,d\Re z\,d\Im z,\\
 C_W&=\frac{c_*^2}9\int_{\mathbb C}W(z)|z|^{-2/3}\,d\mathfrak m(z),
 & C'_W&=\frac19\int_{\mathbb C}W(z^3)\,d\mathfrak m(z).
 \end{aligned}
$$
$\mathcal T$ 是无立方因子的主生成元集，含 1。$\mathcal E=\{1,-3,-3\omega,-3\omega^2\}$，$\mathcal V=\mathcal E\mathcal T$。两族向量与权为
$$
\begin{aligned}
 b_v(\pi)&=(N\pi/B)^{-1/6}\overline{\chi_\pi(v)},\qquad v=\eta t\in\mathcal V,\\
 h_t(\pi)&=\overline{G(\pi)}\chi_\pi(t),\qquad t\in\mathcal T,\\
 d_0(v)&=(Nv)^{-1/3},\qquad
 d_*(v)=\mathcal D d_0(v)\prod_{\rho\mid t}(1+1/N\rho)^{-1},\qquad
 \mathcal D=\prod_{\rho\nmid3}(1-(N\rho)^{-2}).
\end{aligned}
$$
$\rho$ 遍历主素元。存在 $h,\kappa>0$，使任意 $b$ 一致满足
$$
\boxed{\begin{aligned}
 \|F(b)\|_s^2
     &= \frac{C_W R}B \sum_{\substack{v\in\mathcal V\\Nv\le B^h}}
                d_s(v)|\langle b,b_v\rangle|^2\\
     &\quad+[s=0] C'_W A^{1/3}
              \sum_{\substack{t\in\mathcal T\\Nt\le B^h}}
                    (Nt)^{-1/3}|\langle b,h_t\rangle|^2
           +O_{\delta,W}(R B^{-\kappa}\|b\|_2^2).
\end{aligned}}                                                            \tag{1}
$$
存在 $0<r<h$ 使上式也适用于
$$
  F_{\mathcal U}(b)=F(b)-\sum_{u\in\mathcal U}M_u(b),\qquad
  M_u(b)(a)=c_*\overline{G(au)}(N(au))^{-1/6}
              \sum_\pi b_\pi \chi_\pi(u)(N\pi)^{-1/6}.
$$
$\mathcal U$ 任取 $\{u:\mu^2(u)=1,\ Nu\le B^r\}$ 的子集，允许空集。第一族权换成
$d^{\mathcal U}_s(v)=d_s(v)-[v\in\mathcal U]d_*(v)$，第二族不变，$\kappa$ 可缩小。$u=1$ 即冻结外稿所用的原模型。

## 2. 对数、谱和硬截断

由[小扭转 Bessel 界](../cubic_spectrum/poisson.md)式 (7)，式 (1) 直接给
$$
         \boxed{\displaystyle
           \|F_{\mathcal U}(b)\|_s^2\ll_{\delta,W}
                     \frac{(AB)^{2/3}}{\log B}\|b\|_2^2.}                  \tag{2}
$$
第二族使用 $(B/A)^{1/3}\le1$。$\mathcal U=\varnothing$ 的未校正情形可将 $G(\pi)$ 吸入系数。因而 (2) 也是单素元剩余符号矩阵本身的界。不存在独立于输入范数的加性误差。

令 $I=\int_1^2 x^{-1/3}dx$，$r_A=(B/A)^{1/3}$。对不校正、固定有限个校正、或取全体 $Nu\le B^r$ 的平方自由校正这三类，按对应固定规则定义无限序列。第三类在无限序列上对全部平方自由主生成元减权。合并
$$
  \{C_W I\, d_s^{\mathcal U}(v):v\in\mathcal V\}
     \quad\text{和}\quad
  \{[s=0] C'_W r_A (Nt)^{-1/3}:t\in\mathcal T\}
$$
后删去零值，保留重数，降序记为 $\ell_{s,j}(r_A)$。令 $\sigma_j$ 是用行权平方根乘矩阵行得到的奇异值。有 $\xi>0$ 使
$$
 \boxed{\displaystyle
      \sup_{1\le j\le B^\xi}
             \left|\frac{(\log B)\sigma_j^2}{R\,\ell_{s,j}(r_A)}-1\right|
                            \longrightarrow0.}                             \tag{3}
$$
例如 $A=B$ 且未校正时，平方自由与全行的归一化平方首值分别趋于
$$
             C_W I\mathcal D,\qquad
             \max\{C_W I,C'_W\}.
$$
对于 $W=1_{1\le Nz\le2}$ 硬截断，(2)、(3) 仍成立，且 $C_W I=c_*^2\nu I^2>C'_W=\nu(2^{1/3}-1)$，$\nu=2\pi/(9\sqrt3)$。在平方自由行，只校正 $u=1$ 使首值乘 $(16/125)^{1/3}$，校正全体平方自由小主标签则使首值乘 $9^{-1/3}$，保留三重分歧项。首值次序见[前稿谱计数](../cubic_spectrum/spectrum.md)。

## 3. 证明顺序与证据范围

1. [模 9 的局部计算](ramified.md)将[非平衡合成列的核](https://github.com/awdawmip/enterprise-math/blob/c7f2f43f4d12b92d6c48f944d7a22ca348bb6eb2/research_notes/portfolio/2026-12-12_r50/cubic_dense/kernel.md)细分到九个主类。每类在分歧处只出现一个平方。由此得到把 $\lambda^2$ 扭转的输出换成无分歧输出的关系。
2. [短列测试](levels.md)中，若无立方因子的参数含 $\rho^2$，用 $K_0-K_1+K_2$ 在长行与 $\rho$ 互素时消掉该项。平方自由参数用层 Voronoi 与三次大筛，证明 Type I 对任意层系数的平方和计费。
3. [转置估计](transpose.md)把长端素元上与所有小扭转 Gauss 方向近似正交的输入，送入短端平方自由行，得到固定幂节省。只需测试非平衡合成核中的有限个短端向量。
4. [端点证明](endpoint.md)假设式 (1) 的归一化偏差算子有一个较大的特征值。通过只在一侧插入测试权，得到其特征向量在全部所需方向的定量正交。按原变量的立方倍数把行长度放大到 $B^{1+\eta}$，$\eta>0$ 固定。归一化后这一放大要付 $B^{\eta/3}$。非对角 Poisson 的长导子恰在第 3 步范围，在 $B^{-\eta/3}$ 之外又节省固定幂。因此真正偏差的全部特征值都省固定幂。
5. [校正、谱与硬截断](sharp.md)用平方和版本的层比较、素元 Gram 误差平方和以及极小极大原理，处理校正与两个谱族的合并。证明不需要增长导子上一致的逐项素理想定理。

外稿解析输入均按 [openai/math 冻结版 adc7f12](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections)及[逐文件 blob 表](../cubic_prime/README.md)定位。项目内前提另有 [R50 角度权证明](https://github.com/awdawmip/enterprise-math/blob/45c92a687e0b3e7aa230fde4981f0c12c3e95cef/research_notes/portfolio/2026-12-12_r50/cubic/angle.md)、[混合导子与相位](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/README.md)、本页前述单素元谱和合成核。此证明仍可用带任意小幂的大筛，不依赖同轮一般平方自由列去损失的平衡端点结论。这里给出的端点推导不归于冻结外稿，不主张文献优先权或原生准入。

## 4. 有限核对

[程序](check.py)先核验[环算术代码](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/check.py)的 SHA-256。使用整数与三次、九次单位根关系，见[结果](results.json)。

- 342 个主素元覆盖模 9 的九类，核对 3,078 个补充律值。用小素元的 71,442 对剩余类与频率直接检验 1,890 个模 9 的完整有限 Fourier 变换，含 594 个非互素频率。
- 穷举 $(h,p_1,p_2)\bmod9$ 的 729 组主类。对每组把式 (7) 的 $r\ge2$ 几何尾精确合并。共 39,366 个相位项与 11,664 个外积项按 $s^3=1/3$、$\zeta_9^6=-1-\zeta_9^3$ 化简后一致，其中 $s=3^{-1/3}$。
- 形式合并式 (11) 的 18 项，指数 2 的多项式为零。用实际素元符号并保留 Gauss 乘法相位，逐列对照式 (16) 与后续两次除数展开，共 4,608 个恒等式、8,112 个展开项。232 个零系数由多个非零项相消得到。

有限代数核对没有检验无穷尺度、解析输入或幂误差。复算用 Python 3.10 以上标准库，在本目录运行

```sh
python3 -BI -S check.py | cmp results.json -
```
