# 环支 Mellin 权能消去多少主行极点

固定 $F=\mathbf Q(\sqrt{-3})$、论文允许的有限阶目标 η、删去的有限素理想集 S，以及同一份主行修正 $H_\eta(x)$。本文沿用前件的局部 Euler 恒等式和经典 Hecke 理论，在开带
$$
 D=\{5/13<\Re x<1/2\}
$$
内按重数计数，高度总指 $|\Im x|\le T$（含正负两侧）。在这一区域，每个固定的非零环支 Mellin 乘积至多消去 $O(T)$ 层极点；留下的 $H_\eta$ 极点重数为
$$
                 \frac{12}{\pi}T\log T+O(T).
$$
原论文实际公共信号的动态权是无零的高斯；它保留每一层已有极点。关于实际反演及大 Z 的端点结论，见 [公共信号的独立证明](signal.md)。本条只审主行。作为输入的商式和极点辨识已有作者侧证明。[前件 §§1–4](https://github.com/awdawmip/enterprise-math/blob/f40c9f9df0037cc0c7fe9b9d85cdf152343b08f8/research_notes/portable_direct/2026-12-02_r4_oai003_principal_divisor_ee0ab8c6.md) · [原论文，式 common-residue](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L400-L422)

## 极点来自哪个因子

以 ψ=$\bar\alpha^6\eta^6$、χ=ηψ 表示两个固定的角型 Hecke 特征，角指标绝对值均为 6。原论文的两个 Dedekind ζ 因子分别在 w=1、z=1/6 取正的标量留数，$\zeta_F^S(2)$ 在下式只是正常数。前件的 $E(x)$ 在 $\Re x>5/13$ 全纯无零，且
$$
 H_\eta(x)=
 \frac{ E(x)L^S(x+1,\eta)L^S(6x-3,\psi)}
 {\zeta_F^S(2)L^S(6x-2,\psi)L^S(7x-2,\chi)} .
$$
在 D，$-9/13<\Re(6x-3)<0$，分子角型 L 由函数方程、$\Gamma(s+3)$ 及右半平面无零性而无零；有限删因子在实部非零时无零。另一分子参数实部大于 1。在 D 记原始有限 L 函数零点重数为 $m_\lambda(s)$，则 $H_\eta$ 的极点重数（无极点记零）严格等于
$$
 p_H(x)=m_\psi(6x-2)+m_\chi(7x-2).
$$
重合点两项相加。实际算术商 $Q_\eta=H_\eta/L^S(x,\eta)$ 在此处的极点重数还要加 $m_\eta(x)$；主特征的极点在 1，不能在 D 给倒数以零。下文对 $H_\eta$ 给精确主项，对 $Q_\eta$ 主张同样的下界。这里无需有限阶目标的拟黎曼结论。[固定局部分解](https://github.com/awdawmip/enterprise-math/blob/f40c9f9df0037cc0c7fe9b9d85cdf152343b08f8/research_notes/portable_direct/2026-12-02_r4_oai003_principal_divisor_ee0ab8c6.md#L19-L52)

## 环支与线性零点预算

若 $W\in C_c^\infty(0,\infty)$ 非零，令
$$
   M_W(z)=\int_0^\infty W(y)y^z\,dy/y
         =\int_A^B W(e^u)e^{zu}\,du.
$$
这里 $[A,B]$ 是对数支集的一个有限区间。M 是非恒零整函数，非恒零性来自傅里叶变换的唯一性。除去中心指数因子 $e^{(A+B)z/2}$ 后，其模至多 $\|W(e^\cdot)\|_1\exp((B-A)|\Re z|/2)$。因此每个固定有限乘积 $G(x)=\prod_j M_{W_j}(a_jx+b_j)$，在不恒等于零时，是指数型整函数。允许复仿射参数、重复因子及非零常数。取一点 $x_0$ 使 $G(x_0)\ne0$，在中心 $x_0$、半径 2r 的圆上用 Jensen 公式，得到半径 r 内的零点重数总和 $O_G(1+r)$。该带截到高度 T 后的矩形 在半径 $T+O(1)$ 内。

若 G 在 x 的零阶为 g，本来 p 层的极点乘 G 后余 $(p-g)_+$ 层。总损失 $\sum\min(p,g)\le O_G(T)$。同时乘无零全纯因子不改变这个结论。仅有某条垂线或某个半平面全纯、具有快速垂直衰减的权，并不能由这项论证推出同一个零点预算。

## 开带内的算术极点总数

记 $N_\lambda(U)$ 为原始 L 在 $0<\Re\rho<1,\ |\Im\rho|\le U$ 的零点重数。固定 ψ、χ 的完备因子是 $A^s\Gamma(s+3)$，在有理数域意义下次数为 2。Riemann–von Mangoldt 公式为 $N_\lambda(U)=(2/\pi)U\log U+O_\lambda(U)$。函数方程配对 $\rho\leftrightarrow1-\bar\rho$ 是同一特征、同一虚部上的保重数反射，即使特征不是实值也成立。[Iwaniec–Kowalski，《Analytic Number Theory》，定理 5.8](https://bookstore.ams.org/coll-53) · [次数与双侧零点计数公式](https://www.rnta.eu/Nesin2017/PV-lecture4.pdf#page=10)

第一分母的零点 $\rho$ 映到 $x=(\rho+2)/6$。恰须 $4/13<\Re\rho<1$。被排除的 $\Re\rho\le4/13$ 反射到 $\Re\rho\ge9/13$。第二分母的零点只有 $\Re\rho>9/13$ 才进入 D，且 $|\Im\rho|\le7T$。下一节证明这两个右尾均为 $O(T)$，包括线上重数。因此
$$
 \sum_{x\in D,\ |\Im x|\le T}p_H(x)
   =N_\psi(6T)+O(T)
   =\frac{12}{\pi}T\log T+O(T).
$$
对任何上述固定 G，这也是 $G H_\eta$ 的极点重数渐近式。$G Q_\eta$ 至少有相同主项减去 $O(T)$。同样的主项适用于双侧落在 $T<|\Im x|\le2T$ 的计数，此处 $T\to\infty$。按 ψ 的原始零点重数计，至少 $1-O(1/\log T)$ 的总重数在 D 中仍能归给它，即使只沿 ψ 单通道逐点扣除所有 G 的零点。

在半开子带 $5/12\le\Re x<1/2$，只用函数方程便知至少半数 ψ 零点（含中线全重数）映入，故带权后仍至少 $(6/\pi)T\log T-O(T)$。下端的等号不能随意删除：若两个角型特征均满足 GRH，则 ψ 通道恰落在 $\Re x=5/12$，χ 通道的中线映到 $5/14<5/13$。文中没有给出严格右半子带的正比例，也没有从固定 G 的稠密极点保留推断它保留了某个稀疏例外零点所决定的最右上确界。在 D 右边界 $\Re x=1/2$，原分子的有限删因子可能为零；本文的开带公式不包含该线。未知的左端 $\Re x=5/13$ 也未作边界连续性假设。

还可得到双侧每个二倍高度区间内至少 $\gg T$ 个**不同位置**的幸存极点。对 $2+i\gamma$ 中心取内半径 2、外半径 5/2 的 Jensen 估计，用欧拉积在中心给一致正下界，用固定实带上的多项式增长给圆周 $O(\log(2+|\gamma|))$ 对数估计。D 内一个 ψ 零点的重数至多此量，故以幸存的 ψ 重数除之即得；不要求零点简单。

## 为何实部至少 9/13 的零点只有 O(T) 个

这里给出固定特征的弱密度估计，足以核定完整开带的主项。对 $\lambda=\psi,\chi$，Dirichlet 系数 $|a_n|\le d(n)$，因为二次域内范数为 n 的理想数至多除数个数。设 $\sigma_0=17/25$、$X=T^{3/2}$、$T\le|t|\le2T$。在 $\sigma\in[\sigma_0,4]$ 上，
$$
 L(\sigma+it,\lambda)=\sum_{n\ge1}a_n n^{-\sigma-it} e^{-n/X}+O_\lambda(T^{-3/200}).
$$
确实，反演 $\Gamma(w)X^w$ 后将 w 线移至 $-69/100$，仅跨 Γ 在 0 的极点。角型 L 整。新线上 $\Re(s+w)\ge-1/100$，由函数方程、Stirling、右侧绝对收敛及条带 Phragmén–Lindelöf，$|L(s+w)|\ll(1+|\Im(s+w)|)^{1+2/100}$。因此积分误差指数为 $1+2/100-(3/2)(69/100)=-3/200$。Γ 的指数衰减吸收积分尾。该估计在此固定范围一致。

记平滑和系数为 $c_n=a_n n^{-\sigma}e^{-n/X}$。在一段长度 T 的高度区间积分其模方，对角线为 $T\sum|c_n|^2\ll T$。交叉项用 $1/|\log(n/m)|$ 控制。对 $m\le n/2$ 总量 $\ll(\sum|c_n|)^2$；对 $n/2<m<n$，由 $1/\log(n/m)\le n/(n-m)$ 及 $2|c_nc_m|\le|c_n|^2+|c_m|^2$，总量 $\ll\sum n\log(2n)|c_n|^2$。用除数界、吸收对数，二者均 $\ll X^{2-2\sigma_0+1/50}=T^{99/100}$。故 $\int_{-U}^{U}|L(\sigma+it)|^2dt\ll U$，在以上实带一致（累加二倍区间）。

以 $2+it$ 为中心，令 $r_2=2-17/25$，任取 $2-9/13<r_1<r_2$。中心的 L 模由欧拉积一致下界，Jensen 控制内圆零重数的常数为 $1/\log(r_2/r_1)$。在 $|t|\le U+1$ 积分，外圆平均的 $\log^+|L|$ 用前述均方控制为 $O(U)$。每个 $9/13\le\beta<1, |\gamma|\le U$ 的零点，都在一段以 γ 为中心、长度仅依赖两半径的固定正长 t 区间进入内圆，故带重数的右尾为 $O(U)$。这项论证只用到明显右于 2/3 的具体边界，无需假设临界线上的零点比例。

## 权可随高度重选时，支集需要多宽

若 $W\ge0$，记对数支集直径 $D_W=B-A$。中心化的整函数 $F_W(s)=e^{-(A+B)s/2}M_W(s)/M_W(0)$ 满足 $F_W(0)=1$，且 $\log|F_W(s)|\le D_W|\Re s|/2$。Jensen 给出
$$
 \int_0^R n_W(r)\,dr/r\le D_W R/\pi,qquad n_W(r)\le eD_W r/\pi ,
$$
后式对外半径取 er。此界与非负权的形状及支集中心无关。若每个 T 选择一份 $W_T$，要消去 $D,1\le|\Im x|\le T$ 中全部算术极点，则对 $2\le r\le T$，半径 r 的权零点数至少为 $(12/\pi)r\log r-O(r)$：取高度至多 $\sqrt{r^2-1/4}$ 即已包含于圆内。代入积分得到
$$
                   D_{W_T}\ge12\log T-O(1).
$$
常数的双侧高度及 x 变量归一化与主定理相同。

反向，对任意有限个非实极点 $x_j=\beta_j+i\gamma_j$ 及所需重数 $p_j$，从非零非负环支光滑权开始，把其对数变量函数与正的两点测度 $\delta_0+e^{-h_j\beta_j}\delta_{h_j}$ 卷积 $p_j$ 次，其中 $h_j=\pi/|\gamma_j|$。Mellin 因子 $1+e^{h_j(s-\beta_j)}$ 在 $x_j$ 有简单零，卷积后仍是非负、非零、环支光滑权。支宽增加 $\sum_jp_j\pi/|\gamma_j|$。由于算术极点数 $O(U\log(2U))$，分部求和给出消去上述有限高度窗的可实现支宽 $O((\log T)^2)$。对 Q 的上界亦可采用有限阶目标的标准零点计数。实轴上的零点不能用非零非负权产生，此构造明确排除了高度不足 1 的点。若允许有符号或复权，以多项式 $P(-d/du)$ 作用于固定非零对数光滑权，就可乘上任意指定的有限零因子 $P(s)$ 且支集仍在原区间；要求实值时同时指定共轭根即可。上述必要和充分支宽界之间尚有一个对数因子。

## 原论文实际权的适用范围

原文的 $W_1$ 环支，$\widehat W_1(w)$ 为整函数。$M(z)$ 的被积函数是原环支 $W_0$ 经平面 Fourier 变换后的径向函数；由零处光滑、无穷处 Schwartz，原文只在 $\Re z>0$ 声明其 Mellin 积分全纯。取双留数后只出现 $\widehat W_1(1)>0$、$M(1/6)>0$ 和两个 ζ 留数，合成的常数 $c_S>0$。实际 x 变量的 Gaussian $e^{(x-5/6)^2}$ 与 $Z^{C(x)}$（实数 Z>0）无零，无须把高斯当作环支权或指数型整函数。一般补偿余项另有其指定高线上控制；在新低带上，对不同剩余行相加是否抵消没有从主行推出。[径向 Mellin 定义与正性](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L3762-L3803) · [主行与归一化](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L5515-L5555)

执行 `python -B verify.py` 重放有理端点、指数余量、1,296 组重数损失测试及正权有限消零器。在 $z=\exp(5(s-3\log(2)/5))$ 中，证书的正系数多项式 $(1+z)^3(1+z^2)^2(1+z^3)$ 在二阶、四阶、六阶本原单位根处的重数分别为 4、2、1。所选实部严格处于 D 内；这些是消零器的代数测试点。保存的输出见 [有限证书](certificate.json)。
