# 极限谱、尾部和增长序号

本节在[正文区间 (I)](README.md)使用任意输入式 (1)。素理想分布及其使用范围见[扭转 Gram 阵](gram.md)。

## 1. 有限主部与统一尾

记 $L=\log B$，$\widetilde b_v=(L/(B I))^{1/2}b_v$，$I=\int_1^2x^{-1/3}dx$。对任意固定的有限个不同 $v\in\mathcal V$，
$$
                \langle\widetilde b_v,\widetilde b_w\rangle
                          = [v=w]+o(1).                                  \tag{11}
$$

由[式 (14)](gram.md)取固定截断即得，因为 $Z_B\sim B I/L$。

将 Gram 算子乘 $L/(C_W I R)$，由正文式 (1)，在算子范数误差 $O(L B^{-\kappa})$ 内等于
$$
          b\longmapsto
           \sum_{Nv\le B^h} d_s(v)\langle b,\widetilde b_v\rangle
                                         \widetilde b_v .
$$
对已校正算子，按[校正证明](correction.md)将相应权减去 $d_*(v)$。这仍是非负权。由[全行式 (7)](poisson.md)，$Nv>T$ 的部分范数 $\ll T^{-1/3}$，对 $B$ 一致。先固定 $T$，有限部分的非零特征值与对应的加权向量 Gram 阵相同。由 (11)，该阵收敛到相应的对角阵。若取全体 $Nu\le B^r$ 的平方自由校正，则在固定的 $T$ 内，充分大时所有平方自由主标签都已校正。由极小极大原理，尾部对各特征值的影响至多为尾部范数。再令 $T\to\infty$ 即得正文式 (2) 与校正版本。最佳秩至多 $j-1$ 的逼近误差是 $\sigma_j$，由奇异值分解给出上界，在前 $j$ 个右奇异向量空间取到逼近算子的非零核向量给出下界。

**首值和间隔。** 在平方自由行上，除以 $\mathcal D$。$v=1$ 的权为 1。其余 $\eta=1$ 的标签，若 $t$ 为素元，权的立方是 $(Nt)^2/(Nt+1)^3$，对 $Nt\ge4$ 严格递减。唯一的范数 4 标签是惰性素元 $-2$，给 $16/125$。其次范数至少为 7，给至多 $49/512<1/9$。复合 $t$ 的范数至少为 16。$\eta\ne1$ 的最大权立方为 $1/9$，由三个 $t=1$ 的标签同时达到。这证明正文前五项。特别地，去掉原模型后首值仍有一维严格间隔，批量去掉全部小平方自由主标签后首值有三重。

这个间隔也给稳定性。例如平方自由行未校正时，任一单位输入 $b$ 若输出平方达到最优值的 $1-o(1)$，则存在单位复数 $\xi_B$ 使
$$
                     \left\|b-\xi_B\,b_1/\|b_1\|\right\|_2=o(1).
$$
由 (11) 和统一尾，$b_1/\|b_1\|$ 的 Rayleigh 商趋近首值，故它和任一这样的 $b$ 在首特征向量方向的正交余量都趋零。只校正 $u=1$ 时同理把标签换成 $-2$。批量校正后，用同样的谱间隔论证得到到三个 $b_{-3\omega^j}$ 张成空间的距离趋零，$j=0,1,2$。

## 2. 极限序列的计数

先统计未校正序列。令 $D_0=1,\ D_*=\mathcal D$。对主素元 $\rho$ 写 $l=N\rho$，置 $f_0(l)=1,\ f_*(l)=(1+1/l)^3$，定义
$$
       C_s'=\frac{2\pi}{9\sqrt3}
         \prod_{\rho\nmid3}\left[(1-1/l)
                  \left(1+\frac{l^{-1}+l^{-2}}{f_s(l)}\right)\right].
