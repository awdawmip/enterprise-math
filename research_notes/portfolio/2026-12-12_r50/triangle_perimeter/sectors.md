# 纯周长代价可实现的方向分布与截取比例

沿用[主文](README.md)的 $d$ 和[前稿的衍射规范](../triangle_limits/README.md)。这里给出两种显式实现。都可取最小间距恰为 $d$，无非零平移周期，并且对任意中心和方向的圆窗、方窗都有纯周长点数误差。

## 1　有限方向分布

给定 $m$ 个互异方向 $\theta_j\in\Theta$ 与正质量 $p_j$，$\sum p_j=1$。对所指定的中心窗 $\Omega$，用过原点的射线分割出相邻扇区，使各扇区截得的 $D_j\subset\Omega$ 面积为 $p_j|\Omega|$。圆窗可按角度比例，方窗则按极坐标的面积密度取分位点。各无限扇区放入任意固定平移 $A_{\theta_j}+a_j$，只留距边界大于 $2d$ 的点。另清空中心半径 $10d$ 的圆盘，在里面只放 $0,(3d/2,0)$。同一扇区距离平方除以 $d^2$ 是整数，不同扇区间距超过 $4d$。原点附近的特殊距离 $3d/2$ 排除非零周期。每个扇区深处有完整近邻，故全图最小间距为 $d$。

任一平移窗内，距窗边或射线固定宽度内的区域面积及点数为 $O((m+1)(R+1))$，其余按面积一格胞计数即得全窗点数误差为同一量级。对指定的中心窗，扇区内六近邻齐全的点有原定方向，故全尺度 $\nu_R\to\sum_j p_j\delta_{\theta_j}$。同一论证允许一部分扇区使用相同方向但不同相位。

## 2　先截到第一圈闭圆的结果

写 $Z=X\cap R\Omega$，$\lambda_{R\Omega}=1_{R\Omega}\,dx$，考察
$$
             \Sigma_R=
      1_{\{|\xi|\le d\}}\frac{|\widehat{\mu_Z-\lambda_{R\Omega}}(\xi)|^2}
                              {R^2|\Omega|}\,d\xi .
$$
令 $k$ 为任一扇区的第一圈倒格点，$|k|=d$。对有界 $\zeta$，有
$$
 \frac{\widehat{\mu_Z-\lambda_{R\Omega}}(k+\zeta/R)}{R^2}
         \longrightarrow \widehat{F_k}(\zeta),\qquad
 F_k=\sum_{j:\ k\in A_{\theta_j}^*}e^{-2\pi i k\cdot a_j}\,1_{D_j}.    \tag{15}
$$
在 $k$ 为该扇区倒格点时，格点相位固定，余下是 Riemann 和。否则可取一条格向量 $v$ 满足 $e^{-2\pi i k\cdot v}\ne1$。将该扇区格点和的求和域平移 $v$，改变项数 $O(R)$，而指数和乘数趋于不等于一的常量，所以归一和趋零。背景项由 Riemann–Lebesgue 引理趋零，所有固定宽度边带的贡献也趋零。左侧在有界 $\zeta$ 上一致有界。

在 $\zeta$ 半径固定为 $L$ 的球内，截取条件是 $2k\cdot\zeta+|\zeta|^2/R\le0$，几乎处处趋于半空间条件。由 (15) 和支配收敛，再取 $L\to\infty$，此尖峰截取的质量为
$$
           m_k=\frac1{|\Omega|}\int_{k\cdot\zeta\le0}
                                      |\widehat{F_k}(\zeta)|^2\,d\zeta .
                                                                        \tag{16}
$$
为排除球外另有质量，先对相反半空间同样计下限。两项之和由 Plancherel 正好是 $\sum_{j:\ k\in A_{\theta_j}^*}p_j$，因为 $D_j$ 内部不交。这是[前稿 (3)](../triangle_limits/README.md)在该点给出的全部极限质量。取固定小邻域隔开有限个尖峰，边界避开目标原子，剩余部分由 (3) 趋零。因此 $\Sigma_R\to\sum_k m_k\delta_k$。

若各方向互异，每个 $k$ 只属于其中一张格，因为倒格最短方向唯一确定朝向。此时 $|\widehat{F_k}|^2$ 为偶函数，故 $\Sigma_R\to H_\nu/2$。

## 3　只换相位也可打破一半截取

用同一张格和中心圆盘。指定一枚第一圈倒格点 $k$，令第一坐标轴沿 $k$。左半平面不平移，右半平面平移 $a$，选 $2\pi k\cdot a=\varphi$。按第 1 节处理两侧。这时 $F_k$ 在单位圆盘左半取一、右半取 $e^{-i\varphi}$。按第二个频率变量先用 Plancherel，(16) 化为对每条水平截线计算一维负半轴谱质量的积分。

对一条截线 $[-b,b]$，一维 Fourier 变换为
$$
 \frac{\sin(\pi b s)}{\pi s}\left(e^{i\pi b s}+e^{-i\varphi-i\pi b s}\right).
$$
模平方中的奇函数部分为
$-2\sin\varphi\,\sin(2\pi b s)\sin^2(\pi b s)/(\pi s)^2$。
由换元 $u=2\pi b s$ 和分部积分，
$$
 \begin{aligned}
 \int_0^\infty\frac{\sin^2(\pi b s)\sin(2\pi b s)}{s^2}\,ds
 &=\pi b\int_0^\infty\frac{\sin u-\tfrac12\sin 2u}{u^2}\,du\\
 &=\pi b\int_0^\infty\frac{\cos u-\cos 2u}{u}\,du
   =\pi b\log2 .
 \end{aligned}
$$
末步可先乘 $e^{-\epsilon u}$，再对第二个频率从一积分到二，得到
$\frac12\log((4+\epsilon^2)/(1+\epsilon^2))$。无阻尼积分由 Dirichlet 判别收敛，取极限即可。

整条频轴的谱质量为 $2b$。因此负半轴比例为
$$
                         \frac12+\frac{\log 2}{\pi}\sin\varphi .
$$
此数与 $b$ 无关，故是 (16) 中 $k$ 的质量。由偶性，$-k$ 的质量相同。其余两对方向的质量仍按 (16) 计算，这里没有让三对相位独立指定。
