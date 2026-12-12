# 单素元的角度、径向和量化误差

[色散能量界](dispersion.md) 在单素元支撑的端点还需要一个输入。固定 $0<\delta<1/2$。设

$$
 \beta_\pi=w_0(N\pi/B)
 \prod_{j=1}^{s}\varphi_j\left(
 m_j\frac{\arg\pi}{2\pi}+t_j\log(N\pi/B)+d_j
 \right)
$$

并在非素元上取零。这里复权 $w_0$ 支撑在固定正紧区间，各固定阶导数有统一对数幂界。$s$ 固定，$\varphi_j$ 是周期为一的逐点有界变差函数，上确界和全变差均有统一对数幂界。跳点可指定实际取值，变差计入该值。$m_j$ 为整数，$t_j,d_j$ 为实数，$|m_j|+|t_j|\le B^{1/2-\delta}$。若 $m_j=0$，要求 $|t_j|\ge1$ 或 $t_j=0$。后一种常数因子可吸入 $w_0$。在 $1+|u|\le B^{1/2-\delta}$ 时，此类系数满足 (4)。

## 单一角模的两个例外矩

记 $\Theta_\ell(b)=(b/|b|)^\ell$。先证，对任意固定 $\delta_1\in(0,1/2)$，存在 $\eta,h>0$，当 $(\log_Y P,\log_Y Q)$ 距 $(1,0)$ 或 $(1/3,1/3)$ 的各坐标至多 $h$，且 $Nv,Ne\le Y^h$，$v,e\ne0$，$1+|u|+|\ell|\le Y^{1/2-\delta_1}$ 时，有

$$
 \sum_{p,q}\left|\sum_{\pi,\ (\pi,e)=1}
 w_0(N\pi/Y)\Theta_\ell(\pi)(N\pi)^{iu}\chi_\pi(vpq^2)
 \right|^2\ll Y^{7/3-\eta}.
 \tag{7}
$$

行同 [双块矩](two_blocks.md)。冻结稿 [固定角模证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex#L440-L538) 的常数原可依赖 $\ell$，故须重做随高频变化的步骤。这里只用例外矩，不用高频素理想分布或整篇一阶矩的结论。

若不存在统一的 $h,\eta$，取它们趋零的反例序列，使 $Nv,Ne=Y^{o(1)}$，长度指数趋于某一中心，平方矩至少 $Y^{7/3-o(1)}$。换素元权为 $\Lambda/\log N$，素元幂的个数 $\ll Y^{1/2}\log Y$，行数至多 $Y^{1+o(1)}$，此项的二次矩 $\le Y^{2+o(1)}$。按 [短 Möbius 恒等式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L293-L350)，以 $Y'$ 为支撑上端，$M=\mu\,1_{N\le\sqrt{Y'}}$。在 $N\le Y'$ 上

$$
 \Lambda=(2M-M*M*1)*\log N .
$$

这是因为 $\mathbf 1_*-M*1$ 的卷积平方在此区间消失，$\mathbf 1_*$ 为卷积单位。全部相位与排除都乘法分配，$\Theta_\ell$ 在每个因子上仍是同一角模。插入范数光滑二进分割，将 $w_0/\log N$ 作 Mellin 分离。各阶导数只付对数幂，可截到 $Y^\epsilon$ 的附加移位并任取幂次控制尾部。所有移位对行共同，分割个数和积分总质量只需对数幂。因此有一个乘积的行二次矩仍至少为 $Y^{7/3-o(1)}$。固定 $\theta$ 满足 $1/2-\delta_1<\theta<1/2$，选充分小的 $\epsilon$，总高度加角阶 $\le Y^\theta$。

各因子的长度指数过子列收敛，和为一。若均小于一，则至少两项有正极限，将其中一项与其余项分为两块。此处已去掉素数支撑，直接用 [无平方自由限制的双块界](two_blocks.md) 得矛盾。若有一项的极限为一，因 $M$ 的长度至多 $O(Y^{1/2})$，该项一定是全理想光滑和，允许带对数。其他项的平凡界共 $Y^{o(1)}$。

### 完整和的统一对偶长度

固定 $3ve$ 上的行因子，移去缺失的 Euler 因子。这些选择和缩放因子的范数至多 $Y^{o(1)}$。具体地，令 $S$ 为 $3ve$ 的素因子集，固定 $p,q$ 在 $S$ 上的部分，记余下部分为 $p_0,q_0$。在 $S$ 外的有限特征由 $\chi_{p_0}\overline{\chi_{q_0}}$ 给出。补全到本原特征后，用 $S$ 上各缺失素因子的容斥移去额外项，行依赖的乘法因子绝对值至多一。$p_0q_0$ 仍有正幂范数，故特征非主。有限导子范数 $\mathcal D$ 在两类中至多分别为 $Y^{1+o(1)}$、$Y^{2/3+o(1)}$。主生成元的单位修正仅依赖模 $3$ 的类，角阶增加的有限导子整除 $(3)$。

于是只需估计 $Z=Y^{1+o(1)}$ 的全理想和

$$
 \sum_n W_1(Nn/Z)\Psi(n)(Nn)^{it},\qquad
 |t|+|\ell|\le Y^\theta .
$$

