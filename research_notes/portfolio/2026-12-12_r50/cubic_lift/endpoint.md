# 从一个偏差特征向量证明端点公式

本节证明[正文式 (1)](README.md)的未校正版本。记 $K_s$ 为 $F^*F/R$，$S_s$ 为该式除以 $R$ 后第一组正项的自伴算子，$P$ 为第二组正项的自伴算子，$s=0,*$。写
$$
               E_s=K_s-S_s-[s=0]P .
$$
只需处理 $B\le A\le B^{1+\delta_0}$，$\delta_0>0$ 固定且充分小。其余区间直接用[前稿的任意输入展开](https://github.com/awdawmip/enterprise-math/blob/b84680b5f94fed6a43169d9b0305f405d0146ae8/research_notes/portfolio/2026-12-12_r50/cubic_spectrum/README.md)，此时 $\|P\|\ll (B/A)^{1/3}/\log B$，可计入幂误差。两区间的截断在证明结束后才缩小到同一正幂，理由为[前稿小扭转 Bessel 界](../cubic_spectrum/poisson.md)式 (7)，其适用于 $P$ 时只须共轭、去掉有正下界的径向权并乘模一 Gauss 相位。

## 1. 一侧测试的算子误差

先固定足够小的 $h_1,\delta_0,h>0$。这里 $h$ 是近端点证明内部的截断幂。先按第 1 节的各项要求固定它，随后在 (17) 至 (22) 全程不变。下面在不同中间步骤还可使用较大的截断。考察
$$
   \Gamma(\pi)=(N\pi/B)^{-1/6+iu}\chi_\pi(v),\qquad
      v\in\mathcal O\setminus\{0\},\quad Nv\le B^{h_1},\quad |u|\le B^{h_1}.
$$
也允许 $\Gamma$ 中的特征取共轭。存在 $\kappa_0>0$，一致有
$$
   \boxed{\displaystyle
      \|E_s\Gamma\|_2+\|E_s(\overline G\Gamma)\|_2
                                     \ll B^{1/2-\kappa_0}.}               \tag{17}
$$
这一点要求与**任意单位向量**混合。只知道两个测试输入之间的极化还不够。

### 1.1 全行，第一种相位

先证在 $B^{1-\epsilon_0}\le A'\le B^{1+\delta_0}$ 上，
$$
             \|(K'_0-S'_0)\Gamma\|_2\ll B^{1/2-\kappa_1},                 \tag{18}
$$
其中撇号表示在 $A'$ 重算，$R'=(A'B)^{2/3}$，这一步不减 $P$。照[前稿全行 Poisson 证明](../cubic_spectrum/poisson.md)分离。原对角与补上的形式对角分别为 $O(A')$、$O(B)$ 的算子范数，除以 $R'$ 均省固定幂。对小三次类 $Nt\le B^\alpha$，该文第 3 节的格点误差在缩小 $\alpha,\epsilon_0,\delta_0$ 后仍是算子范数幂节省。这里 $H'=B^2/A'\ge B^{1-\delta_0}$，误差相对 $R'$ 至多 $O(B^\alpha (H')^{-1/6})$，主项为 $S'_0$。更小的固定幂截断由该文式 (7) 得到。

对于 $Nt>B^\alpha$，在 Mellin 分离后对两侧分别求绝对值平方，按频率、移位和频率范数层的共同正包络作 Cauchy。测试侧由[前稿式 (5)、(6)](../cubic_spectrum/poisson.md)的角度权版本，这个带包络的平方和至多 $O(R'B^{1-\sigma})$。确实该证明先取核及行相位的绝对值才估计大三次类，两个 Mellin 移位可各自放到列上。其输入为[单素元权矩 (9)](../cubic_prime/phase.md)、[混合导子矩](../cubic_prime/mixed.md)及普通和三次大筛。先固定 $\alpha$ 充分小，取该证明允许的 $\epsilon_0,\sigma>0$，可以再减小 $\epsilon_0$ 而保持这个 $\sigma$。

另一侧是任意单位向量。对 $Ny\asymp J$ 的一层直接用[全格频率扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L234-L257)，包括 Mellin 包络及前因子后的上界为
$$
 \ll_{\epsilon,m} B^\epsilon (A'/B)(1+J/H')^{-m}
             \big\{J+(JB)^{2/3}+J^{1/3}B\big\}.
$$
可先用快速衰减及平凡界处理 $J>B^3$。其余各二进层的上界之和除以 $R'$ 至多
$O_\epsilon(B^\epsilon(B/R'+(B/A')^{1/3}+1))$。取 $\epsilon_0,\epsilon$ 足够小，Cauchy 后仍省固定幂，得到 (18)。所有用到的 $\Gamma$、额外导子与范数移位都在[允许权定义 (8)](../cubic_prime/phase.md)内，选择 $h_1$ 时预先为固定次数的共轭和乘法留出余量。

回到 $B\le A\le B^{1+\delta_0}$，由[相位正交 (10)](../cubic_prime/phase.md)，
$|\langle\Gamma,h_t\rangle|\ll B^{1-\sigma'}$ 对所有 $Nt\le B^h$ 一致。$h_t$ 见正文。取 $h$ 小于 $\sigma'/2$，用 $\|h_t\|_2\ll\sqrt B$ 和标签数 $O(B^h)$，得到 $\|P\Gamma\|\ll B^{1/2-\sigma'/2}$。

### 1.2 平方自由行，第一种相位

照[前稿平方自由恢复](../cubic_spectrum/squarefree.md)式 (8)、(9)，对 $d^2\mid a$ 作反演，先截到 $Nd\le B^\theta$。取 $\theta>0$ 充分小，使 $2\theta<\epsilon_0$ 且附加的 $\chi_\pi(d)$ 仍属所留导子范围。该文的**原变量尾界**给出 $\Gamma$ 在含大平方因子的行上总能量 $\ll R B^{1-\sigma''}$，$\sigma''>0$。任意单位向量在全体行上的总能量 $\ll_\epsilon R B^\epsilon$，由外变量扩张即得。带除数重数作 Cauchy，取 $\epsilon$ 足够小，故混合项的反演误差除以 $R$ 后为 $O(B^{1/2-\sigma'''})$。

小 $d$ 处的两输入均乘 $\chi_\pi(d)$，$A'=A/(Nd)^2$。应用 (18) 时单侧测试可预先按稍大的 $h_1$ 范围证明，再缩小到这里的 $h_1,\theta$。误差权 $(Nd)^{-4/3}$ 绝对可和。所得主项按[同一证明第 2 节](../cubic_spectrum/squarefree.md)的双射 $v\mapsto[dv]$ 重排，尾部用式 (7) 在两侧作 Cauchy。令 (18) 的中间截断为 $B^{h'}$，先取 $h<h'$，再令 $\theta<h$ 且 $h+2\theta<h'$。最终权恰为 $d_*(v)$。由此得 $\|E_*\Gamma\|\ll B^{1/2-\kappa_2}$，$\kappa_2>0$。

### 1.3 第二种相位

此时 $F(\overline G\Gamma)(a)=\sum_\pi\Gamma_\pi\overline{\chi_\pi(a)}$。将 $a=tj^3$ 按无立方因子主代表 $t$ 分组。[前稿端点证明第 1 节](../cubic_spectrum/boundary.md)已经给出 $Nt>B^\alpha$ 部分对这种输入的能量 $\ll R B^{1-\sigma_3}$，在 $\delta_0$ 充分小时成立。另一侧仍用全行大筛作 Cauchy。平方自由行中 $j=1$ 且 $Na\asymp A$，故没有小 $t$。全行小 $t$ 处，$Nj<B$，所有列上 $\chi_\pi(j^3)=1$，格点计数给
$$
    \sum_j W(tj^3/\sqrt A)
            = C'_W(A/Nt)^{1/3}+O((A/Nt)^{1/6}+1).
$$
逐项的输入泛函是 $\langle b,h_t\rangle$，范数 $\ll\sqrt B$。格点误差合计的算子范数除以 $R$ 至多 $O(B^\alpha B A^{1/6}/R)$，$0<\alpha<1/12$ 时省固定幂。主项截到 $B^h$ 的尾仍由小扭转 Bessel 界处理。最后 $S_s(\overline G\Gamma)$ 由相位正交逐项估计，与第 1.1 节估计 $P\Gamma$ 相同。由此证完 (17)。

## 2. 偏差特征向量

固定 (17) 中的参数后，取 $\tau=\kappa_0/3$。以下先考察 $E_s$ 任意一个实特征值 $\lambda_E$ 满足 $|\lambda_E|\ge B^{-\tau}$ 的情形。令 $b$ 为对应的真单位特征向量。自伴性和 (17) 给出
$$
     |\langle b,\Gamma\rangle|+
     |\langle b,\overline G\Gamma\rangle|
                            \ll B^{1/2-2\tau}.                            \tag{19}
$$
这对连续的 $u$ 范围一致，不涉及巨大测试向量族的条件数。

立即有 $|\langle S_s b,b\rangle|+|\langle Pb,b\rangle|\ll B^{-\sigma_4}$，其中 $\sigma_4>0$。第一项在 $Nv\le B^a$ 用 (19)，取 $a<\min(h,h_1,\tau)$。余项用小扭转 Bessel 界及权 $(Nv)^{-1/3}$。第二项的 $h_t$ 无径向幂。为明确其与 (19) 的关系，将 (17) 中的测试同时允许径向因子取 $1$ 代替 $(N\pi/B)^{-1/6}$，上述证明逐字成立，因为只差固定有界光滑权。因此 (19) 也对这一版本成立，第二项同理。

目标是对这个 $b$ 证明 $|\langle K_s b,b\rangle|$ 省幂。$K_s$ 是正算子，可以放大行集。关键是放大多少，以及放大后所省的量。

## 3. 放大到 $A_+=B^{1+\eta}$

以下 $\eta>0$ 是小的固定实数，区别于分歧标签。取 $0<\delta_0<\eta/2$，若必要在取得 (17) 后再缩小 $\delta_0$。对本节的 $A$，$B\le A\le B^{1+\delta_0}$。记
$$
   R_+=(A_+B)^{2/3},\qquad H_+=B^2/A_+,\qquad r=A_+/B=B^\eta .
$$
用同一权 $W$，$Q_{A_+}(b)$ 表示长层的全行总能量，未除以 $R_+$。有
$$
                 \langle K_s b,b\rangle
     \ll_W (A_+/A)^{1/3}\,Q_{A_+}(b)/R_+ .                                \tag{20}
$$
事实上，对原层固定无立方因子 $t$，若有非零权行 $t j^3$，则 $Nt\ll_W A$，此组权和至多 $O_W((A/Nt)^{1/3})$。在放大层同一 $t$ 的权和至少是 $(A_+/Nt)^{1/3}$ 的正常数倍，由 $C'_W>0$ 及上面的格点估计统一得到。两个层的 $Nj\ll_W A_+^{1/3}<B$，所以每个 $t$ 上的内和在两层完全相同，没有重数损失。先得未归一化时的因子 $(A/A_+)^{1/3}$，再除以 $R$ 即为 (20)。这一步对素元输入成立。不能把它直接用到含任意小素因子的列上。

以下证明存在 $\sigma_5>0$ 使
$$
                 Q_{A_+}(b)/R_+\ll B^{-\eta/3-\sigma_5}.                \tag{21}
$$
仅有 $O(B^{-\eta/3})$ 恰好不够。

### 3.1 大三次类之外

用[全行 Poisson 分解](../cubic_spectrum/poisson.md)式 (4)，重新选截断 $Nt\le B^\beta$，其中 $0<\beta<\min(h_1/4,\tau/4,1/1000)$。这是在 (17) 之后选的，故不需要测试误差幂大于 (17) 本身的截断幂。低项在 (19) 的范围内，包括 $Nv\le9 B^\beta$，相对 $R_+$ 总量 $\ll B^{\beta-4\tau}$。原对角、补对角分别为 $O(A_+)$、$O(B)$，格点误差相对量 $\ll B^\beta H_+^{-1/6}$。这些项在 $\eta$ 充分小时均满足 (21)。

### 3.2 大三次类的矩

仍记全格频率
$$
  y=\zeta\lambda^{i+3j}p q^2 k^3,\quad
  Ny\asymp J,\quad Np\asymp P,\quad Nq\asymp Q,\quad U=PQ^2 .
$$
$p,q$ 平方自由且互素。按[前稿全行证明第 2 节](../cubic_spectrum/poisson.md)对两个素元的范数比分离，取 $J\le H_+ B^\epsilon$，Mellin 移位 $|u|\le B^\epsilon$，$\epsilon$ 可取任意小的固定正数，尾部由快速衰减任意幂小。此时 $Nk<B$。需要证明在
$$
                     B^\beta\ll U\ll B^{1-\eta+\epsilon}
$$
上，存在 $\sigma_6>0$ 使
$$
 \mathcal T(P,Q)=\sum_{p,q}
       \left|\sum_\pi b_\pi (N\pi/B)^{iu}
                   \chi_\pi(\zeta\lambda^i p q^2)\right|^2
                        \ll B^{1-\eta/3-\sigma_6} U^{1/3}.                 \tag{22}
$$
固定 $p,q$ 后，恢复 $j,k$ 至多付 $O((J/U)^{1/3})$。再乘 $(A_+/B)(1+J/H_+)^{-m}$ 并对 $J$ 层求和，因 $(A_+/B)B H_+^{1/3}=R_+$，故 (22) 足以推出 (21)。两个导子的对数分层可稍缩 $\sigma_6$ 吸收。

**先排除较短的 $p$。** 先固定 $0<d_0<\min(1/400,h_1/10)$。当 $P\le B^{1-d_0}$、$B^\beta\ll U\ll B$ 时，对任意单位向量都有 $\mathcal T(P,Q)\ll B^{1-\sigma_7}U^{1/3}$，其中 $\sigma_7>0$ 只依赖 $d_0,\beta$ 及固定的解析输入。为核实这一点，若没有一致节省，过子列取 $x=\lim \log_B P,\ z=\lim \log_B Q$。有 $\beta\le x+2z\le1,\ x\le1-d_0$。照前稿式 (6) 的比较，若 $x>z$，固定 $q$ 用带小幂三次大筛，除以 $B U^{1/3}$ 后三项的极限指数为
$$
           (2x+z)/3-1,\qquad(z-x)/3,\qquad(x+z-1)/3 .
$$
均严格为负。若 $z>x$，固定 $p$ 后第一项不变，另两项为 $2(x-z)/3,(2x-1)/3$，也严格为负。若 $x=z$，普通大筛得 $-x,3x-1$，只剩 $x=z=1/3$，由[混合导子矩](../cubic_prime/mixed.md)的 $O(B^{5/4})$ 控制。各严格间隙之后可取足够小的损失幂，排除违例。先定 $\sigma_7$ 再取 $\eta<\min(d_0/2,\sigma_7)$，并取 $\epsilon<\eta/4$，此部分满足 (22)。

**余下的长 $p$。** 现有 $B^{1-d_0}<P\le B^{1-\eta/2}$，且 $Q^2\ll B^{d_0}$。固定 $q$，置
$$
                  a_\pi=b_\pi (N\pi/B)^{iu}\chi_\pi(\zeta\lambda^i q^2).
$$
其范数至多 1。对[式 (12)](transpose.md)取 $X=B,\ h_0=h_1/4,\ \sigma_0=\tau$。验证该式只需在 (19) 的第二个测试中乘 $\overline{\chi_\pi(\zeta\lambda^i q^2)}$ 并将 $u$ 取负。合成特征的参数范数至多 $O(B^{h_1/4+2d_0})<B^{h_1}$。取 $\epsilon<h_1$，故 (12) 成立。以 $\gamma=\eta/2$ 用[转置估计 (13)](transpose.md)，可以去掉 $(p,q)=1$ 的限制。因此有固定 $\sigma_8>0$ 使
$$
             \mathcal T(P,Q)\ll B^{-\sigma_8}\,Q(PB)^{2/3}.
$$
这里 $\sigma_8$ 在 $\eta$ 之后取得，但不依赖足够小的 $\epsilon$。除以 $B U^{1/3}$ 得
$$
             \ll B^{-\sigma_8}(P Q/B)^{1/3}
                 \ll B^{-\sigma_8-\eta/3+\epsilon/3}.
$$
最后把 $\epsilon$ 取得小于 $\sigma_8$，即得严格超过 $\eta/3$ 的节省。选择 $\eta$ 时还要满足第 3.1 节的上限，全部在此之前已定。这证完 (22) 和 (21)。

## 4. 得出算子估计

由 (20)、(21) 及 $A\ge B$，有 $\langle K_s b,b\rangle\ll B^{-\sigma_5}$。第 2 节已估计两个模型，所以
$$
             |\lambda_E|\ll B^{-\sigma_4}+B^{-\sigma_5}.
$$
其余特征值模小于 $B^{-\tau}$。取三者的最小指数即得 $E_s$ 的算子范数省固定幂。注意这里没有先对两个向量族做不一定稳定的坐标分解，(19) 直接来自偏差算子的特征方程。对 $s=0$，若省略原变量立方倍数给出的 $P$，(17) 中第二种测试就缺少需要抵消的主项。

**两个区间合并的次序。** 到这里先保留上述固定的 $h$，用它取得 (17) 的 $\kappa_0$，依次选 $\tau$、放大指数 $\eta$，最后缩小近端点区间上限中的 $\delta_0$。至此近端点的幂误差结论已经成立。在剩余区间用固定间隔 $\min(\delta_0,\delta)$ 取得前稿的截断幂，再把两个已证结论的截断幂缩小到一个公共正数 $h_{\rm fin}$。由式 (7) 的 Bessel 界，归一化尾部范数至多 $O(B^{-h_{\rm fin}/3}/\log B)$。正文才将 $h_{\rm fin}$ 记为 $h$，不把它代回 (17) 重新选取 $\tau$ 或 $\eta$。
