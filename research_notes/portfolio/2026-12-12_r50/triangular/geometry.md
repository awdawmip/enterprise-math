# 短边和低频怎样共同控制真实六邻星

采用 [本轮定义](README.md)。$d^2=2/\sqrt3$，$a=d/\sqrt3$，固定低频半径 $\rho=d/2$。本篇独立于高斯插值。要证对任意简单局部有限平面点集 $X$、圆窗或方窗 $\Omega$、$Z=X\cap\Omega$，

$$
 \sum_{x\in Z}\sigma_X(x)^2\ll P+S+B_\partial,\qquad
 B_\partial=1+\operatorname{per}(\Omega).
 \tag{G}
$$

$\sigma_X$ 在非六面或无界胞取一，在六面胞取面邻距相对误差与外法向角间隔误差的最大值，截到一。短边代价和低频代价为

$$
 h(u)=(1-|u|^2/d^2)_+,\quad
 P=\sum_{x\ne y\in Z} h(x-y)^2,\quad
 S=\int_{|\xi|\le\rho}|\widehat{\mu_Z-1_\Omega\,dx}(\xi)|^2\,d\xi,
 \qquad\mu_Z=\sum_{x\in Z}\delta_x.
$$

以下用 $1_\Omega$ 简记密度为该函数的测度。证明对任意预先固定的 $\rho>0$ 都成立，常数可依赖 $\rho$。核心是对每个中心单独截取 Voronoi 胞，得到非负面积余量，然后控制各个正六边形方向不同给低频测试造成的偏差。

## 1. 先移去过近点

从 $Z$ 同时移去所有在 $Z$ 内有异点距离 $<0.9d$ 的中心，记移去点集为 $U$，余下为 $Y$。则 $\#U\ll P$。以边长 $d/4$ 的半开小方格分箱，$u_i$ 表示第 $i$ 箱内的移去点数。每箱内的不同点对也各给 $P$ 至少一个固定正数，故

$$
 \sum_i u_i^2\ll P,\qquad
 \int_{|\xi|\le\rho}|\widehat{\mu_U}(\xi)|^2\,d\xi\ll P.
 \tag{11}
$$

后式可取非负光滑紧支撑函数盖住频球的指标。展开平方，逆变换在箱 $i,j$ 间至多 $C(1+|i-j|)^{-4}$，用 $2u_i u_j\le u_i^2+u_j^2$ 得证。因此 $Y$ 的相应低频代价 $S_Y\ll S+P$。以下若 $Y$ 为空，(G) 已经成立。

## 2. 一个截断胞的精确余量

暂取点间距至少 $d$ 的局部构型，中心放在零。将其 Voronoi 胞截到半径 $a$ 的圆盘内。距离 $t<2a$ 的邻点切去一个圆缺，在圆周上张角 $2\theta$，其中

$$
 \theta=\arccos(t/(2a))\le T=\pi/6,\qquad
 \text{圆缺面积}=a^2 l(\theta),\qquad
 l(\theta)=\theta-\sin\theta\cos\theta .
$$

这些圆缺内部不交，对应圆弧内部也不交。若有交叠点 $z$，则中心及两邻点都在以 $z$ 为心的半径 $a$ 圆盘内。对这三点 $x_i$ 及其重心 $\bar x$，

$$
 3d^2\le\sum_{i<j}|x_i-x_j|^2=3\sum_i|x_i-\bar x|^2
 \le3\sum_i|x_i-z|^2\le9a^2=3d^2 .
$$

等号迫使各距都取极值，只可能在圆缺端点相接。

令 $\gamma=l(T)/T$，以 $\delta$ 表示截断胞面积减去一。因 $a^2(\pi-6l(T))=1$，

$$
 \frac{\delta}{a^2}
 =\gamma\left(\pi-\sum_i\theta_i\right)
   +\sum_i\{\gamma\theta_i-l(\theta_i)\}\ \ge0 .
 \tag{12}
$$

$l''(\theta)=2\sin(2\theta)\ge0$。第二项花括号内是端点为零的凹函数，中点值 $(2-\sqrt3)/8>0$，故逐项至少为 $\frac{2-\sqrt3}{4T}\min(\theta_i,T-\theta_i)$。这给出**一次**误差界。若 $\delta$ 充分小，短弧 $\theta_i<T/2$ 的半角之和、长弧 $\theta_i\ge T/2$ 的半角亏损之和、未覆盖圆弧的总长均为 $O(\delta)$。于是长弧数乘以 $T$ 为 $\pi+O(\delta)$，故恰为六。六个面法向的角间隔为 $\pi/3+O(\delta)$，对应邻距为 $d+O(\delta)$。

