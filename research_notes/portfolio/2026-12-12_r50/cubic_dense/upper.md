# 任意平方自由输入的无小幂损失上界

用[正文](README.md)记号，$B^{1+\delta}\le A\le B^2$，$H=B^2/A\ge1$，$R=(AB)^{2/3}$。本节对 $a$ 不要求平方自由。关键是在按公因子拆分后，先按剩余输入的素因子调整小导子估计，最后再对每个原输入标签合并。全程不要求坐标有除数界。

取固定 $0<\theta<\min(\delta/100,1/1000)$。文中 $B^\epsilon$ 代表可取任意小正指数的损失，固定节省处再吸收。所有长度都是范数长度，二进分割中保留固定比例常数。以下用[冻结稿普通大筛、三次大筛及外变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L196)及[扩张式的准确范围](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L234-L257)。用到的外变量估计为
$$
 \sum_{Ny\asymp J}\left|\sum_{Nn\asymp Z} c_n\chi_n(y)\right|^2
   \ll_\epsilon B^\epsilon
       \{J+(JZ)^{2/3}+J^{1/3}Z\}\sum_n|c_n|^2 .                           \tag{4}
$$
内系数只须平方自由，$y$ 可走全格非零元。

## 1. 小导子的加权估计

对主素元 $\rho$ 记 $x=N\rho$，设
$$
 g_\rho=\begin{cases}
 (1-x^{-1/6}-x^{-1/3}-x^{-5/6})^{-1},&x\ge64,\\
 1,&x<64 ,
 \end{cases}\qquad
 g(n)=\prod_{\rho\mid n}g_\rho .
$$
所有因子均为正且不小于 1。在 $B^{1-2\theta}\le Z\ll B$，任意主生成元系数 $c_n$ 支撑在 $Nn\asymp Z$ 上时，
$$
    \sum_{\substack{t\in\mathcal T\\Nt\le B^\theta}}
          \left|\sum_n c_n\chi_n(t)\right|^2
       \ll Z\sum_n |c_n|^2/g(n).                                         \tag{5}
$$
$\mathcal T$ 为无立方因子的主生成元，含 1。此处允许任意固定共同列扭转，模至多 1。

**证明。** 取固定光滑非负范数权 $W_0$ 在所需区间大于等于 1。考察行 $\sqrt{W_0(Nn/Z)g(n)}\,\chi_n(t)$，输入除以相同平方根再补零。按 $g(n)=\sum_{d\mid n}h(d)$ 展开，$h$ 只支撑在平方自由元上，$h(d)=\prod_{\rho\mid d}(g_\rho-1)\ll_\epsilon(Nd)^{-1/6+\epsilon}$。这由逐素元 $g_\rho-1=O(x^{-1/6})$ 和吸收有限个小素元得到。对角至多 $O(Z\sum_d h(d)/Nd)=O(Z)$。

两不同 $t,t'$ 的商特征在模 $3tt'$ 的主生成元剩余类上总和为零。由互反，至少有一个素元的指数不同，给出非主局部特征。固定 $d$ 后若击中任一模因子则为零，否则只多一个模一因子。在 $n=dk$ 上按类计格点，面积项消失，误差 $\ll B^{2\theta}+B^\theta\sqrt{Z/Nd}$。乘 $h(d)$ 对 $Nd\ll Z$ 求和，至多 $O_\epsilon(B^{2\theta}Z^{5/6+\epsilon})$。每行有 $O(B^\theta)$ 项，绝对行和 $\ll Z$。由对偶得 (5)。

**合并恒等式。** 往后将出现平方自由 $f,l$，满足 $fl\mid b$，另有 $m\mid f$。记 $F=Nf,\ V=Nl,\ M=Nm$。对任意平方自由 $b$，
$$
 \sum_{fl\mid b}\sum_{m\mid f}
  \frac{F^{-2/3}M^{-2/3} V^{-1}}{g(b/(fl))}
                          F^{1/2}V^{2/3}\ \ll 1.                         \tag{6}
