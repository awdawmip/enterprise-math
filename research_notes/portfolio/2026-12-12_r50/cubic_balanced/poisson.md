# 一次 Poisson 估计，保留实际受限质量

本节证明[式 (9)](bootstrap.md)。取 $A,B,C,S,\epsilon$ 满足该文 (4) 至 (6)，取 $\theta=10^{-5}$ 及 $E=Ne\le B^{2\theta}$。写 $Y=B/E,\ H_e=Y^2/A,\ R_e=(AY)^{2/3}$。$c$ 在这一节可为任意输入，无需特征方程。$D_t=\sum_{t\mid b}|c_b|^2$。$e$ 不是平方自由时结论平凡。下文所有隐常数均独立于 $C,S,\epsilon$。

## 1. 将非临界部分归入 $R_e D_e$

取一个固定的非负光滑径向权 $W$，在 $Nz\le1$ 上至少为一，在 $Nz\ge2$ 为零。令 $\beta_n=\overline{c_{en}G(n)}$，支撑在 $Y\le Nn\le2Y$ 的平方自由元上。取 $\chi_a(e)$ 的模上界一，扩大到全部主生成元行，得
$$
  \|T P_e c\|^2
        \le\sum_a W(a/\sqrt A)
                 \left|\sum_n\beta_nG(n)\overline{\chi_n(a)}\right|^2 .
$$
此处 $|\beta_n|=|c_{en}|$，所以 $\sum_{fl\mid n}|\beta_n|^2=D_{efl}$。

