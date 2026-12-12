# 混合导子一端对任意系数的平方和界

沿用[正文](README.md)的 Eisenstein 标签。令 $p,q$ 平方自由、互素，$Np\asymp P,Nq\asymp Q$。设 $R=PQ,\ U=\max(P,Q),\ V=\min(P,Q)$，各长度至少为一。参数 $R$ 在本节表示总导子尺度。对支撑于 $Nn\asymp Y$ 的**任意复系数** $b_n$，有

$$
\begin{aligned}
 &\sum_{p,q}\left|\sum_n b_n\chi_p(n)\overline{\chi_q(n)}\right|^2\\
 &\quad\ll_\epsilon
 (RY)^\epsilon\left(
 Y+R\sqrt Y+R^{3/2} V^{1/2}+Y^{1/6}R^{3/2}V^{1/6}
 \right)\sum_n|b_n|^2 .
\end{aligned}
\tag{1}
$$

对 $n$ 无平方自由或除数界要求。可以在行中任意取子集。特别地，$P,Q\asymp Y^{1/3}$ 时为 $O_\epsilon(Y^{11/9+\epsilon}\sum|b_n|^2)$。若 $\log_Y P,\log_Y Q$ 均与 $1/3$ 相差至多 $1/200$，则上界可取 $O(Y^{5/4}\sum|b_n|^2)$。后者把四项的指数分别代入最大长度并选 $\epsilon=1/500$ 即得。与 $Y^{7/3}$ 比较时，凡 $\sum|b_n|^2\le Y^{1+o(1)}$ 均有固定幂节省。

## 1. 同号重合与异号重合

记 $\psi_{p,q}=\chi_p\overline{\chi_q}$。取固定光滑非负函数 $W$，紧支撑于正半轴，在 $n$ 的支撑上 $W(Nn/Y)\ge1$。以 $\sqrt{W(Nn/Y)}\psi_{p,q}(n)$ 作矩阵行，原系数除以 $\sqrt W$，在原支撑外置零。Gram 阵为

$$
T_{p,q;p',q'}=\sum_{n\equiv1\bmod3}W(Nn/Y)\psi_{p,q}(n)\overline{\psi_{p',q'}(n)} .
$$

只需界定其绝对行和。对角为 $O(Y)$，下设两行不同并固定第一行。记

$$
k=(p,p')(q,q'),\qquad j=(p,q')(q,p'),\qquad K=Nk,\ J=Nj.
$$

四个最大公因子两两互素。$k$ 上的指数相消，剩下 $(n,k)=1$。$j$ 上两次同向的三次符号相乘，指数为 $\pm2$，仍是非主特征。故去掉互素条件后是模

$$
 c=\frac{p q p' q'}{k^2j},\qquad C=Nc\asymp R^2/(K^2J)
$$

的本原非主三次特征 $\psi$。全部指数相消会迫使两行相同。上述四个因子在 $p,q$ 上只有 $(RY)^{o(1)}$ 种选择。固定它们后反演 $(n,k)=1$，每个 $m\mid k$ 写 $M=Nm,\ n=mx$，只余模一的行标量和

$$
 \sum_{x\equiv1\bmod3} W(MNx/Y)\psi(x).
$$

不妨 $P=U$，否则对整个原式取共轭后交换两组。固定 $q'$，共至多 $O(V)$ 个。写 $p'=(p,p')(q,p')p''$。由重合分配已固定，$\psi$ 随 $p''$ 变化的部分恰为 $\overline{\chi_{p''}}$。$p''$ 平方自由，范数在长度 $U'\ll U$ 的一层。

## 2. 频率和行分离

以下使用[冻结稿单组非对角 Gram 证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L149-L240)的 Poisson 计算。这里再列出依赖行的全部因子。设 $\lambda=\sqrt{-3}$，$\mathbf e(y)=\exp(2\pi i\operatorname{Tr}y)$。频率 $h\in\mathcal O$ 的有限变换为

$$
 \sum_{\substack{x\bmod3c\\x\equiv1\bmod3}}
 \psi(x)\mathbf e(xh/(3\lambda c))
 =\mathbf e(h/(3\lambda))\,\overline{\psi(h)}\,g(\psi),
 \qquad g(\psi)=\sum_{x\bmod c}\psi(x)\mathbf e(x/c).
$$

事实上写 $x=c+3s$，本原 Gauss 变换产生 $\psi(3\lambda)=1$，因为 $3\lambda=(-\lambda)^3$。故零频消失，$|g(\psi)|=\sqrt C$。变换振幅为 $O(Y/(M\sqrt C))$，自然频率范数尺度为

$$
 Z_0\asymp CM/Y\asymp R^2M/(K^2JY).
$$

在 $Nh\asymp Z$ 一层上，径向 Fourier 变换经固定比例的辅助截断，只通过 $Nh/Z$ 及 $Np''/U'$ 这两个实变量变化。两变量的 Mellin 变换有共同可积包络，任取 $A>0$，其质量为 $O_A((1+Z/Z_0)^{-A})$，由 Schwartz 衰减和分部积分得到。根数、导子大小的有界归一化及所得模一行因子均可提到频率和外。$\overline{\psi(h)}$ 的变动部分就是 $\chi_{p''}(h)$，其余有界系数不依赖 $p''$。将 $h$ 的单位与 $\lambda$ 的精确次数先行分层，抽出行标量后范数层只会缩短，层数付任意小幂。

此时用[冻结稿内变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L234-L245)。该输入的除数界施于**对偶频率**上的有界系数。对原始输入 $b_n$ 没有这样的要求。把 $p''$ 扩大到整个平方自由层，Minkowski 后，这一层对 $p''$ 平方和的上界为

$$
 \ll_{\epsilon,A}(RYZ)^\epsilon\,
 \frac{Y^2}{M^2 C}\,
 Z\{U'+Z+(U'Z)^{2/3}\}(1+Z/Z_0)^{-A}.
$$

各处 $C$ 可用同一固定比例的代表值。取平方根后加总二进层再平方，$Z_0<1$ 时仍可用快速尾衰减。重新选小幂，得到

$$
 \ll_\epsilon (RY)^\epsilon\,\frac{Y}{M}
 \{ U'+Z_0+(U'Z_0)^{2/3}\}
 \ll_\epsilon (RY)^\epsilon\,Y
 \{ U+R^2/Y+(UR^2/Y)^{2/3}\},
$$

因为 $M\le K$。这同时处理公因子大小的全部范围。

## 3. 回到行和

$k,j,m$ 和四种重合的分配总共只有除数级损失。加总 $q'$ 得

$$
 \sum_{(p',q')\ne(p,q)}|T_{p,q;p',q'}|^2
 \ll_\epsilon (RY)^\epsilon YV
 \{U+R^2/Y+(UR^2/Y)^{2/3}\}.
$$

非对角项数至多 $O(R)$。Cauchy 转为绝对行和，代入 $U=R/V$ 并加上对角，恰为 (1)。上述扩张只放大已分离的非负平方和，未将交叉重合误当作消失的导子。

当 $Q=1,\ P=Y$ 时 (1) 的最后一项达到 $Y^{5/3}$，并不给出第一端点所需的改进。第一端点的下界见[相位方向](obstruction.md)。
