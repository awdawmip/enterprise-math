# OAI155 最终单砖的精确周期群

对于 2026 年论文构造的有限砖 $F\subset\Gamma=\mathbb Z^2\times C_Q$，每一个平移补集 $\bar A$ 的周期群都平凡。对于由该 $F$ 依原文第 7 节制成的三维单砖，包括任意实数位置、几乎处处铺满的单位立方体增厚，其每一个平移补集 $\mathcal A$ 均满足
$$
\operatorname{Per}(\mathcal A)=mQ\,\mathbb Z e_3.
$$
这里 $Q$ 是原文堆叠后的有限循环因子阶，$m$ 是采用的刚性剩余类代表集的模数。三维铺法恰有一个整线性独立的周期方向，且其竖直最短正周期是 $mQ$。

## 排除投影至平面的非零周期

Greenfeld 与 Tao 的一维周期铺砌定理已经覆盖 $\mathbb Z\times H$，其中 $H$ 是任意有限阿贝尔群。对有限砖组和周期目标，存在铺法即存在周期铺法。现设 $\bar A\oplus F=\Gamma$ 且 $v$ 是 $\bar A$ 的周期。若 $v$ 投影到 $\mathbb Z^2$ 非零，则 $L=\mathbb Zv$ 的自由秩为一，$\Gamma/L$ 同构于 $\mathbb Z\times H$。保留全部挠元，无须 $v$ 是本原向量。砖 $F$ 在商映射下单射：若 $f-f'\in L$ 且 $f\ne f'$，任取 $a\in\bar A$，就有 $a+f=(a+f-f')+f'$ 两种表示。由于 $\bar A$ 是 $L$ 陪集的并，商群上得到一次覆盖。秩一定理给出商群中一个具有有限指数周期子群的新补集，再取逆像，即得到 $\Gamma$ 中同一砖的满秩周期铺法。这与原文第 6 节的循环堆叠推论矛盾。[Greenfeld–Tao 定理 2.1](https://doi.org/10.1007/s00454-022-00426-4) · [OAI155 第 6 节](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/06-stacking.tex)

这一步也有直接的有限状态证明。标明 $\mathbb Z\times H$ 各整数层中参与平移的 $H$ 子集，作为一个取值于 $2^H$ 的字母。若砖的整高跨度为 $R$，每层覆盖约束只检查 $R+1$ 个相邻字母。因此合法铺法在长度 $R$ 窗口的重叠图中给出双无限路。重复图中一个有向圈就产生高度周期至多 $2^{R|H|}$ 的新铺法。$R=0$ 时重复一层即可。同理，任意 $\mathbb Z^3$ 有限单砖一旦有某个补集具备两个独立整数周期，便另有一个满秩周期补集。这是秩一定理的商群推论。

## 排除有限坐标内的全部短周期

上一步仍允许 $\operatorname{Per}(\bar A)$ 是 $C_Q$ 的非零子群。对 OAI155 的实际堆叠，图方程和一块堆叠切片足以排除这种可能。

1. 原文第 3 节的有限循环群为
   $V=C_D\times\prod_i(C_{r_i^2}\times P_i)$。图方程本身是一块砖 $H_0=C_D\times\prod_i(r_i C_{r_i^2}\times P_i)$，位于 $\mathbb Z^2$ 的零层。第 5 节的系统逐一保留这块图砖。$r_i C_{r_i^2}$ 的阶为 $r_i$，故 $|H_0|$ 与 $|V|$ 有完全相同的素因数。[第 3 节的环境群和图方程](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/03-cyclic-encoding.tex) · [第 5 节末的系统定理](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/05-common-solution.tex)
2. 第 6 节选择不整除 $|V|$ 的新素数 $q$，令 $C_Q=V\times C_q$。堆叠砖是所有 $F_\nu\times E_\nu$ 的并，每个非空颜色满足 $E_\nu-E_\nu=C_q$。取图砖对应的那一块，便有
   $$
   F-F\ \supseteq\ \{0\}^2\times(H_0\times C_q).
   $$
   第 7 节为使 $0\in F$ 所作的整体平移不改变差集。[堆叠分割引理及切片公式](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/06-stacking.tex)
3. $H_0\times C_q$ 的阶含 $Q$ 的每个素因子。有限循环群对每个素数 $p\mid Q$ 只有一个阶 $p$ 子群，此子群必包含在 $H_0\times C_q$ 中。因此任何非平凡的扭转周期子群，均会在 $F-F$ 内贡献一个非零的周期。这个周期也属于 $\bar A-\bar A$，与唯一覆盖所要求的 $(\bar A-\bar A)\cap(F-F)=\{0\}$ 矛盾。结合前节，$\operatorname{Per}(\bar A)=\{0\}$。

只给出一个未指定构造的 $\mathbb Z^2\times C_Q$ 无满秩砖时，需要保留短周期的可能：若其补集的挠周期子群阶为 $h\mid Q$，最短竖直提升为 $mQ/h$。本题的图砖切片恰好证明每个补集都有 $h=1$。

## 从商补集提升到每个实平移铺法

取 $\pi(x,y,z)=(x,y,z\bmod Q)$，写 $w=Qe_3$。先前 R4 的等体积打包替换证明给出，凡是由原来的一个完整单砖整体平移得到的铺法，其补集均可写为
$$
\mathcal A=c_0+m B,\qquad B=\pi^{-1}(\bar A),\qquad \bar A\oplus F=\Gamma.
$$
具体是共同中心格上的标记覆盖使 $B+w=B$，原砖保留的组件分组再给出商铺法。由于 $\mathcal A$ 非空，任取一个平移位置，实周期把它送至同一格陪集，故每个周期属于 $m\mathbb Z^3$。对 $u\in\mathbb Z^3$，$mu$ 是周期当且仅当 $\pi(u)\in\operatorname{Per}(\bar A)$。上面的平凡性遂给出所述 $mQ\,\mathbb Z e_3$。这个结论对原砖的整数铺法同样成立，因为其立方体增厚用同一平移集即可铺满实空间。自由选择不同组件或多标记开关量时，只有在真实原砖分组和商铺法同时得到保证时，才可进行这最后一步。[R4 的全铺法对齐及周期群公式，第 2、3 节](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_notes/portable_direct/2026-12-02_r4_oai155_equal_volume_packing_rigidity_0385f57c.md)

**与 2026 年原文的关系。** 已核对论文主文件及七章。原定理说的是无满秩周期铺法；引言特别限定其量词。第 2 节的竖直周期障碍属于 Sudoku 阵列，是另一组坐标。第 7 节的存在性证明明确构造了一个满足 $B+w=B$ 的提升补集，而其网格中心引理假设有满秩周期。论文没有把“每一个实铺法的周期群等于 $mQ\,\mathbb Z e_3$”列为结论。这里将既有的秩一周期性、原论文图砖的差集及 R4 的全铺法对齐结合起来，才得到全称的精确周期群。[原论文主定理](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/paper.tex) · [引言末的范围说明](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/01-introduction.tex) · [第 7 节的构造与网格引理](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/07-three-dimensions.tex)
