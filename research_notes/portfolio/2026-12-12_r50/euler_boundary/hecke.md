# 所需的角型 Hecke 一致估计

沿用 [主行的符号](divisor.md)。令 $m$ 为有限特征 $\eta$ 在素于 $S$ 的分式理想群上的阶，$\mu_m$ 为其像。对整数 $j$ 与 $0\le r<m$，考虑
$\chi=\alpha^{6j}\eta^r$。在此记号中 $\alpha$ 按理想生成元取角，六次幂使其不依赖单位。以下只用经典 Hecke 延拓和函数方程作为 $L$ 函数的解析输入。具体采用单位化原始 $L$ 函数，其完备式为
$$
 \Lambda(s,\chi)=A_\chi^s\Gamma(s+3|j|)L(s,\chi).
$$
忽略不影响函数方程的常数，$A_\chi=\sqrt{|d_F|N\mathfrak f_\chi}/(2\pi)$，$\mathfrak f_\chi$ 为有限导子。完备式具有 $s\leftrightarrow 1-s$ 与对偶特征的函数方程，根数模一，除主特征在 $0,1$ 的极点外为有限阶整函数。这里有限导子只在有限集合内变化，$\chi$ 主当且仅当 $j=r=0$。这些是虚二次域 Hecke 特征的标准定理，可用 Tate 论文 *Fourier analysis in number fields and Hecke's zeta-functions* 中的局部因子与全局函数方程。以下给出所有随 $j$ 变化的估计，避免把逐特征常数用于无限族。

## 单位高窗及无零区域

写 $d_\chi=\mathbf1_{\chi=1}$，$f(s)=(s-1)^{d_\chi}L(s,\chi)$，$U=3+|j|+|\tau|$。在 $\Re s=2$，欧拉积给 $1/\zeta_F(2)\le |L(s,\chi)|\le\zeta_F(2)$。在 $\Re s=-1$，函数方程中 $\Gamma$ 比的模为
$$
 |(3|j|-1+it)(3|j|+it)(3|j|+1+it)|,\quad t=\Im s,
$$
由递推或其连续边值得到。因此对 $f(s)/(3+|j|+s)^4$ 在这两线间应用带形 Phragmén–Lindelöf 原理，得
$|f(s)|\ll (3+|j|+|t|)^4$，并由右侧欧拉积可延至 $\Re s\le5$ 的同一实带。每个 $j$ 的有限阶增长足以用该原理，两边界常数一致。

