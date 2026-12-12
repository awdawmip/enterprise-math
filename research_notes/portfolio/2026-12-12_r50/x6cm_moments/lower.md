# 本原向量、逐元组恢复和同阶下界

固定 $r,H$。以[几何命题](rays.md)中的 $d$ 为准。$B$ 有界时仅用 $b_i=1$ 即可，故以下可取 $B$ 充分大，常数允许依赖 $r,H$。

## 一、格中的本原向量

设 $C$ 平方自由且 $\le B^r$，$m=dC$，不要求 $(d,C)=1$。在 $M(m)$ 内取半径 $R$ 的非零点，$R^6=X k^{O_{r,H}(1)}$，允许负的对数次幂。总数 $\sim V_6 R^6/m$，其中 $V_6=\pi^3/6$。其中至少一半可同时满足两类要求。

1. 六个整数坐标互素。
2. 对给定的素数集 $\mathcal P$，$\ell\in\mathcal P$ 均 $\le B$、$\ell\nmid C$ 且 $\sum_{\ell\in\mathcal P}1/\ell\le1/10$，要求 $v\notin M(d\ell)$ 对全部 $\ell\in\mathcal P$ 成立。

证明第一项。若 $v=jw$，则 $w\in M(m/(m,j^2))$。因为 $m$ 的指数至多为二，凡整除 $j$ 的素数都可完全舍掉，其余局部条件在乘 $j$ 下可逆。固定 $j\ge2$ 时用体积估计，比例至多 $(1+o(1))(m,j^2)/j^6\le(1+o(1))/j^4$。对 $j\le R/m$，同一比例有一致上界 $O(j^{-4})$，由格含 $(m/(m,j^2))\mathcal O$ 及覆盖半径估计即可。对 $j>R/m$ 只按非零整数点计数，比例之和 $\ll m^6/R^5=o(1)$，因 $m\le2X^{0.11}B^r$。先截断再求尾，故排除比例至多 $\sum_{j\ge2}j^{-4}+o(1)<1/5$。

第二项由 $M(dC)\cap M(d\ell)=M(dC\ell)$，每个被排除的比例为 $(1+o(1))/\ell$，相对误差对全部这些素数一致。相加得所需结论。两要求下的向量取符号商，给出 $\gg R^6/(dC)$ 条不同有理方向，且每个保留向量本身就是 $M(d)$ 中该方向的生成元。

## 二、整数因子的选择

下文 $1\le r\le6$。固定充分大的常数 $W$，令 $\eta=(1+\log W)^{-2}$。所有新选择的因子只用大于 $W$ 的素数，要求平方自由且两两互素。此限制不涉及 $d$。

对每个 $|S|\ge2$ 的子集 $S\subseteq[r]$ 选择 $c_S$。六阶时另对每个位置选 $e_i$，每个 $\ell\mid e_i$ 还选标号 $1\le a\le a_\ell(d)$，并置
$$
D_i=\prod_{\ell\mid e_i}\ell^{a}.
$$
以 $h=2^r-r-1$ 表示共享子集数。可要求这些已选因子的总乘积至多 $B^{1/100}$，全部出现素数的倒数和至多 $\eta$，同时得到权重和
$$
\sum\frac{1}{\prod_{|S|\ge2} c_S\,\prod_i e_i}
\gg_r L_B^h
\begin{cases}
1,&r\le5,\\
P_d(B)^6,&r=6 .
\end{cases}
\tag{1}
$$
低阶时省去所有 $e_i$ 和标号。空积为 1。

确实，先在 $W<\ell\le B^\varepsilon$ 的每个素数上独立选择不使用、分给一个 $c_S$ 或在六阶时分给某个 $e_i$ 并指定标号。权重各为 $1$ 或 $1/\ell$。以 $m_\ell=h$ 或 $h+6a_\ell(d)$ 记可使用的方式数。总权重为 $\prod(1+m_\ell/\ell)$，由 Mertens 及 $m_\ell\le87$ 与式 (1) 右侧同阶。上限从 $B^\varepsilon$ 改成 $B$ 只差有界倍数。将权重归一化，已选因子的总对数期望 $\le87\sum_{\ell\le B^\varepsilon}(\log\ell)/\ell\ll\varepsilon\log B$，素数倒数和期望 $\le87\sum_{\ell>W}1/\ell^2\ll1/W$。先取 $W$ 足够大，再固定足够小的 $\varepsilon>0$，用 Markov 界即可保留至少一半权重。

还会顺序增选至多 $2r$ 个新因子，每次从某个 $(Y/2,Y]$ 选一个，其中 $Y$ 一致趋于无穷。要求它的素因子倒数和至多 $\eta$。每次可选数 $\gg_r Y$。事实上避开 $\ell\le W$ 的倍数后由固定周期剩下 $\gg Y/(1+\log W)$ 个。与已有因子不互素者至多 $(2r+1)\eta Y$ 个，含某个 $\ell>W$ 的平方者 $\ll Y/W$ 个，素因子倒数和超过 $\eta$ 的剩余整数 $\ll Y/(W\eta)$ 个。选 $W$ 使三项总量低于主项的一半，且 $(2r+1)\eta<1/10$。所有常数均可固定，无须让 $W$ 随 $B$ 增长。