$$
各素元在 $b/(fl),l,f/m,m$ 中四选一，局部和为
$g_\rho^{-1}+x^{-1/3}+x^{-1/6}+x^{-5/6}$。当 $x\ge64$ 时恰为一，其余只有有限多个，故得 (6)。保留的额外因子 $F^{1/2}V^{2/3}$ 将控制截断误差。

## 2. 对角、公因子和形式延拓

写 $D=\sum_b|\beta_b|^2$，并令 $D_e=\sum_{e\mid b}|\beta_b|^2$。对角贡献至多 $O(AD)$。非对角写 $b_i=fp_i,\ f=(b_1,b_2)$。$p_1,p_2$ 平方自由且互素，与 $f$ 互素。从 $a$ 中反演 $(a,f)=1$，标签 $m\mid f$。由[冻结稿非对角 Poisson 式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L167-L213)取其行平方因子 $d=1$，乘 $\beta_{fp_1}\overline{\beta_{fp_2}}$ 的核为
$$
 \sum_{m\mid f}
 \frac{\mu(m)A}{9M\sqrt{Np_1 Np_2}}
 \sum_{0\ne y\in\mathcal O}
 e^{2\pi i\operatorname{Tr}(y/(3\lambda))}
 \widehat W\left(\frac{y\sqrt A}{3\lambda\sqrt M\,p_1p_2}\right)
 \chi_{p_1}\big(y/(fm)\big)\overline{\chi_{p_2}\big(y/(fm)\big)}.          \tag{7}
$$
分母表示剩余类中的逆。$W$ 径向，$\widehat W$ 用冻结稿的迹 Fourier 规范。自然频率尺度为 $H'=HM/F^2$。

先去掉 $F>B^\theta$。若 $H<B^{\theta/2}$，则 $H'\le B^{-\theta/2}$，(7) 的全部非零频率处于快速衰减尾部，逐对求和也足够。若 $H\ge B^{\theta/2}$，在原平方中对 $1_{N(b_1,b_2)> B^\theta}$ 作因子反演，分成 $e\mid b_1,b_2$，系数至多 $\tau(e)$ 且 $E=Ne>B^\theta$。去掉共同特征的模平方不放大正平方。写 $b=e n$，把 $G(b)$ 放入输入，用 (4)，并另扣对角。每个 $e$ 在未乘反演系数前至多
$$
  \ll_\epsilon B^\epsilon
            \{A+R E^{-2/3}+A^{1/3}B/E\}D_e .
$$
相对 $R$，三项为 $H^{-1/3}, E^{-2/3},(B/A)^{1/3}/E$。又 $\sum_e\tau(e)D_e\ll_\epsilon B^\epsilon D$，因此总量 $\ll R B^{-\kappa}D$，$\kappa>0$。这些反演和 (7) 的恒等式都只用有限和或绝对收敛和。

余下 $F\le B^\theta$，$p_i$ 均非平凡。把 (7) 右侧形式延拓到任意 $p_i$，用 $\sum_{l\mid(p_1,p_2)}\mu(l)$ 恢复互素限制。这一步只延拓已写出的核，没有对非互素对套用原 Poisson 等式。令 $p_i=l n_i$，$Z=B/(FV)$，非空时 $Z\gg1$，必要时放大到 1。

## 3. 大的 $V$ 或大的三次类

按 $Ny\asymp J$ 分层，$k=J/H'$。核对 $Nn_1/Z,Nn_2/Z$ 作两变量 Mellin 分离，如[单素元全行证明第 2 节](../cubic_spectrum/poisson.md)。光滑截断在支撑上等于一。径向性及分部积分保证 Mellin 移位 $u_1,u_2$ 的共同包络对任意 $K$ 至多为
$$
        C_K\frac{AF}{MB}(1+k)^{-K}
                            (1+|u_1|+|u_2|)^{-K}.
$$
以两侧绝对值平方的平均控制乘积。剩下的是
$$
       \sum_{Ny\asymp J}\left|\sum_{Nn\asymp Z}c_n\chi_n(y)\right|^2,
       \qquad |c_n|\le|\beta_{fln}|.