使用[非平衡稿上界证明](https://github.com/awdawmip/enterprise-math/blob/c7f2f43f4d12b92d6c48f944d7a22ca348bb6eb2/research_notes/portfolio/2026-12-12_r50/cubic_dense/upper.md)中不需长度幂间隔的步骤。为明确该证明的适用范围，下面逐项给出尺度、所付质量和需要更换的部分。平滑权现在允许在原点非零，Poisson 及其径向 Fourier 变换仍在 Schwartz 类。用到原变量前缀的外变量大筛时，按 $Na\asymp J'$ 分层，三项均含 $J'$ 的固定正幂，因此求和只需用 $J'\asymp A$ 的上界。

**对角与大公因子。** 对角 $\ll A D_e$。令输入对 $n_i=f p_i,\ f=(n_1,n_2),\ F=Nf$。$F>B^\theta$ 的非对角，照所引证明第 2 节对公因子条件反演。每个 $h\mid n_1,n_2,\ Nh>B^\theta$ 的项，扣除对角在内，除去至多 $\tau(h)$ 的反演系数后，由该文 (4) 的外变量大筛至多
$$
 B^\eta\{A+R_e(Nh)^{-2/3}+A^{1/3}Y/(Nh)\}D_{eh}
$$
的常数倍，$\eta$ 可取任意小的固定正数。除以 $R_e$ 后三项为 $H_e^{-1/3},(Nh)^{-2/3},(Y/A)^{1/3}/(Nh)$。因 $H_e\ge B^{1-1/100-4\theta}$，且 $\sum_h\tau(h)D_{eh}\ll_\eta B^\eta D_e$，选择固定 $\eta$ 足够小，总共 $\ll R_e D_e$。

**小公因子的分离。** $F\le B^\theta$ 时，取 $m\mid f,\ M=Nm$。根据[冻结稿式 (Poisson)](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L167-L213)，非对角的核为
$$
 \sum_{m\mid f}\frac{\mu(m)A}{9M\sqrt{Np_1Np_2}}
 \sum_{0\ne y\in\mathcal O}
 e^{2\pi i\operatorname{Tr}(y/(3\lambda))}
 \widehat W\left(\frac{y\sqrt A}{3\lambda\sqrt M\,p_1p_2}\right)
       \chi_{p_1}\big(y/(fm)\big)\overline{\chi_{p_2}\big(y/(fm)\big)} .
$$
形式延拓这个核，再以 $l\mid(p_1,p_2)$ 的 Möbius 和恢复互素，写 $p_i=l b_i$，$V=Nl,\ Z=Y/(FV)$。$b_i$ 在 $[Z,2Z]$，非空时 $Z\ge1/2$。令
$$
       H'=H_e M/F^2,\qquad Ny\asymp J,\qquad k=J/H'.
$$

如[同稿第 3 节](../cubic_dense/upper.md)，对两列的范数比做 Mellin 分离，行标量取绝对值，用两侧绝对值平方的平均。固定 $f,m,l,J$ 的估计只需控制
$$
   \frac{AF}{MY}(1+k)^{-K}
        \sum_{Ny\asymp J}\left|\sum_b a_b\chi_b(y)\right|^2,\qquad
                     |a_b|\le|c_{eflb}| .                                 \tag{12}
$$
$K$ 为任意大的固定常数。具体地，变换只依赖 $Ny/J$ 和两个范数比。后两变量经分部积分得一致可积的 Mellin 移位包络，移位和固定扭转可放进 $a_b$。在每个固定移位处，$Ny/J$ 仅进入被共同包络控制的 Mellin 核。取其绝对值上界后，$a_b$ 与 $y$ 无关。下面固定 $j,r,\zeta,i$ 后的列扭转也与 $p,q$ 无关。移位积分只付固定常数。$1+k$ 的快速衰减由 Schwartz 性得到。$k>B^\theta$ 的任意尾部用平凡界及足够大的固定 $K$，计入 $O(R_e D_e)$。例如 $J\ll k B$，每个平方和至多 $O(J(1+Z)D_{efl})$，其余长度和前因子都是 $B$ 的固定多项式量级。

当 $V>B^\theta$，用[冻结稿外变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L246-L257)。除以 $R_e$ 后，除去 $D_{efl} B^\eta(1+k)^{-K}$，三项依次为
$$
  \frac{Y k}{R_e F},\qquad
  k^{2/3}(Y/A)^{1/3} F^{-1}M^{-1/3}V^{-2/3},\qquad
  k^{1/3}F^{-2/3} M^{-2/3}V^{-1}.
$$
$Y/R_e\le B^{-1/3}$，后两项有 $V$ 的负幂。因 $\sum_{f,l}\tau(f)D_{efl}\ll_\eta B^\eta D_e$，取 $\eta$ 固定足够小，$k$ 的幂权可和，合计也 $\ll R_e D_e$。

余下 $F,V\le B^\theta$，故 $B^{1-4\theta}\le Z\le B$。唯一分解
$$
        y=\zeta\lambda^{i+3r}t j^3,\qquad
        t=pq^2,\quad i\in\{0,1,2\},\quad r\ge0 ,
$$
$\zeta$ 为单位，$p,q$ 互素且平方自由，$j$ 任意主生成元。固定 $\zeta,i,r,j$ 后，用剩余符号的乘法将 $\zeta\lambda^i$ 和 $(b,j)=1$ 的条件放进系数，模上界不变。

**$Nt\le B^\theta$。** 对每个 $r,j$ 用[非平衡稿加权式 (5)](../cubic_dense/upper.md)，代价 $\ll Z\sum_b|c_{eflb}|^2/g(b)$，其中 $g$ 为该文第 1 节的乘法权。该证明只需 $B^{3\theta}Z^{5/6+\eta}\ll Z$，现有的 $Z$ 范围仍满足。可扩大到全部 $Nt\le B^\theta$，$r,j$ 合计至多 $O(J^{1/3})$ 种。由于
$$
             \frac{AF}{MY}J^{1/3}Z
                     = R_e k^{1/3}F^{-2/3}M^{-2/3}V^{-1},                  \tag{13}
$$
按[同文的逐标签合并式 (6)](../cubic_dense/upper.md)求和，总贡献 $\ll R_e D_e$，没有除数损失。可见到此处只需 $Y\le A$ 和上述尺度条件。

## 2. 一条不涉及上确界的导子矩估计

下列引理也用于[外变量扩张](consequences.md)。为此处及该处共用，允许任意基准 $B\to\infty$，$B^{1-4\theta}\le Z\le B$。对任意平方自由系数 $a'_b$ 支撑在 $[Z,2Z]$，令 $D'=\sum|a'_b|^2$。记
$$
 \mathcal T(P,Q)=
     \sum_{\substack{Np\asymp P,\ Nq\asymp Q\\p,q\ {\rm squarefree},\ (p,q)=1}}
                   \left|\sum_b a'_b\chi_b(pq^2)\right|^2 .
$$
各二进层取 $[P,2P),[Q,2Q)$。令 $U=P Q^2$。若
$$
      B^\theta\ll U\ll B^{1+1/100},\qquad P\le B^{9/10},
$$
则有固定 $\sigma>0$ 使
$$
                 \mathcal T(P,Q)\ll B^{-\sigma} Z U^{1/3} D'.             \tag{14}
$$

证明如下。取 $a=10^{-4}$。任意固定 $q$，三次大筛的两边均平方自由。用原始带任意小幂的版本，除以 $ZU^{1/3}D'$，三项在小幂以外为
$$
            P^{2/3} Q^{1/3}/Z,\qquad (Q/P)^{1/3},\qquad (PQ/Z)^{1/3}.
$$
这里的估计已对 $q$ 付 $O(Q)$。若 $P\ge Q B^a$，首项至多 $U^{2/3}/Z$，第二项省 $a/3$ 个指数点，第三项用 $PQ=(PU)^{1/2}\ll B^{0.955}$。若 $Q\ge P B^a$，固定 $p$ 得同一首项，另两项为 $(P/Q)^{2/3},(P^2/Z)^{1/3}$，由 $P\le U^{1/3}$ 均省固定幂。

在 $B^{-a}\le P/Q\le B^a$ 内，若 $U\le B^{0.995}$，用普通大筛，得
$$
       U^{-1/3}+(U/Z)(P/Q)^{2/3}.
$$
两个指数均严格为负。其余 $U>B^{0.995}$ 时，由 $P=U^{1/3}(P/Q)^{2/3},\ Q=U^{1/3}(P/Q)^{-1/3}$，$\log_Z P,\log_Z Q$ 均与 $1/3$ 相差小于 $1/200$，对所有充分大 $B$ 一致。由[混合导子界](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/mixed.md)得 $O(Z^{5/4}D')$，而 $Z^{1/4}/U^{1/3}$ 又省固定幂。这证明 (14)。所有小幂损失都在各固定间隙后选定。

回到 (12) 的 $Nt>B^\theta$。这里 $U\ll J\ll B^{1+\theta}$，对每层恢复 $r,j$ 至多付 $O((J/U)^{1/3})$。故凡 $P\le B^{9/10}$，由 (14) 及 (13)，对数层和 $\sum_{f,l}\tau(f)D_{efl}$ 的损失均可吸收，总量 $\ll R_e D_e$。

## 3. 长导子使用两种方向

只余 $P>B^{9/10}$。固定 $q$ 并吸收其特征，扩大到整个 $p$ 层。令
$$
             U_1=\max(P,Z),\qquad U_2=\min(P,Z),\qquad
             X=\max(2U_1, C U_2).
$$
由互反和矩阵转置，将**较长**一边放进行前缀，另一边保留其二进层。两边均平方自由，故所得算子范数平方至多 $\mathcal B(X,U_2)$。这里即使用了转置也只放大支撑，不再要求原系数在短边。令
$$
      L_0=\max\{1,C\min(P/Z,Z/P)\}.
$$
有 $X\le 2 U_1 L_0,\ (X U_2)^{2/3}\ll(PZ)^{2/3}L_0^{2/3}$。还需要两个一致估计。

- 由 $P\ll J\ll B^{1+\theta}$ 及 $C\le B^{1/100}$，$X\ll B^{1+\theta+1/100}\ll(PZ)^{2/3}$。线性项 $X$ 因此可吸收，常数独立于 $C$。
- 由 $P\ll J=kH'\le kB$，$Z\le B$，$C U_2\le C Z\le A$，有 $X^\epsilon\ll A^\epsilon(1+k)$，常数独立于 $0<\epsilon\le1$。不能在这一步直接丢一个 $B^\eta$。

又由
$$
 \frac{P}{Z}\ll\frac{J}{Z Q^2}
       =\frac{kY}{A}\frac{M V}{F Q^2}
       \le\frac{kV}{CE},
$$
以及 $\min(P/Z,Z/P)\le1$，有
$$
               L_0\ll (1+k)\min\{C,\max(1,V/E)\}.
$$
这正是选择较长一边作前缀的作用。由[前缀定义 (4)](bootstrap.md)，对 $q$ 求和得
$$
 \mathcal T(P,Q)
     \ll S A^\epsilon (1+k)^2
      Q(PZ)^{2/3}\min\{C,\max(1,V/E)\}^{2/3}\,D_{efl}.                      \tag{15}
$$

**不损失对数的求和。** 乘以 $O((J/U)^{1/3})$ 后，
$$
       (J/U)^{1/3} Q(PZ)^{2/3}
                        = J^{1/3} Z (PQ/Z)^{1/3}.
$$
对二进 $P$ 求和至 $P\ll J/Q^2$，$\sum_P(PQ/Z)^{1/3}\ll (J/Z)^{1/3}Q^{-1/3}$。再对二进 $Q\ge1$ 求和，得到 $O((J/Z)^{1/3})$。用 (13) 以及
$$
                  (J/Z)^{1/3}
                = k^{1/3}(Y/A)^{1/3}(M V/F)^{1/3},
$$
恢复 (12) 的前因子，恰得到
$$
 S A^\epsilon R_e (Y/A)^{1/3}
     F^{-1} M^{-1/3} V^{-2/3}
       \min\{C,\max(1,V/E)\}^{2/3} D_{efl}
$$
乘绝对常数及 $k^{2/3}(1+k)^{2-K}$。最后的因子对二进 $J$ 绝对可和，取 $K$ 固定充分大。保留 $f,m,l$ 之和，加入此前的 $O(R_e D_e)$，就得到所需 (9)。
