# 平衡端点的两分量公式

沿用[正文](README.md)，取 $B\le A\le B^{2-\delta}$。令
$$
       b_\pi=\Gamma_{0,\pi}+\overline{G(\pi)}\,\Gamma_{1,\pi}.
$$
两列均为[前稿式 (8)](../cubic_prime/phase.md)的角度、范数、有限小导子、有界变差权及允许线性组合，$Y=B$。固定一个正数 $\delta_1<1/2$，各角阶和范数高度至多 $B^{1/2-\delta_1}$。平滑权各固定阶导数、有界变差因子的变差与上确界、线性组合总质量均只允许固定对数幂。其余参数按前稿选取，特别保留零角阶时径向频率为零或模至少 1 的条件。取该文允许的最大扭转范数幂指数的充分小固定部分，给有限次共轭、乘法和后文的附加剩余符号预留空间。

写 $\mathcal U$ 为正文允许的平方自由校正集合，可空。定义
$$
 P_s(b)=\frac{C_W R}B
 \sum_{\substack{v\in\mathcal V\\Nv\le B^h}}
 \big(d_s(v)-[v\in\mathcal U]d_*(v)\big)|\langle b,b_v\rangle|^2,
 \qquad C'_W=\frac19\int_{\mathbb C} W(z^3)\,d\mathfrak m(z).
$$
可取 $h,r,\kappa>0$，$r<h$，使
$$
\begin{aligned}
   \|F_{\mathcal U}(b)\|_*^2
      &=P_*(b)+O(RB^{1-\kappa}),\\
   \|F_{\mathcal U}(b)\|_0^2
      &=P_0(b)+ C'_W A^{1/3}
          \sum_{\substack{t\in\mathcal T\\Nt\le B^h}}(Nt)^{-1/3}
                \left|\sum_\pi\Gamma_{1,\pi}\overline{\chi_\pi(t)}\right|^2
             +O(RB^{1-\kappa}).
\end{aligned}                                                              \tag{13}
$$

## 1. 两个方向

$b=\Gamma_0$ 已由[全行证明](poisson.md)、[平方自由恢复](squarefree.md)与[校正项](correction.md)得到。另一分量给出
$$
                 F(\overline G\Gamma_1)(a)
                       =\sum_\pi\Gamma_{1,\pi}\overline{\chi_\pi(a)}.
$$
先取 $B\le A\le B^{1+\xi}$，$\xi>0$ 充分小。对 $a=t j^3,\ t=pq^2$，$j$ 主生成元，有 $Nj<B$ 不影响特征。$Nt>B^\alpha$ 的部分合计 $\ll RB^{1-\sigma}$，其中 $\alpha>0$ 充分小且固定。具体地，按 $P,Q$ 二进分层，乘 $O((A/(PQ^2))^{1/3})$ 个 $j$。对内和取共轭，套用[全行证明式 (6)](poisson.md)的角度权论证。其所需的长度范围只有 $B^\alpha\ll PQ^2\ll B^{1+\xi}$，故取 $\xi$ 足够小即可。得到 $O(A^{1/3}B^{2-\sigma})\ll RB^{1-\sigma}$，已缩小 $\sigma$ 吸收分层。由此在平方自由行上，整个 $F(\overline G\Gamma_1)$ 都省固定幂，因为此时 $j=1,\ Na\asymp A$。

对 $Nt\le B^\alpha$，按主生成元格点求和
$$
       \sum_j W_A(t j^3)= C'_W(A/Nt)^{1/3}
                              +O((A/Nt)^{1/6}+1).
$$
$W$ 径向，尺度平方为 $(A/Nt)^{1/3}$。各内和至多 $B$ 乘对数幂，故格点误差合计 $\ll B^{2+\alpha+o(1)} A^{1/6}$，在 $\alpha<1/12$ 时对 $R B$ 省固定幂。由[全行式 (7)](poisson.md)去掉公共径向因子后，$Nt>B^h$ 的小扭转尾对任意 $0<h<\alpha$ 省固定幂。去掉径向因子只须把输入除以该因子，其模有正下界。

## 2. 混合项和合并能量

对 $Nt\le B^\alpha$，前稿[相位正交式 (10)](../cubic_prime/phase.md)给
$$
          \sum_\pi\Gamma_{0,\pi}G(\pi)\overline{\chi_\pi(t)}
                    \ll B^{1-\sigma_0}.
$$
$\sigma_0>0$ 固定，先取扭转可用范围和此节省，再缩小 $\alpha$。所以 $F(\Gamma_0)$ 在这些行的平方和至多
$O(A^{1/3}B^{2+\alpha-2\sigma_0})$，也对 $RB$ 省固定幂。$M_u$ 支撑于平方自由行，在这些小 $Nt$ 的行上恒为零。其余行由第 1 节知 $F(\overline G\Gamma_1)$ 省固定幂。分两处作 Cauchy，混合项都可计入误差。

对 $v\in\mathcal V,\ Nv\le B^h$，仍由相位正交有
$$
             |\langle\overline G\Gamma_1,b_v\rangle|
                       \ll B^{1-\sigma_0}
$$
必要时缩小 $\sigma_0$。于是 $P_s(\Gamma_0)$ 换为 $P_s(b)$ 的差额至多 $O(RB^{1+h-\sigma_0+o(1)})$。校正中的 $M_u(\overline G\Gamma_1)$ 按 $O(B^r)$ 个模型的范数直接相加亦省固定幂，由[校正证明第 1 节](correction.md)即得。取 $r<h<\sigma_0/2$ 并满足此前的上限，(13) 成立。