$$
$y$ 上的共同因子绝对值至多一。$k>B^\epsilon$ 的尾部可取 $K$ 足够大用平凡界处理。

若 $V>B^\theta$，用 (4)。乘 $AF/(MB)$，除以 $R D_{fl}$，三个因子除去任意小幂后依次为
$$
  \frac{B k}{RF},\qquad
  k^{2/3}(B/A)^{1/3}F^{-1}M^{-1/3}V^{-2/3},\qquad
  k^{1/3}F^{-2/3}M^{-2/3}V^{-1}.
$$
$B/R\le B^{-1/3}$，其余各有 $V$ 的负幂。$k$ 上带快速衰减，各个正幂对二进层可和。对 $f,l,m$ 恢复时，$\sum_{f,l}\tau(f)D_{fl}\ll_\epsilon B^\epsilon D$，故有固定幂节省。

对 $V\le B^\theta$ 写
$$
           y=\zeta\lambda^{i+3r}t j^3,\qquad
 t=pq^2\in\mathcal T,\quad j\text{ 主生成元},\quad
 i\in\{0,1,2\},\quad r\ge0,\quad\zeta\in\mathcal O^\times .
$$
令 $Np\asymp P,Nq\asymp Q$。对固定 $r,j,\zeta,i$，把 $(n,j)=1$ 的排除放进共同系数，故不要求输入粗糙。每层恢复 $r,j$ 至多付 $O((J/(PQ^2))^{1/3})$。若 $Nt>B^\theta$，有
$$
  \sum_{p,q}\left|\sum_n c'_n\chi_n(pq^2)\right|^2
       \ll B^{-\sigma} Z (P Q^2)^{1/3}D_{fl},\qquad |c'_n|\le|\beta_{fln}|,
                                                                            \tag{8}
$$
其中 $\sigma>0$ 固定，$p,q$ 取互素平方自由对。理由是
$B^\theta\ll PQ^2\ll J\ll B^{1-\delta+\epsilon}$，$Z\ge B^{1-2\theta}$，故 $\log_Z(PQ^2)$ 落在 $(0,1)$ 的一个固定紧子区间内。照[同文式 (6)](../cubic_spectrum/poisson.md)的证明，若 $\log_Z P,\log_Z Q$ 的极限不同，固定短者用平方自由三次大筛，三个相对指数都严格为负。若极限同为 $w$，普通大筛给 $-w,3w-1$，也都严格为负。这里 (8) 的输入仍然平方自由，无需内变量扩张。乘回 $r,j$ 个数，恰为 (4) 第三项多省一个固定幂。求和后仍保留节省。

## 4. 余下频率

现有 $F,V,Nt\le B^\theta$。固定 $r,j,\zeta,i$，以 (5) 控制全部 $Nt\le B^\theta$，无须分层 $P,Q$。单个标签 $t$ 与允许的 $j$ 可能相关，先把非负的 $t$ 平方和扩大即可。$r,j$ 共同至多 $O(J^{1/3})$ 种。由
$$
       \frac{AF}{MB}J^{1/3}Z
         = R\,k^{1/3} F^{-2/3} M^{-2/3} V^{-1},
$$
移位与频率层求和后，总贡献至多
$$
   C R\sum_{f,l}\sum_{m\mid f} F^{-2/3} M^{-2/3} V^{-1}
                          \sum_n |\beta_{fln}|^2/g(n)
          \ll R D .
$$
最后一步逐个 $b=fln$ 用 (6)。得到无任意小幂损失的全行上界。

### 后续提取主项时的使用顺序

当 $H\ge B^\delta$，原对角亦省固定幂。对 $Nt>B^\theta$ 的部分，先如第 3 节反演 $l$，$V>B^\theta$ 的估计可直接限制在此 $y$ 子集上。故总平方等于 (7) 中 $F,Nt\le B^\theta$ 的**原互素对**之和，误差 $O(R B^{-\kappa}D)$。这使[有符号主项](kernel.md)可以先在真正互素的 $p_1,p_2$ 上计算立方因子带来的局部密度，稍后再反演 $l$。
