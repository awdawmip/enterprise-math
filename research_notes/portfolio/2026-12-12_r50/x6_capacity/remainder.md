# 固定长度与指定组成的幂次余项

本节加强[正字计数定理](positive.md)，直接在切片内计数。设 $\sigma\ge1$ 为最高非零李层的普通次数，$D$ 为分次体积指数。对[主稿](README.md)的完整 $d$ 阶、$d\ge2$，有 $\sigma=\lfloor d/2\rfloor$，因为有两个以上权二的自由字母。对[普通 $k$-deck](decks.md)，$q\ge2$ 时 $\sigma=k$。本节得到
$$
 \begin{aligned}
   A_d(N)&= D|K_d|N^{D-1}+O_d(N^{D-1-1/\sigma}),\\
   D_{q,k}(n)&= C_{q,k} n^{D-1}+O_{q,k}(n^{D-1-1/k}),\\
   D_{q,k}(\mathbf m)&= |K_\square|\,h^q \prod_i m_i^{h-1}
                              +O_{q,k}(n^{D-q-1/k}),\qquad n=\sum_i m_i .
 \end{aligned}                                                         \tag{1}
$$
各行 $D$ 取各自模型的指数。最后一行的**绝对误差对所有组成一致**，允许某类字母只出现有限次或缺席。$k=1$ 时 $0^0$ 取一，指定组成只有一个值。对二元三阶，总长度余项因而为 $O(n^{26/3})$。对[稀疏值数](sparse.md)也可逐列套用，奇阶 $2s+1$、$s\ge1$ 的相对余项为 $O_s(N^{-1/s})$，偶阶 $2s+2$ 为 $O_s(N^{-1/(s+1)})$。

## 1　按预算分组

沿用正字计数定理的 $g_i,X_i,\Gamma,\mathfrak g$。设有线性满射 $\ell:V_1\to\mathbf R^p$，使每个 $X_i$ 映成某一个标准基向量，称为该字母的组。将 $\ell$ 通过对数的第一层延伸成群同态。总长度对应 $p=1$。普通固定组成对应 $p=q$，每个字母一组。以下记
$$
   F(\mathbf u)=\overline{\left\{\prod_a\exp(t_a X_{i_a}):
        t_a\ge0,\ \sum_a t_a\ell(X_{i_a})=\mathbf u\right\}},\quad \mathbf u\ge0.
$$
这些是各组时长**恰好**用完的可达集。它们紧，满足 $F(\mathbf u)F(\mathbf v)\subset F(\mathbf u+\mathbf v)$ 及 $\delta_t F(\mathbf u)=F(t\mathbf u)$。对整数 $\mathbf m\ge0$，记 $a(\mathbf m)$ 为各组用字母恰 $\mathbf m$ 次的不同正字乘积数。

由 $\ell(\Gamma)=\mathbf Z^p$，第一层格子可先取映到标准基的提升，再补上核的整基。其余层取[正字计数定理第 2 节](positive.md)的基。这样 $G$ 的归一化体积正好分解为 $d\mathbf u$ 与 $\ell=\mathbf u$ 的切片体积，记后者为 $\nu$。在这些指数坐标中，两侧平移的三角形式也保证切片间平移保体积。切片在 $\delta_t$ 下放大 $t^{D-p}$。在核内取 $[0,1)$ 各坐标的指数胞腔 $B_0$，对任一整数 $\mathbf m$，$\ell=\mathbf m$ 的切片由 $\gamma B_0$ 无交覆盖，$\gamma$ 遍历 $\ell=\mathbf m$ 的格点。这是核中同一逐层消去证明，再左乘一个固定提升。每个胞腔的切片体积均为一。