对 $A>B^{1+\xi}$，直接对 $b$ 采用任意输入式 (1) 与校正公式，将 (I) 的 $\delta$ 换成 $\min(\delta,\xi)$。附加正项由全行式 (7) 不超过 $O(A^{1/3} B D(\Gamma_1)/\log B)$，比 $RB$ 小固定幂，故 (13) 仍成立。两段取共同的较小 $h,r,\kappa$ 即可。选择次序为先取角度与小扭转余量，随后取 $\alpha$，再取 $\xi$，最后取共同截断。大扭转的节省允许依赖 $\alpha,\xi$。

由[前稿合并能量式 (12)](../cubic_prime/phase.md)，
$D(\Gamma_1)\le D(b)+O(B^{1-\sigma_1})$。对 $P_s(b)$ 与附加正项分别使用全行式 (7)，得到正文 (3)，其中利用 $A^{1/3} B/R=(B/A)^{1/3}\le1$。

## 3. 任意输入算子的下界

取有限个固定 $v$，用它们的 $b_v$ 作试探子空间。每个 $b_v$ 都属于 $\Gamma_0$，因为可将剩余符号共轭改写为 $\chi_\pi(v^2)$，径向幂用固定光滑延拓并在素元层外截去。有限个 $b_v$ 的有界系数组合仍在统一允许范围内。[谱证明式 (11)](spectrum.md)给出输入 Gram 的渐近正交性，(13) 的误差在此子空间除以实际输入能量后为 $O(RB^{-\kappa}\log B)$。保留 $P_s$ 中对应的有限项即可下界 Rayleigh 商。因此对任意固定 $j$，整个任意输入算子在 $B\le A\le B^{2-\delta}$ 上满足
$$
       \liminf_{B\to\infty}\frac{(\log B)\sigma_j(F)^2}{C_W I R}
                   \ge d_{s,j}.
$$
对校正版本按正文删除或减权。尤以 $u=1$ 校正后的平方自由行为例，取 $b=b_{-2}$ 就能得到正文 (3) 中 $D(b)/\log B$ 的同阶下界。故即使在角度权范围内，这一因子也不能统一换成 $o(D(b)/\log B)$ 加上固定幂误差。

这一论证没有控制平衡端点任意输入在试探子空间之外的上界。具体缺口仍是全行证明第 2 节的 $(x,z)=(1,0)$ 邻域。先前的[大值子空间](../cubic_prime/obstruction.md)已排除对所有有界坐标在那里直接要求 (6) 的做法。

### 同一下界在增长序号上一致

在 (13) 的 $\kappa,h,r$ 下把[谱证明式 (16)](spectrum.md)的 $\xi$ 再取得足够小，特别是 $\xi<\kappa/2$。记 $d_j$ 为该文同一类校正后的极限权。则在 $B\le A\le B^{2-\delta}$ 上，
$$
      \inf_{1\le j\le B^\xi}
             \frac{B\,\sigma_j(F_{\mathcal U})^2}{C_W R Z_B\,d_j}
                       \ \ge\ 1-o(1).                                     \tag{17}
$$

令 $T=jL^6$。各 $b_v,\ Nv\le T$ 及至多两个这样的向量取系数 $1,-1,i,-i$ 的组合，均满足 (13) 的统一条件。确实 $\overline{\chi_\pi(v)}=\chi_\pi(v^2)$，在取 $\xi$ 时只须使 $T^2$ 落在预留的小导子范围。先固定这个允许范围及相应的 $h,r,\kappa$，再取 $\xi$。对归一化的 $e_v=b_v/\sqrt{Z_B}$，用极化恒等式逐对求输出内积及 (13) 的预言值，误差至多 $O(R L B^{-\kappa})$。这里只将 (13) 用在两项以内的组合。

对系数向量 $z=(z_v)_{v\in\mathcal V_T}$，令 $b=\sum_v z_v e_v$，则
$$
 \frac B{C_W R Z_B}\|F_{\mathcal U}(b)\|_s^2
 \ \ge\ \langle D_T A_T z,A_T z\rangle
             -O(TL^2B^{-\kappa})\|z\|^2 .
$$
这里 $\Gamma_1=0$，丢弃其余非负项，用 $\|z\|_1^2\ll T\|z\|^2$ 即得，记号同谱证明。又 $\|b\|^2=\langle A_T z,z\rangle$。取 $D_T$ 的前 $j+k$ 个最大权标签，限制 $z$ 支撑在其上，再要求 $z$ 正交于 $A_T$ 的 $k=o(j)$ 个例外特征向量。所得空间维数至少为 $j$，且 $\|(A_T-I_T)z\|\le\|z\|/L$，故 $z\mapsto b$ 在此单射。在这些最大权标签上，$A_T z$ 的限制向量范数至少是 $(1-1/L)\|z\|$。所以主项至少为 $d_{j+k}(1-1/L)^2\|z\|^2$，输入平方至多 $(1+1/L)\|z\|^2$。误差满足 $TL^2 B^{-\kappa}=o(j^{-1/3})$。应用极小极大原理以及谱证明中的 $d_{j+k}/d_j\to1$ 即得 (17)。