## 三、一至五阶

给定式 (1) 的共享因子，写 $s_i=\prod_{S\ni i,\ |S|\ge2}c_S$。对每个位置增选一个 $c_{\{i\}}\in(B/(2s_i),B/s_i]$，令 $b_i=s_i c_{\{i\}}$。则
$$
C=\prod_{S\ne\varnothing} c_S=\operatorname{lcm}_i b_i
$$
平方自由，且每个素因子的出现位置唯一恢复其所属子集。取 $R^6=XuB/2$，第一节在 $M(dC)$ 中给出 $\gg XuB/(dC)$ 条方向。它们各用一个向量就能同时通过全部 $b_i$ 的小素数要求和半径要求。因每个新因子的可选数与其上界同阶，对 $1/\prod_i c_{\{i\}}$ 求和至少给常数。最后对式 (1) 求和，得 $\gg pq\,u B L_B^h$。所用每个元组都有 $m(\boldsymbol b)\gg pq\,u B^{1-r}$。

## 四、六阶

给定式 (1) 的共享因子及带标号的 $e_i$，仍用上述 $s_i$。取 $B^{1/4}\le T\le B^{1/2}$ 内的二次幂。对每个位置先增选 $c_{\{i\}}$，再增选 $t_i$，满足
$$
\begin{aligned}
&T/2<h_i=s_i c_{\{i\}}D_i\le T,\\
&B/2<b_i=h_i e_i t_i\le B .
\end{aligned}
$$
上节的选择保证 $s_i D_i\le B^{5/100}$，$e_i\le B^{1/100}$，故这些区间的上端都一致趋于无穷。写 $C=\prod_{S\ne\varnothing} c_S$，$g_i=e_i t_i$，则 $g_i\le 2B/T$。

在第一节取
$$
R^6=XuT^6/(4096 B^5),\qquad
\mathcal P=\{\ell:\ell\mid\prod_i g_i\}.
$$
所选本原向量 $v\in M(dC)$ 均有 $g_i v\in M(db_i)$。在普通因子 $s_i c_{\{i\}}$ 上这是整除包含。在 $\ell\mid t_i$ 上用 $\ell M(d)\subseteq M(d\ell)$。在 $\ell\mid e_i$ 上用标号保证的 $\ell M(d)\subseteq M(d\ell^{1+a})$。各增量的素数互异，故可用最小公倍数交律合并。半径亦满足 $g_i^6 Q(v)^3<Xub_i$。

现在证明每个方向和元组只计一次。对任一 $\ell\mid g_i$，若整数 $z$ 满足 $zv\in M(db_i)$，必有 $zv\in M(d\ell)$。而 $v\notin M(d\ell)$，故 $\ell\mid z$。$g_i$ 平方自由，从而正是该 $b_i$ 的最小标量。给定元组和方向，可恢复符号规范下的本原 $v$ 和所有 $g_i$，继而恢复 $h_i=b_i/g_i$、$e_i=(g_i,h_i)$、$t_i=g_i/e_i$。$h_i$ 在 $e_i$ 所含素数上的幂次给出标号及 $D_i$，剩余的 $h_i/D_i$ 按素因子出现位置还原各 $c_S$。区间 $(T/2,T]$ 互不相交，故连 $T$ 也唯一。

对固定共享因子、$e_i$、标号与 $T$，每次选 $t_i$ 有 $\gg B/(T e_i)$ 种，而对各 $c_{\{i\}}$ 的倒数求和给出有界正下界。将第一节的方向数相加，得到
$$
\gg\frac{Xu}{d}\frac{T^6}{B^5\prod_{|S|\ge2}c_S}
\prod_{i=1}^6\frac{B}{T e_i}
=\frac{Xu}{d}\frac{B}{\prod_{|S|\ge2}c_S\,\prod_i e_i}.
$$
$T$ 有 $\asymp L_B$ 种，式 (1) 中 $h=57$。故六阶下界为 $\gg pq\,u B L_B^{58}P_d(B)^6$。每次选定参数后的单个元组已有 $m(\boldsymbol b)\gg pq\,u B^{-11}$，因为 $C\le B^6$ 且 $T\ge1$。

## 五、七阶及以上

在第一节直接取 $C=1$，$R^6=Xu/B^5$。对每个本原 $v\in M(d)$ 及每个 $1\le b\le B$，$bv\in M(db)$ 且 $b^6 Q(v)^3<Xub$。故每条方向的支持含有全部 $B$ 个乘数，元组共 $B^r$ 个。下界为 $\gg pq\,u B^{r-5}$，每个元组至少有 $\gg pq\,u B^{-5}$ 条共同方向。此处用到的极短向量族是高阶重叠的实际来源之一，任何删去整倍见证的估计都须保留它们对应的乘数支持。
