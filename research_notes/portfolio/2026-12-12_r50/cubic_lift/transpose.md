# 短边平方自由，长边素元上的消去

取 $0<\gamma<1/400$，$h_0,\sigma_0>0$ 固定，$X$ 充分大。$a_\pi$ 是 $X\le N\pi\le2X$ 的主素元层上的任意系数，$\|a\|_2\le1$。假设对**所有**非零 $v\in\mathcal O$、$Nv\le X^{h_0}$ 有
$$
 \left|\left\langle a,\
          (N\pi/X)^{-1/6}\overline{G(\pi)}\chi_\pi(v)\right\rangle\right|
                      \le X^{1/2-\sigma_0}.                               \tag{12}
$$
内积对第一位置线性。则存在 $\sigma>0$，在
$X^{1-1/200}\le P\le X^{1-\gamma}$ 上一致有
$$
 \boxed{\displaystyle
   \sum_{\substack{P\le Np\le2P\\\mu^2(p)=1}}
                 \left|\sum_{\pi}a_\pi\chi_\pi(p)\right|^2
             \ll (XP)^{2/3} X^{-\sigma}.}                                 \tag{13}
$$
$\sigma$ 可依赖 $\gamma,h_0,\sigma_0$。完整的指数 2 与 3 上扭转由[短列引理](levels.md)处理。这里不需要在所有相位上预先知道对数节省。

## 1. 转置与有限个线性泛函

以固定有限个光滑函数 $\psi(Nb/Y)$ 覆盖该二进层，使平方和在 $P\le Nb\le2P$ 上至少为 1。各函数实值，支撑于 $(1,2)$，各 $Y\asymp P$。可在固定紧区间 $[1,2]$ 先取有限个开区间及光滑截断再放大到 $P$。取固定光滑径向环带权 $W$ 在 $1\le Nz\le2$ 上恒为一。在[式 (4)](ramified.md)的矩阵上取所有平方自由行并乘 $\sqrt W$，得到 $T$。记 $S=T\psi$ 为输入先乘截断的矩阵。把 $a$ 在非素元或素元层外的坐标补零。由互反
$$
           S^*a(b)=\psi(Nb/Y)\overline{G(b)}\sum_\pi a_\pi\chi_\pi(b).
$$
因此只要估计 $u=S^*a$ 的平方范数。$Y\asymp P$，有 $X^{1-1/150}\le Y\le X^{1-\gamma/2}$。令 $R_{XY}=(XY)^{2/3}$。由[非平衡上界](../cubic_dense/README.md)及 Cauchy，
$$
           \|u\|^2\ll R_{XY},\qquad
           \|u\|^4=|\langle a,Su\rangle|^2\le\|Su\|^2.                    \tag{14}
$$

用[平方自由行核式 (10)](../cubic_dense/kernel.md)估计 $\|Su\|^2$，截断 $Z=X^\nu$，$\nu>0$ 将在最后取得充分小。归一化误差为
$O((X^{-\kappa}+X^{-\nu/3})\|u\|^2)$，$\kappa>0$。主项只涉及至多 $X^{O(\nu)}$ 个线性泛函，数值权模也至多 $X^{O(\nu)}$。目标是对每个泛函证明
$$
 |L_{fmltd}(D_\eta\psi u)|
                    \ll R_{XY}^{1/2}\sqrt Y\,X^{-\sigma_1},              \tag{15}
$$
其中 $\sigma_1$ 可选成与充分小的 $\nu$ 无关。这里参数及泛函见[式 (4) 前](ramified.md)，$\eta\in\mathcal E$。取 $\nu$ 使所有 $O(\nu)$ 的损失合计小于 $\sigma_1$。由 (14) 得 $\|u\|^4\ll R_{XY}^2 X^{-\sigma_2}$，$\sigma_2>0$，即证 (13)。

## 2. 每个泛函对应哪一个素元行向量