用 [Hecke 函数方程](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex#L42-L91)。令 $k=|\ell|/2$。Mellin 线移至 $z=-a+i\tau$，$a$ 为正整数。Gamma 比的模恰为

$$
 \left|\frac{\Gamma(1-z+it+k)}{\Gamma(z-it+k)}\right|
  =\prod_{j=0}^{2a}|k-a+j+i(\tau-t)|
  \ll_a(1+|\ell|+|\tau-t|)^{1+2a}.
$$

分母极点处按延拓取零。此式消去了可能依赖 $\ell$ 的 Stirling 常数。令 $\mathcal D_{\max}$ 为整组导子的上界。在此线上，范数 $J$ 层的绝对值由

$$
 \ll_a (\log Y)^{C_a}\sqrt{\mathcal D_{\max}}\,(1+|\ell|+|t|)
 \left(\frac{C\mathcal D_{\max}(1+|\ell|+|t|)^2}{ZJ}\right)^a
$$

控制，这里用对偶级数在 $1+a$ 绝对收敛和 $\widetilde W_1$ 的快速衰减。取充分大的固定 $a$，可为所有行使用同一截断

$$
 J\ll Y^\epsilon\mathcal D_{\max}(1+|\ell|+|t|)^2/Z
$$

且尾部任意幂小。移回每个保留的有限层到 $\Re z=1/2$，分子最左极点在 $1+k$，不越极点。根数、导子相位和 Gamma 比的模均为一，振幅 $\sqrt{Z/J}$。移位 $\tau$ 的共同 $L^1$ 包络由 $|\widetilde W_1(1/2+i\tau)|$ 给出，质量至多对数幂。对偶的 $\Theta_{-\ell}$ 放在共用系数内。若本原特征在 $\lambda=\sqrt{-3}$ 无分歧，按精确 $\lambda$ 次数分层，将 $\overline\Psi(\lambda)^j$ 留作行标量，其余论证在与 $3$ 互素的主生成元上进行。分层只会缩短多项式且不增振幅。

第一类先固定 $q$，再固定小部分。在 $J\le Y^{2\theta+\epsilon+o(1)}$ 上，内变量扩张大筛与振幅平方的乘积至多

$$
 Y^{1+o(1)+O(\epsilon)}\{Y+J+(YJ)^{2/3}\}.
$$

令可选的 $\epsilon$ 趋零，上指数至多 $\max(2,1+2\theta,5/3+4\theta/3)<7/3$。第二类直接用振幅乘以长度，得到每行 $\ll Y^{1/3+\theta+o(1)+O(\epsilon)}$，平方和上指数至多 $4/3+2\theta<7/3$。上述严格间隙可先固定，再选截断和大筛损失。两种极限均矛盾，证毕 (7)。

## 有界变差与格点上的跳点

将素元先扩大到范数 $\asymp B$ 的整个 Eisenstein 格，写
$x(z)=m\arg(z)/(2\pi)+t\log(Nz/B)+d\bmod1$，其中 $m,t$ 如本节开头的单一因子且不同时为零。任意长度 $h\le1$ 的闭圆弧 $I$ 满足

$$
 \#\{z:x(z)\in I\}\ll Bh+(1+|m|+|t|)\sqrt B .
 \tag{8}
$$

当 $m\ne0$，固定半径时角变量恰有比例 $h$。边界有两组各 $|m|$ 条曲线，参数取半径 $r$，角导数绝对值为 $4\pi|t|/(|m|r)$，故总长 $O((|m|+|t|)\sqrt B)$，另加两条环边。当 $m=0$ 时 $|t|\ge1$，对数半径在固定区间内至多 $O(1+|t|)$ 段，弧的原像总长度 $O(h)$，边界由相应圆周组成。以格子基本域覆盖，误差由边界的固定宽度邻域控制，每条曲线分割成单位长度段即得 (8)。闭弧长零也包含在内。

对周期 BV 函数 $\varphi$，取其变差测度，跳点质量包含实际取值与左右极限的两段差。于是距离为 $|v|\le1/2$ 的两值之差的模受所经闭弧上的变差控制。交换求和与变差积分，用 (8) 得

$$
 \sum_{Nz\asymp B}|\varphi(x(z))-\varphi(x(z)-v)|^2
 \ll L^C\{B|v|+(1+|m|+|t|)\sqrt B\}.
$$

令 $R=\lfloor B^{\delta/4}\rfloor$。以非负、积分为一的 Fejér 核 $K_R$ 平滑，使用 Jensen 及 $\int_{-1/2}^{1/2}|v|K_R(v)\,dv\ll \log(2R)/R$，得单因子的系数平方误差 $\ll B^{1-\kappa_1}$，可取 $\kappa_1=\delta/8$。对固定个因子望远镜展开，所有上确界和光滑权只付对数幂，仍可取该 $\kappa_1$。

各 BV 函数的 Fourier 系数在非零模式 $j$ 上 $\ll L^C/|j|$，平滑乘积的系数绝对值之和至多对数幂。展开后角阶与范数总高度之和 $\le B^{1/2-\delta/2}$，故可在大导子处用 (7)，预留固定间隙给额外 Mellin 移位。对整个平滑系数用 (4) 的证明，保留其合并能量。差额用外变量大筛，其平方和至多

$$
 \ll_\epsilon X^\epsilon
 \{A+(AB)^{2/3}+A^{1/3}B\}B^{1-\kappa_1}
 \ll_\epsilon\mathcal Q X^\epsilon B^{-\kappa_1}.
$$

因 $H\gg1,\ A\gg B$，最后一步成立。素元支撑上 $w(b)$ 有界，故平滑后 $D_w$ 至多原值两倍加 $O(B^{1-\kappa_1})$。选择小 $\epsilon$ 即得所称 (4)。若和中另有双块，仍可先在素元支撑上单独估计该误差，再对合并系数使用 (4)。