以其中一个法向为初始方向 $\theta_0$，记 $H_{\theta_0}$ 为中心在零、内切半径 $d/2$ 的同向正六边形。截断胞与它的对称差面积为 $O(\delta)$。事实上，各长弧对应半平面的法向和支撑距离只改变 $O(\delta)$，在固定圆内只扫过宽度 $O(\delta)$ 的条带。短弧圆缺的总面积也为 $O(\delta)$。当 $\delta$ 不小时，可任取方向并扩大绝对常数。

## 3. 可变分离度与方向传播

回到 $Y$。对 $x\in Y$ 定义

$$
 e_x=\max_{\substack{y,z\in Y\cap B(x,3d)\\y\ne z}} h(y-z)
 \quad(\text{空集取零}),\qquad 0\le e_x\le0.19 .
$$

$Y$ 有固定分离度，所以每一对只参与有界个中心的最大值，$\sum_x e_x^2\ll P$。记 $C_x$ 为真实 $Y$ 胞平移到零后截到 $B(0,a)$ 的部分。把 $B(x,3d)$ 内的局部构型以 $x$ 为心放大 $(1-e_x)^{-1/2}$ 倍，再作同样截取，得到 $\widetilde C_x$。局部放大后点间距至少 $d$。窗内距 $x$ 超过 $3d$ 的点无法影响截取。每个候选切线移动 $O(e_x)$，条带数有界，故

$$
 C_x\subset\widetilde C_x,\quad
 |\widetilde C_x\setminus C_x|\ll e_x,\quad
 \delta_x=|\widetilde C_x|-1\ge0,\quad
 D_x=\delta_x+e_x.
$$

用 (12) 选择方向 $\theta_x$，则

$$
 |C_x|\ge1+\delta_x-Ce_x,\qquad
 |C_x\triangle H_{\theta_x}|\ll D_x,\qquad
 \sigma_Y(x)\ll D_x.
 \tag{13}
$$

为核对最后一项，取 $D_x$ 足够小。放大前的六个邻点亦有距离 $d+O(D_x)$ 和角间隔 $\pi/3+O(D_x)$。六条平分线围成真正的六边形，半径小于 $0.65d$，这是正六边形非退化顶点的连续性。不能另有距离 $\le1.4d$ 的邻点。否则从中心看，它与某枚已选邻点的夹角至多 $\pi/6+O(D_x)$，而
$\max_{0.9\le t\le1.4}(1+t^2-\sqrt3 t)<0.9^2$，
故两个点间距会小于 $0.9d$。更远的邻点切不到六边形。这样，截取所给的六邻恰是整个 $Y$ 中的真面邻居。

写 $u_x=e^{6i\theta_x}$。当两相邻的胞都有充分小的 $D$ 时，它们共享的面给出相反法向，因此
$|u_x-u_y|\ll D_x+D_y$。需要的局部传播形式是，对任意 $p,q\in Y\cap B(v,t)$，

$$
 |u_p-u_q|\ll\sum_{y\in Y\cap B(v,t+3d)}D_y .
 \tag{14}
$$

若右边有一个 $D_y$ 超过上述固定小阈值，用 $|u_p-u_q|\le2$ 即可。否则在 $B(v,t+d/2)$ 内将线段稍作扰动，避开 Voronoi 顶点，沿真面从 $p$ 走到 $q$。已知所处胞的半径小于 $0.65d$，跨到的邻点距该胞中心小于 $1.4d$，故新中心离 $v$ 不超过 $t+(0.5+0.65+1.4)d<t+3d$。归纳保证所有经过的胞都满足小阈值。删去路径回路后，每个中心至多用两次相邻差，即得 (14)。

## 4. 低频检验随各胞方向变化的误差

取非负 Schwartz 函数 $\eta$，积分为一，Fourier 支撑在 $B(0,\rho)$。可将支撑在半径 $\rho/2$ 内的光滑函数逆变换后取模方再归一。置

$$
 \phi=(1+|\cdot|^2)^{-10}*\eta,\quad
 \phi_R(v)=\phi(v/R),\qquad K_R^\theta=\phi_R*1_{H_\theta}.
$$

$R\ge1$ 是与窗大小无关的常数，最后才选定。$\phi(v)\asymp(1+|v|)^{-20}$，固定阶导数的模均 $\ll_j\phi$。下界取 $\eta$ 的固定正质量有界部分，上界由 Schwartz 衰减及卷积给出。故在固定半径内，

$$
 |\nabla^j\phi_R(v-z)|\ll_j R^{-j}\phi_R(v)\quad(|z|\le a).
$$