设 $L_{fmltd}(D_\eta\psi u)=\langle u,y\rangle$。则它的模等于 $|\langle a,Sy\rangle|$，只需看 $Sy$ 的素元行。若固定因子使某个特征为零，泛函恒零。否则写 $k=fl$、$b=kb'$。由 $G(kb')=G(k)G(b')\overline{\chi_{b'}(k)}$，在素元行上除一个固定模不超过 1 的标量以外，
$$
  Sy(\pi)=\overline{\chi_\pi(k)}\sum_{b'}G(b')\,
        \overline{\chi_{b'}(\pi\, U_0\eta)}\,
        \Phi(b')\,w_0(Nb'/Y'),\qquad
  U_0=k t d (fm)^2,\qquad Y'=Y/Nk,                                       \tag{16}
$$
其中 $w_0(x)=x^{-1/6}\psi(x)^2$。核中的 $\chi_{b/f}(t)$ 变为共轭，$\overline{\chi_{b/f}(fm)}$ 变为非共轭，因而 $U_0$ 内出现 $(fm)^2$。$\Phi(l b')=\Phi(l)\Phi(b')$，$\Phi(l)$ 已并入常数。额外的 $(k,b')=1$ 已由 $k\mid U_0$ 保证。$\mu^2$ 由 $G$ 自动限制。$NU_0,Nk\le X^{O(\nu)}$。

## 3. 去掉 $\Phi$ 和被约掉的立方因子

在 (9) 预先取间隔 $\gamma/4$，得 $\tau,\sigma'>0$。下面先选一个很小的 $\epsilon>0$，最后取 $\nu$ 比它充分小。展开
$\Phi(b')=\sum_{d'\mid b'}\mu(d')/Nd'$。$Nd'>X^\epsilon$ 的尾部作为 $b'$ 上的列权，逐坐标至多 $X^{-\epsilon+o(1)}$。由非平衡上界，这部分与 $a$ 的内积至多
$$
                    O\big(R_{XY}^{1/2}\sqrt Y X^{-\epsilon+o(1)}\big).
$$

对余下的 $d'$，若 $(d',U_0)>1$ 则为零，否则写 $b'=d'b''$，再用 Gauss 乘法。把 $d'U_0$ 唯一写作 $U q^3$，其中 $U$ 无立方因子。注意 $(d',U_0)=1$ 及 $d'$ 平方自由意味着 $Nq\le X^{O(\nu)}$。除外部模一因子及被保留的 $\overline{\chi_\pi(kd')}$ 以外，内和变成
$$
  \sum_{b''} G(b'')\overline{\chi_{b''}(\pi U\eta)}
         1_{(b'',q)=1}\,w_0\big(Nb''/(Y'/Nd')\big).
$$
用 $\sum_{r\mid q,\ r\mid b''}\mu(r)$ 展开最后的互素条件。只留 $(r,U)=1$，写 $b''=r b'''$。再用一次 Gauss 乘法，所得每个内和恰为式 (9) 的测试，参数为
$$
       Y''=\frac{Y'}{Nd' Nr},\qquad U'=rU,
       \qquad\text{外部素元因子为 }\ \overline{\chi_\pi(kd'r)} .
$$
$r$ 平方自由且与 $U$ 互素，故 $U'$ 无立方因子。所有未写的标量都与 $\pi$ 无关且模至多 1。$NU',N(kd'r)\le X^{\epsilon+O(\nu)}$。选 $\epsilon$ 充分小，保证 $Y''\ge X^{1-1/100}$、$NU'\le X^\tau$ 及以下所需的 $h_0$ 余量。

按式 (9)，有幂节省的误差取 Cauchy 即可。主向量乘外部素元因子后，除常数外为
$$
       (N\pi/X)^{-1/6}\overline{G(\pi)}
                         \chi_\pi\big(U'\eta(kd'r)^2\big).
$$
这里用了 $A_\eta(\pi U')$ 中随 $\pi$ 变动的部分。若 $U'$ 非平方自由则主向量为零。因 $N(U'\eta(kd'r)^2)\le X^{3\epsilon+O(\nu)}$，可用 (12)。结合 (9) 的常数界，每个内和与 $a$ 的内积均为
$$
    O\big(R_{XY}^{1/2}\sqrt Y(X^{-\sigma'}+X^{-\sigma_0})\big).
$$
对 $r$ 只付除数损失，对 $d'$ 带权 $1/Nd'$ 只付对数损失。因此 (15) 成立，可取 $\sigma_1=\tfrac12\min(\epsilon,\sigma',\sigma_0)$。所用 $\epsilon,\sigma'$ 均在 $\nu$ 之前选定。