$$
因每个局部因子是 $1+O(l^{-2})$，积收敛且为正。则
$$
      d_{s,j}\sim D_s\big(4 C_s'/3\big)^{1/3}\,j^{-1/3}
                           \qquad(j\to\infty).                             \tag{12}
$$

事实上记 $T_s(t)=Nt\prod_{\rho\mid t} f_s(N\rho)$。先证 $\#\{t\in\mathcal T:T_s(t)\le X\}\sim C_s'X$。固定 $Z$，只对 $l\le Z$ 的主素元限制指数至多 2 并加入 $f_s$ 因子，对其余暂不限制。有限多组局部指数分别计格点。每个指数 $m=0,1,2$ 的密度为 $(1-1/l)l^{-m}$，正指数还使范数上限除以 $f_s(l)$，得到所给截断积。主生成元的基础密度 $2\pi/(9\sqrt3)$ 同[平方自由计数输入](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L549-L566)。

恢复 $l>Z$ 的立方剔除至多损失 $O(X\sum_{l>Z}l^{-3})$，和按素元计。遗漏的 $\sum_{\rho\mid t,\ l>Z}\log f_s(l)$ 在 $Nt\le X$ 上总和 $\ll X\sum_{l>Z}l^{-2}$。给定 $\epsilon>0$，取截断计数上限 $Xe^{-\epsilon}$，删去该对数余量大于 $\epsilon$ 的标签便得下界。先让 $X\to\infty$，再 $Z\to\infty$，最后 $\epsilon\to0$，上下界一致。

由于 $d_s(\eta t)^3=D_s^3/(N\eta\,T_s(t))$，权至少 $v$ 的个数在 $v\downarrow0$ 时渐近于
$$
              C_s' D_s^3 v^{-3}\left(1+\frac39\right).
$$
单调反演即得 (12)。这里先在 (2) 固定 $j$ 取极限，再统计该极限序列。把这一步推到增长序号还需要下面的矩阵估计。

**校正后的计数。** 固定有限个校正不影响 (12)。若校正全部平方自由主标签，仍有 $d_j\sim c\,j^{-1/3}$，这里 $d_j$ 指新权去零后的降序排列。令
$$
 P_k=\frac{2\pi}{9\sqrt3}
       \prod_{\rho\nmid3}\left[(1-1/l)
                     \left(1+\frac{(1+1/l)^{-k}}l\right)\right],
                     \qquad 0\le k\le3 .
$$
平方自由行及全行的新常数分别为
$$
        \widetilde c_*^3=\mathcal D^3(4 C_*'/3-P_3),\qquad
        \widetilde c_0^3=4 C_0'/3+
                     \sum_{k=1}^3\binom3k(-\mathcal D)^kP_k .
$$
两者均正，因为 $\eta\ne1$ 的部分一直保留。平方自由行只删去 $\eta=1$ 且 $t$ 平方自由的部分，前述局部计数去掉指数 2 即得 $P_3$。全行中这些标签的新权立方为
$$
        (Nt)^{-1}
        \left(1-\mathcal D\prod_{\rho\mid t}(1+1/l)^{-1}\right)^3.
$$
先截断到 $l\le Z$ 的局部条件，有限组内括号立方是常数，给范数上限乘此常数。按二项式展开后，各项密度为 $\binom3k(-\mathcal D)^k$ 乘 $P_k$ 的截断积。$k=0$ 抵消此前这些标签的原权计数。截断误差的论证与上节相同，现需补回的平方剔除至多 $O(X\sum_{l>Z}l^{-2})$。括号有下界 $1-\mathcal D>0$，其对数的尾误差受常数乘以 $\sum_{\rho\mid t,\ l>Z}1/l$ 控制。

## 3. 一致延伸到正幂个序号

**结论。** 对未校正、固定有限校正、以及全部 $Nu\le B^r$ 的平方自由校正三类矩阵，记相应极限权为 $d_j$，从大到小排，零权删去。存在 $\xi>0$，在 (I) 上
$$
     \sup_{1\le j\le B^\xi}
        \left|\frac{B\,\sigma_j(F_{\mathcal U})^2}
                        {C_W R Z_B\, d_j}-1\right| \longrightarrow0 .      \tag{16}
$$
$Z_B\sim BI/L$，故此即正文的相对渐近式。这里只按上述规则取 $\mathcal U$，未把随 $B$ 任意挑选的一族视为固定极限谱。

取 $\xi$ 小于 $h,r,1/50,\kappa$ 的最小值的一半，其中 $\kappa$ 取校正后仍有效的数。给定 $j\le B^\xi$ 令 $T=jL^6$。在截断 $Nv\le T$ 内，实际校正标签已经与极限序列的规则一致。在正文 Gram 算子上乘 $B/(C_W R Z_B)$，由 (1)、校正公式与[小扭转尾界](poisson.md)，丢弃截断外部分及误差对算子范数的影响至多
$$
                 O\big(T^{-1/3}+L B^{-\kappa}\big)=o(j^{-1/3}).
$$
有限部分的非零特征值来自 $D_T^{1/2}A_T D_T^{1/2}$，其中 $D_T$ 为减权后的对角阵，$A_T$ 是[式 (14)](gram.md)的精确归一化输入 Gram 阵。

按 (14) 写 $A_T=I_T+E_T+J_T$，$I_T$ 为单位阵，$\|E_T\|\le1/L$，$\operatorname{rank}J_T=k\ll T L^{-10}=o(j)$。两误差阵均自伴，按特征值偏离 1 的幅度拆分即可。于是 $D_T^{1/2}(I_T+E_T)D_T^{1/2}$ 在二次型序下夹于 $(1\pm1/L)D_T$ 之间，再加秩至多 $k$ 的扰动。由极小极大原理，第 $j$ 个特征值在
$$
                    [(1-1/L)d_{j+k},\ (1+1/L)d_{j-k}]
$$
之间。确实 $k<j$，且截断外的任何权都 $\le T^{-1/3}=o(j^{-1/3})$，由上节计数知所用的 $j+k$ 个正权都已在截断内。若 $j$ 有界则最终 $k=0$。若 $j\to\infty$，由 $d_j\sim c\,j^{-1/3}$ 得 $d_{j\pm k}/d_j\to1$。抽取任意违例子列都与这两种情形之一矛盾，证得 (16)。