两种方向的正六边形有相同的五次及以下全部多项式矩。用复单项式 $z^p\bar z^q$ 看，六重旋转强制 $p-q$ 是六的倍数，总次至多五时只余 $p=q$。因此

$$
 |K_R^\theta(w)-K_R^{\theta'}(w)|
 \ll R^{-6}\phi_R(w)\,|e^{6i\theta}-e^{6i\theta'}|.
 \tag{15}
$$

具体地，先将 $\phi_R(w-z)$ 在 $z=0$ 的五阶 Taylor 多项式扣除。对 $z$ 的梯度余项由六阶导数控制。在固定六边形上旋转积分变量，求方向导数只多一个有界的 $|z|$，再沿模 $\pi/3$ 最短角差积分，得到 (15)。

真实的 $x+C_x$ 内部不交，故 $\int\phi_R$ 至少是这些胞上的积分之和。用 (13) 比较每个胞与正六边形，在对称差上先取中心值，再用一阶导数界，得到

$$
 \int\phi_R
 \ge\sum_x K_R^{\theta_x}(v-x)+
 \sum_x\phi_R(v-x)(\delta_x-Ce_x-C R^{-1}D_x).
$$

固定 $v$ 时取最近的 $x_*\in Y$ 作参照，同距按固定次序选取。记 $\theta_*=\theta_{x_*}$。令
$w_R(z)=(1+|z|/R)^{-18}$。由 (14)、(15) 及 $Y$ 的分离度，

$$
 \begin{aligned}
 \sum_x|K_R^{\theta_x}(v-x)-K_R^{\theta_*}(v-x)|
 &\ll R^{-6}\sum_x\phi_R(v-x)
       \sum_{|y-v|\le |x-v|+3d}D_y\\
 &\ll R^{-4}\sum_y w_R(v-y)D_y .
 \end{aligned}
$$

第二步交换求和，距 $v$ 至少 $|y-v|-3d$ 的点的权和至多 $C R^2(1+|y-v|/R)^{-18}$，由单位厚度圆环逐圈求和可得。取 $R$ 大到能吸收 $C R^{-1}\sum_x\phi_R D_x$。每个 $H_\theta$ 面积为一，于是

$$
 \sum_x\phi_R(v-x)D_x
 \ll \left|\big(K_R^{\theta_*}*(\mu_Y-dx)\big)(v)\right|
   +\sum_x\phi_R(v-x)e_x
   +R^{-4}\sum_x w_R(v-x)D_x .
 \tag{16}
$$

这里 $dx$ 表示全平面 Lebesgue 测度。方向依赖 $v$，卷积在该处固定方向后求值。

## 5. 平方吸收与恢复原点集

在 $\Omega$ 上对 (16) 取平方积分。左侧至少为 $c\sum_xD_x^2$，因各项非负，且每个中心的小固定圆盘与 $\Omega$ 相交面积有统一正下界。右边最后两项利用

$$
 \int_{\mathbb R^2}\left(\sum_x w_R(v-x)b_x\right)^2dv
 \ll R^4\sum_x b_x^2.
$$

这是加权 Cauchy 加上 $\sup_v\sum_x w_R(v-x)\ll R^2$ 和 $\int w_R\ll R^2$。对 $\phi_R$ 同样成立。

第一项拆成 $\mu_Y-1_\Omega$ 与 $-1_{\Omega^c}$。无论方向怎样选，前者的模逐点至多
$1_{B(0,a)}*|\phi_R*(\mu_Y-1_\Omega)|$，
其平方积分由 Young、Plancherel 和 $\operatorname{supp}\widehat{\phi_R}\subset B(0,\rho)$ 控制在 $C_R S_Y$ 内。后者在窗内距边界 $t$ 处至多 $C_R(1+t)^{-18}$，平方积分 $\ll_R B_\partial$。因而

$$
 \sum_x D_x^2\le C_R(P+S+B_\partial)+ C R^{-4}\sum_xD_x^2 .
$$

最后的 $C$ 与 $R$ 无关，选一个足够大的固定 $R$ 即可吸收。由 (13) 已控制 $Y$ 内的星偏差平方和。

恢复 $U$ 以及窗外各点。$D_x$ 小的中心有半径小于 $0.65d$ 的真胞，距恢复点超过 $1.4d$ 时不受该点影响。每枚移去点至多影响有界个保留中心，窗外点只能影响固定宽度的边带，其中 $Y$ 的点数为 $O(B_\partial)$。$D_x$ 大的中心数已由平方和控制，$U$ 自身至多 $O(P)$ 个中心。因偏差截到一，(G) 得证。全程没有对未经分离的原集假设局部点数上界。
