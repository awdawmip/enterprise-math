# 逐阶负方向的增长率

用[主文第 2 节](README.md)的空间、范数和 $s_k,b_k$。以下的复向量空间均按复维数计。

## 1. 形式域上逐点取值的求和界

写 $z_\rho=\gamma-i(\beta-1/2)$，$F(z)=\int f(x)e^{izx}dx$。若 $0<u\le1/2$，则对 $f\in\mathcal V_L$，
$$
 \sum_{|\beta-1/2|\le u}|F(z_\rho)|^2
 \ \ll\ u^{-2}e^{2uL}\|f\|_D^2 . \tag{1}
$$
取固定非负光滑函数 $\varphi$，支撑于 $[-1,1]$，积分为 1。令 $\psi_L=\mathbf1_{[-L-1,L+1]}*\varphi$，则 $f=f\psi_L$。在 $|\Im z|\le u$ 上
$$
 |\widehat\psi_L(z)|\ll
 \frac{e^{uL}}{u(1+|\Re z|^2)}.
$$
这是用 $\int_{-L-1}^{L+1}e^{u|x|}dx\le2e^{u(L+1)}/u$，再用光滑因子在固定复带上的快速衰减。卷积表示
$F(z)=\int F(t)\widehat\psi_L(z-t)\,dt/(2\pi)$
在该带由 $L^2$ 配对得到。带权 Cauchy–Schwarz 给
$$
 |F(z_\rho)|^2\ll u^{-2}e^{2uL}
        \int_{\mathbb R}\frac{|F(t)|^2}{1+(\gamma-t)^2}\,dt.
$$
由[加权零点计数 (1)](../weil_local/count.md)，核之和 $\ll\log(2+|t|)$，即证 (1)。

用 $u=1/2$ 可知零点取值在固定窗上定义从 $\mathcal V_L$ 到 $\ell^2$ 的有界算子。[原证书第 6 节](../weil/README.md)的稠密性延拓于是允许在整个形式域上用绝对收敛的和
$$
 Q(f)=\sum_{\beta=1/2}|F(\gamma)|^2+
 \sum_{(\sigma,\gamma)\in\mathcal Z_+}
        2m_{\sigma,\gamma}\Re\big(F(\gamma-i\sigma)
                     \overline{F(\gamma+i\sigma)}\big). \tag{2}
$$
第一项计重数，第二项的 $m_{\sigma,\gamma}$ 为该点的重数。反射 $\rho\mapsto1-\bar\rho$ 配对时重数相等。几何侧所有极项和平移项已包含在这一恒等式中。

## 2. 方向数及上界

每个 $\mathcal Z_+$ 中的点至多贡献一个复负方向。事实上，对它施加一个线性条件 $F(\gamma-i\sigma)=F(\gamma+i\sigma)$ 就使对应项非负，重数只改变系数。若 $s_k=0$，便不足 $k$ 个这样的点，故 $b_k(L)=0$。若 $s_k>0$，偏离量严格超过 $s_k$ 的不同点至多 $k-1$ 个。在任意 $k$ 维子空间中可同时满足这些线性条件并保持 $f\ne0$。其余项用 $2|ab|\le |a|^2+|b|^2$ 及 (1)，得到
$$
 b_k(L)\ll s_k^{-2}e^{2s_kL}. \tag{3}
$$
此式对两种范数都成立，因 $\|f\|_D\ll\|f\|_1$。

固定 $L$ 时 $n_-(L)$ 总是有限。由 Stirling 公式，伽马因子减去 $\log(2+|t|)$ 有界。有限平移与极项可用 $C_L\|f\|_2^2$ 控制，故
$$
 Q(f)\ge\|f\|_D^2-C_L\|f\|_2^2.
$$
$\mathcal V_L\to L^2$ 的嵌入紧。事实上在 $|t|\le R$ 上作傅里叶限制时，物理窗和频率窗均有限，算子核平方可积，故该限制算子紧。其余频率在单位球上的平方范数统一至多为 $1/\log(2+R)$。用有限秩算子依算子范数逼近嵌入，取误差小于 $(1+C_L)^{-1/2}$，则 $Q$ 在该有限秩算子的核上非负。最后，任意有限维严格负子空间的一组基可在形式范数下同时逼近为开窗内的光滑紧支撑函数，负定性由有限矩阵连续性保留。因此两个空间及光滑核心的方向数相同。

## 3. 负子空间的构造

固定任意 $k$ 个不同点 $(\sigma_j,\gamma_j)\in\mathcal Z_+$，记 $s_0=\min_j\sigma_j>0$。下面证明，对两种范数都有
$$
 b_k(L)\ge
 \exp\!\left(2s_0L-O\big(\sqrt{L\log L}\big)\right). \tag{4}