取 $\mathbf1=(1,\ldots,1)$，有 $b\in F(\mathbf1)$ 为切片内点。确实[正向可达集有内部的证明](positive.md)给出各组用量都小于一的内点，可先在它的固定用量切片中取相对开集，再右乘各组的缺额。相同的结论也可直接从满秩时长参数点在预算等式约束下的局部满秩看出。此处若用闭可达集刻画切片，令各组时长分别趋于其目标。正用量组逐组按比例校正，零用量组直接删去，改变的总时长趋于零。由有限乘积范数界及逐项替换，终点误差也趋于零。因而切片恰是定义的 $F$。

## 2　精确组数的均匀逼近

固定大整数 $N$。对任意 $\mathbf m$ 满足 $0\le m_i\le N$ 和任意 $x\in F(\mathbf m)$，存在正字乘积 $s$ 使
$$
                \ell(s)=\mathbf m,\qquad
                  \|\delta_{1/N}(s^{-1}x)-1\|=O(1/N).                 \tag{2}
$$
反过来每个这样的 $s$ 都有相同误差的可达点。常数只依赖固定的生成系统与分组。

先把 $x$ 缩小至 $F(\mathbf m/N)$，在闭包前取有限时间乘积，其总时长 $T=\sum_i m_i/N\le p$。按 $1/N$ 分成完整小格。每格中各字母占比 $\alpha_i$ 非负，和为一。设字母共有 $r$ 种，维护每个字母截至目前的累计占比减已选次数 $d_i$，初值全零。在下一格先加各 $\alpha_i$，选数值最大者减一。这一步所选的数至少为 $1/r$。因此每格末 $\sum d_i=0$ 且所有 $d_i>-1$，故 $d_i<r$。各组末端与其整数目标次数的总偏差至多 $r^2$。把超额组若干已选字母改成短缺组字母，至多改 $r^2$ 格即可达到精确目标。任意前缀的时间偏差仍为 $O(1/N)$，包括最后一格内的部分。

令原时变生成元为 $U(t)$，取整后的为 $V(t)$，各自取自有限集 $\{X_i\}$。故 $\|\int_0^t(U-V)\|=O(1/N)$ 一致成立。以 $P,Q$ 表示各自从单位出发的有限指数乘积，分段有 $P'=PU,\ Q'=QV$，故
$$
   P(T)-Q(T)=\int_0^T P(t)(U(t)-V(t))\,Q(t)^{-1}Q(T)\,dt .
$$
对 $U-V$ 的原函数分部积分，左右因子及各自的一阶导数有界，得 $O(1/N)$。再把 $\exp(X_i/N)$ 换成 $\delta_{1/N}g_i$，每项误差 $O(1/N^2)$，总误差仍为 $O(1/N)$。乘逆元的范数一致有界。对闭包点先用有限乘积逼近到 $1/N$ 内即得 (2)。反过来直接从等长时段的乘积作最后的逐项替换即可。

## 3　体积夹逼

存在固定常数 $C$，取 $L=\lceil C N^{1-1/\sigma}\rceil$。对 $0\le m_i\le N$ 有
$$
     \nu F(\mathbf m-L\mathbf1)\ \le\ a(\mathbf m)\
                   \le\ \nu F(\mathbf m+L\mathbf1),                    \tag{3}
$$
左端有负坐标时视为零。注意 $F(\mathbf u)$ 的体积随各成分不减，因为追加同一段固定控制保切片体积。

**上界。** 对各正字值 $s$ 取 $\gamma=s$ 的胞腔。由 (2)，在缩放 $1/N$ 后，$sB_0$ 的每个点 $y$ 均能写成 $x e$，其中 $x\in F(\mathbf m)$，$\ell(e)=0$，$\|\delta_{1/N}e-1\|=O(1/N)$。这里 $y,x,e$ 写回了缩放前的坐标。胞腔引起的同阶误差由 $B_0$ 有界可知。对数也有同一误差，故 $\log(\delta_{1/L}e)$ 的各层大小为
$$
               O\!\left(\frac1N (N/L)^j\right),\qquad 1\le j\le\sigma .