在 $s_0=2+i\tau$ 处 $|f(s_0)|\gg1$。外半径 $3$、内半径 $5/2$ 的 Jensen 公式给内盘总零点重数 $O(\log U)$。特别地，$0\le\Re s\le1,\ |\Im s-\tau|\le1$ 内有相同上界。且当 $|s-s_0|\le3/2$，
$$
 -\frac{L'}L(s,\chi)=\frac{d_\chi}{s-1}
   -\sum_{|\rho-s_0|<R}\frac1{s-\rho}+O(\log U),\qquad
 9/4<R<5/2,                                                        \tag{4}
$$
其中 $R$ 任取使圆周无零，$\rho$ 为 $f$ 的零点并计重。事实上，在以 $s_0$ 为原点的 $R$ 盘内除去这些零点的 Blaschke 因子。商无零，模在边界上不变，在中心不减。商除以中心值后取在中心为零的对数，实部上界 $O(\log U)$。由 Borel–Carathéodory 及 Cauchy 估计，在半径 $3/2$ 内导数也为 $O(\log U)$。每个 Blaschke 因子的对数导数除去显示的极项后为 $O(1)$。这就给出 (4)。

记 $D_\chi=-(L^S)'/L^S$。在 $\Re s\ge3/4$，删素因子只使 (4) 增加 $O_S(1)$。对 $\sigma>1$，由 $3+4\cos v+\cos(2v)\ge0$ 逐素幂得
$$
 3D_1(\sigma)+4\Re D_\chi(\sigma+i\tau)
          +\Re D_{\chi^2}(\sigma+2i\tau)\ge0 .
$$
当 $j\ne0$ 或 $|\tau|\ge1$，后二项若有主特征极项也一致有界。因无 $\Re s>1$ 的零点，(4) 中各负的零点项实部非正。若有零点 $\beta+i\tau,\ \beta\ge3/4$，则
$$
 \frac4{\sigma-\beta}\le\frac3{\sigma-1}+C\log U
 \quad(1<\sigma\le3/2).
$$
取 $\sigma=1+\epsilon/\log U$ 和固定足够小的 $\epsilon>0$，即排除 $\beta\ge1-\epsilon/(10\log U)$。

余下的 $j=0,|\tau|\le1$ 只涉有限多个特征。$\tau\ne0$ 或非主特征且 $\chi^2\ne1$ 时同样令 $\sigma\downarrow1$ 逐点排除线上的零点。主特征在 $1$ 有简单极点。若非主实特征在 $1$ 有零，则 $\zeta_F(s)L(s,\chi)$ 整，按理想展开的系数非负，且每个平方理想的系数至少 $1$。在 $2$ 处展开为 $2-s$ 的幂级数，非负性使得代入 $s=1/2$ 可交换求和。这将给出有限值却至少含发散的 $\zeta_F(1)$，矛盾。故由紧性配合以上估计，存在 $c>0$，对所有 $j,r$ 有
$$
 L^S(s,\chi)\ \text{无零于}\quad
 \Re s\ge1-\frac{c}{\log(3+|j|+|\Im s|)}.
$$
再缩小 $c$，则这个区域中 $3/4\le\Re s\le 2$ 处有
$$
 D_\chi(s)-\frac{d_\chi}{s-1}
       \ll_{\eta,S} \log^2(3+|j|+|\Im s|).                           \tag{5}
$$
这由 (4) 得到，因为每个邻近零点至少相距常数倍的 $1/\log U$，半径 $5/2$ 内把 $U$ 换成相邻高度的值只需固定常数。这里的 $c$ 可依赖固定有限特征，未求其有效数值。

## 可变角频率的素理想和

以下 $Y$ 足够大，$T=\exp(\sqrt{\log Y})$，$|j|\le T$。设 $D_\chi(s)=\sum_n a(n)n^{-s}$ 于右半平面。取 $b=1+1/\log Y$，以线性权的 Mellin 反演得
$$
 \sum_{n\le Y}a(n)(Y-n)
 =\frac1{2\pi i}\int_{b-i\infty}^{b+i\infty}
         D_\chi(s)\frac{Y^{s+1}}{s(s+1)}\,ds .
$$
绝对值用 $D_1(b)\ll\log Y$，故截至高度 $T$ 代价 $O(Y^2\log Y/T)$。将线移至 $1-c/\log(3+2T)$，只可能取得留数 $d_\chi Y^2/2$。由 (5)，水平边贡献 $O(Y^2(\log T)^2/T^2)$，新竖边贡献
$O(Y^2(\log T)^2\exp(-c\log Y/\log(3+2T)))$。故余项合计 $O(Y^2 e^{-c_1\sqrt{\log Y}})$，$c_1>0$。

令 $h=Y e^{-c_1\sqrt{\log Y}/3}$，对 $Y+h$ 和 $Y$ 取差再除 $h$。对固定 $n$，若 $a(n)\ne0$，则 $n$ 是有理素数的幂，至多两个素理想幂可贡献，故 $|a(n)|\le2\log n$。短段截断的损失至多 $O((h+1)\log(2Y))$。去除二次及以上素理想幂再损失 $O(\sqrt Y\log^2 Y)$，从而一致得到
$$
 \sum_{\substack{p\notin S\\Q\le Y}}\chi(p)\log Q
       =d_\chi Y+O\big(Y e^{-c_2\sqrt{\log Y}}\big)                 \tag{6}
$$
及某个 $c_2>0$。

## 每个余类中的角扇形

每个素理想给六个角 $\phi=\arg(\alpha\omega)$，其中 $\omega^6=1$。对 $\nu\in\mu_m$、任意圆弧 $I$ 及任意端点约定，存在 $c_3>0$ 使
$$
 \#\{(p,\omega):p\notin S,\ Q\le Y,\ \eta(p)=\nu,\ \phi\in I\}
 =
 \frac6m\frac{|I|}{2\pi}\int_2^Y\frac{dy}{\log y}
       +O_{\eta,S}(Y e^{-c_3\sqrt{\log Y}}).                        \tag{7}
$$
先按 $\log Q$ 加权，对 $\eta(p)=\nu$ 用有限 Fourier 展开。角频率不是 $6$ 的倍数时对 $\omega$ 求和为零，其余频率 $6j$ 由 (6) 控制。应用经典 Erdős–Turán 圆周差异不等式，对正测度 $\mu$、截断 $H$，任意圆弧的误差至多常数倍
$$
 \mu(\mathbf T)/H+\sum_{1\le n\le H}|\widehat\mu(n)|/n .
$$
该形式由等权有限点集版复制有理权再取极限即得。取 $H=\lfloor\exp(\min(c_2/2,1/2)\sqrt{\log Y})\rfloor$，即得加权式。最后分部求和并缩小指数常数得到 (7)。弧端点的质量亦可用长度趋零的弧控制。