$$
此处的常数及起点允许依赖选定的有限组。取
$$
 R=\sqrt{L/\log L},\qquad n=\lceil L\rceil,\qquad b=16/R,\qquad
 \ell=nb=O(\sqrt{L\log L}).
$$
令 $\mathcal S$ 为 $|\Im\rho|\le R$ 对应的不同频点 $z_\rho$ 的集合。其大小 $d\ll R\log R$ 由单位长度的零点计数得到。取 $L$ 充分大，使 $n>d+4,\ \ell<L$ 且 $\mathcal S$ 含所有选定的 $w_j=\gamma_j-i\sigma_j$ 和 $\bar w_j$。

对这些目标点中的每个 $w$，记 $s(w)=|\Im w|$，$\varepsilon_w=-\operatorname{sgn}(\Im w)$。定义
$$
 \begin{aligned}
 P_w(z)&=\prod_{\xi\in\mathcal S,\ \xi\ne w}\frac{z-\xi}{w-\xi},\\
 \Phi_w(z)&=e^{i\varepsilon_w(L-\ell)(z-w)}
 P_w(z)\left(\frac{\sin(b(z-w))}{b(z-w)}\right)^n .
 \end{aligned}
$$
采用可去奇点处的连续值，则 $\Phi_w$ 在 $\mathcal S$ 上恰为点 $w$ 的示性函数。正弦商幂是 $n$ 重卷积的变换，各因子在 $[-b,b]$ 上为均匀密度乘 $e^{-iwx}$。取分布导数对应多项式，最后的平移把支撑放在 $[\varepsilon_w(L-\ell)-\ell,\varepsilon_w(L-\ell)+\ell]$。实轴上衰减次数至少 $n-d+1$，所以反变换为零延拓后仍属 $H^1$ 的函数，且支撑在 $[-L,L]$。

对 $z=t+iy,\ |y|\le1/2$，有
$$
 |P_w(z)|\le \exp(O_w(R\log R))\max(1,|t|/R)^{d-1}. \tag{5}
$$
事实上各分子至多 $4\max(R,|t|)$。除去依赖 $w$ 的有限多个频点，分母至少为 $|\Re\xi|/2$，所以余下乘积扣除所示的 $t$ 因子后，对数至多为
$$
 O_w(\log R)+
 \sum_{1\le|\gamma|\le R}\log(8R/|\gamma|)\ll_w R\log R .
$$
最后一步利用计数 $N(T)\ll T\log(2+T)$ 作分部求和。有限多个点中允许间距极小，它们的代价只进入固定常数。

当 $|t|\le R$，正弦商幂模长至多为 $e^\ell$。当 $|t|>R$，有 $|t-\Re w|\ge |t|/2$ 及 $e^b\le2$，故正弦商幂模长至多为 $(R/(4|t|))^n$。指数平移因子模长至多为 $e^{(|y|-s(w))(L-\ell)}$。合并 (5) 得
$$
 |\Phi_w(t+iy)|\le e^{(|y|-s(w))L+O(\sqrt{L\log L})}
 \begin{cases}
  1,& |t|\le R,\\
  4^{-n}(R/|t|)^{n-d+1},& |t|>R .
 \end{cases} \tag{6}
$$

令 $F=\sum_{j=1}^k c_j(\Phi_{w_j}-\Phi_{\bar w_j})$，$f$ 为其反变换，$\sum |c_j|^2=1$。由插值，这些反变换张成 $k$ 维空间。(6) 在实轴积分，乘权 $1+t^2$ 所带来的 $O(R^3)$ 因子可吸收。得到
$$
 \|f\|_D^2+\|f\|_1^2\le\exp\!\left(-2s_0L+O(\sqrt{L\log L})\right).
$$
由 (6) 和 $\sum_{|\gamma|>1}\gamma^{-2}<9$，$|\gamma|>R$ 的零点项绝对值和至多为
$$
 O_k(R^2)\exp\big(L-2n\log4+O(\sqrt{L\log L})\big)=o(1).
$$
这里估计 $\sum |F(z_\rho)|^2$ 即可，因反射保重数。其余点的贡献恰是 $-2\sum_j m_{\sigma_j,\gamma_j}|c_j|^2\le-2$，所以最终 $Q(f)\le-1$，且上述各界对单位系数向量一致。得 (4)。

## 4. 极限

当 $s_k>0$ 时，对任意 $s'<s_k$、$s'>0$ 可先选固定的 $k$ 个不同点使 $s_0\ge s'$，再令 $L\to\infty$。由 (3)、(4) 并令 $s'\uparrow s_k$ 即得[主文 (2)](README.md)。没有假定第 $k$ 大值存在。每组 $k$ 个点最终都能给出 $k$ 个负方向，反向的总数上界则由第 2 节给出。因窗包含关系使方向数单调，极限正是 $\#\mathcal Z_+$。