$$
取 $C$ 充分大，这些量一致充分小。因此 $\delta_{1/L}(e)\,b\in F(\mathbf1)$。把所有胞腔共同右乘 $\delta_L b$，它们无交落入 $F(\mathbf m+L\mathbf1)$，给出上界。

**下界的格点准备。** 对任意充分大的整数 $H$ 及非负整数向量 $\mathbf n$，有
$$
          \nu F(\mathbf n-H\mathbf1)\le \#(\Gamma\cap F(\mathbf n)).
$$
若左端预算允许，把该集合右乘 $\delta_H b$。每个点可写作 $x\delta_H b=\gamma v$，$v\in B_0$。则
$\gamma=x\delta_H(b\,\delta_{1/H}(v^{-1}))\in F(\mathbf n)$，由 $b$ 的相对内点性及胞腔有界性成立。故所有相交胞腔都以这样的格点为中心，计体积即证。

**下界的共同修正。** 对每个大整数 $M$，选同组数 $M\mathbf1$ 的正字 $b_M$，使 $\delta_{1/M}b_M\to b$，由 (2) 可行。先取 $M_1=\lceil C_0 N^{1-1/\sigma}\rceil$，$C_0$ 为充分大的固定数。对 $0\le n_i\le N$ 与任一 $g\in\Gamma\cap F(\mathbf n)$，由 (2) 取同组数的 $s_0$。则
$$
                   g_1=s_0^{-1}g b_{M_1}\in\Gamma\cap F(M_1\mathbf1).
$$
理由同上界，缩放后 $\delta_{1/M_1}(s_0^{-1}g)$ 落在核内单位附近。中心 $\delta_{1/M_1}b_{M_1}$ 也已足够近于 $b$。若 $\sigma=1$，只须事先把固定的 $C_0$ 取得足够大。

以后按 $M_{j+1}=\lfloor M_j/2\rfloor$ 递推，再由 (2) 取恰有 $M_j\mathbf1$ 组数的 $s_j$。缩放比至多三，故只要下一层仍超过一个固定下限，$g_{j+1}=s_j^{-1}g_j b_{M_{j+1}}$ 仍在 $\Gamma\cap F(M_{j+1}\mathbf1)$。末余项只在有限格点集内。取[共同右分母](positive.md) $p_0$ 使所有末余项乘 $p_0$ 后都是正字值。于是
$$
                 g\longmapsto g b_{M_1}\cdots b_{M_f}p_0
$$
把整个格点集单射到正字值中，额外各组次数至多 $2M_1+\|\ell(p_0)\|_\infty$。取 $L$ 足够大以覆盖此数及上段固定 $H$，令 $\mathbf n=\mathbf m-(L-H)\mathbf1$。若 $\mathbf m-L\mathbf1\ge0$，再统一追加缺少的各组字母。由格点准备得 (3) 左侧。

## 4　取出指数

$p=1$ 时 $\nu F(t)=t^{D-1}\nu F(1)$。由沿总长度切片积分，$\nu F(1)=D|K|$。在 (3) 中取 $m=N$，即得 (1) 的前两式及稀疏式。若 $D=p=1$，切片维数为零，直接取一个值。

普通 $k$-deck 的逐字母情形，取 $p=q$。按[多齐次缩放](decks.md)，正组数时
$$
             \nu F(\mathbf u)=|K_\square|h^q\prod_i u_i^{h-1}.
$$
这里整体行列式为 $\prod u_i^h$，扣去组数坐标行列式 $\prod u_i$，再对单位盒积分确定常数。$k\ge2$ 时 $h\ge2$，右边为次数 $D-q$ 的齐次多项式。若所有 $m_i>L$，将 (3) 两边展开，取 $N=n$ 即得末式。若某个 $m_i\le L$，上界与所列首项均为 $O(L n^{D-q-1})$，故同样成立。$k=1$ 已单独处理。
