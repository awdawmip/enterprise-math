# 只给短对代价的有限窗估计

沿用[主文](README.md)的 $P,T,V,N,d,A_\theta$。记 $B=1+\operatorname{per}(\Omega)$，$a=d/\sqrt3$。所有隐常数与窗、点集、测试半径无关。下文前两节说明怎样从[先稿截断胞](../triangular/geometry.md)第 1–3 节与[有限步匹配](../triangular/upper.md)第 2 节得到所需的一次误差。

## 1　截断胞总余量

同时移去 $Z$ 中所有在 $Z$ 内有异点距离 $<0.9d$ 的中心，记移去部分为 $U$，余下为 $Y$。边长 $d/4$ 的半开方箱中 $U$ 的点数为 $u_i$。每个移去点贡献有固定正下界的短对，同箱异点亦然。因此
$$
                  \#U+\sum_i u_i^2\ll P .                            \tag{4}
$$

对 $x\in Y$，记 $C_x$ 为 $Y$ 的 Voronoi 胞平移到零并截到半径 $a$ 的圆盘。令 $e_x$ 为 $Y\cap B(x,3d)$ 中异点对的 $(1-|y-z|^2/d^2)_+$ 的最大值，空集取零。分离度给出 $e_x\le0.19$ 及 $\sum e_x^2\ll P$。将局部点集关于 $x$ 放大 $(1-e_x)^{-1/2}$ 后重新截取，所得面积记为 $1+\delta_x$。

这里用到的截断胞事实为 $\delta_x\ge0$。记 $D_x=\delta_x+e_x$，存在以零为心、面积一且面法向初角为 $\theta_x$ 的正六边形 $H_{\theta_x}$，使

$$
 |C_x|\ge 1+\delta_x-Ce_x,\qquad
 |C_x\triangle H_{\theta_x}|+\sigma_Y(x)\ll D_x .                    \tag{5}
$$

$\sigma_Y$ 对无界或面数不为六的胞取一，否则取面邻距相对 $d$ 的误差和相邻法向夹角相对 $\pi/3$ 的绝对偏差的最大值，截到一。为避免方向含糊，在 $D_x$ 充分小时用实际一条真面法向的角度，六条任选。否则取任意方向并增大常数。对 $U$ 内点一律取零角。

重述 (5) 的几何理由。放大后局部分离度至少 $d$。半径 $a$ 圆盘内各平分线切下的圆缺内部不交，否则中心和两邻点在一个半径 $a$ 的圆盘内，三对距离平方之和至少 $3d^2$，而按三点重心分解至多 $9a^2=3d^2$，内部相交时严格。各圆缺半角 $s_i\le L=\pi/6$，令 $l(s)=s-\sin s\cos s$，$\gamma=l(L)/L$，有

$$
 \delta_x/a^2=\gamma(\pi-\sum s_i)+\sum(\gamma s_i-l(s_i)).
$$

括号非负，且后一括号以 $\min(s_i,L-s_i)$ 的固定正倍数为下界，由凹性和严格正的中点值即得。因此小余量强制恰有六条长弧，半角、间隙总误差和短弧总长均为 $O(\delta_x)$。放大前支撑距离改变 $O(e_x)$，候选平分线条数有界。六条长弧的原线围成外半径 $<0.65d$ 的六边形，其他点不能切入。确实，若有额外点距中心为 $td$，$0.9\le t\le1.4$，与六个方向中某一个夹角至多 $\pi/6+O(D_x)$，而 $\max_{[0.9,1.4]}(1+t^2-\sqrt3 t)<0.9^2$，违背分离度。由法向与支撑距离的变化量控制六边形在固定圆内扫过的面积，即得 (5)。大余量时用固定面积上界。

所有 $x+C_x$ 内部不交且位于 $\Omega+B(0,a)$ 中，总面积至多 $V+O(B)$。将 (5) 求和并用 (4) 与 Cauchy 不等式，

$$
 \sum e_x\ll\sqrt{NP},\qquad
 \sum\delta_x\le V-N+O(B+P+\sqrt{NP}).
$$

于是 $|N-V|+\sum_{x\in Y}D_x\ll T$。再由面积下界及外部边带面积 $O(B)$ 得

$$
 \left|\Omega\triangle\bigcup_{x\in Y}(x+C_x)\right|
       +\sum_{x\in Y}|C_x\triangle H_{\theta_x}|\ll T.               \tag{6}
$$

这是不用低频信息控制空洞的一次估计。若要将星偏差换成整个 $X$ 的真邻居，$D_x$ 小时真胞半径小于 $0.65d$，只须剔除距 $U$ 或窗边 $1.4d$ 内的中心。分离给出这些中心数 $O(P+B)$，故 $\sum_{x\in Z}\sigma_X(x)\ll T$。

## 2　带中心的有限匹配

在局部有限计数测度上记
$$
 L_m(\mu,\eta)=
 \sup_{\substack{\operatorname{supp}\varphi\subset B(0,m)\\
                 \|\varphi\|_\infty\le1,\ \operatorname{Lip}\varphi\le1}}
                 |\mu(\varphi)-\eta(\varphi)|,\qquad m\ge1 .
$$
则同一套角度对所有 $m$ 给出
$$
 \sum_{x\in Z} L_m(\mu_{Z-x},\mu_{A_{\theta_x}})\ll(1+m)^6T .        \tag{7}
$$

先只看 $Y$。令 $M=4\lceil m/d+2\rceil$，$E_M(x)=\max_{y\in Y\cap B(x,20Md)}D_y$。固定充分小的绝对常数 $\lambda>0$。由分离和上一节，
$$
 \sum_{x\in Y}E_M(x)\ll M^2T,\qquad
 \#\{x\in Y:E_M(x)>\lambda M^{-2}\}\ll M^4T .
$$
这些被剔除的中心每个至多付 $O(M^2)$，因 $Y$ 和三角格都分离。

在余下的中心，沿格的六个最近邻方向行走。起点取 (5) 所选初角。每步通过共享真面的反向边传递编号，角误差每步增加 $O(E_M(x))$，相对边长误差也为 $O(E_M(x))$。至多 $M$ 步的终点误差为 $O(d M^2 E_M(x))$，选择 $\lambda$ 使之小于 $d/100$。行走过程在上述 $20Md$ 球内。同一格终点给出唯一实际终点，不同格终点不能合并，均由分离度保证。任一实际点在支撑球内时，距最近理想格点至多 $d/\sqrt3$。该格点可在 $M$ 步内到达，构造的实际终点与原实际点距离小于 $d/\sqrt3+d/100<0.9d$，二者必同。因此覆盖了测试所需的全部点，包含越过支撑边缘的对应点。每个中心至多 $O(M^2)$ 个标签，每个标签的测试误差 $O(M^2E_M(x))$。求和即为 $O(M^6T)$。

恢复 $U$ 时，与 $Y$ 的交叉项至多 $O(M^2\#U)$。两点都在 $U$ 的项按箱偏移求和，每个固定偏移由 $2u_i u_j\le u_i^2+u_j^2$ 得 $O(P)$，偏移有 $O(M^2)$ 种。另付移去中心的理想格点数 $O(M^2\#U)$。得 (7)。

用单位宽度、导数有统一上界的光滑同心圆环分割，将 Schwartz 测试 $f$ 分解为支撑半径 $j+2$ 的项。第 $j$ 项的函数及一阶导数上界至多 $C(1+j)^{-8}\mathcal N(f)$，其中 $\mathcal N(f)$ 是主文 (2) 的上确界。求和 (7) 得 (2)。也可对复函数分实虚部。

## 3　扣背景后的频率界

设 $\phi$ 为实光滑紧支撑频率测试，$k=\widehat\phi$。对任意 Schwartz $k$，

$$
 \begin{aligned}
 \int\int k(x-y)\,d\mu_Z(x)d\lambda_\Omega(y)&=N\int k+O(\mathcal N(k)(P+B)),\\
 \int\int k(x-y)\,d\lambda_\Omega(x)d\lambda_\Omega(y)&=V\int k+O(\mathcal N(k)B).
 \end{aligned}                                                       \tag{8}
$$

每个 $x$ 的误差至多 $C\mathcal N(k)(1+\operatorname{dist}(x,\partial\Omega))^{-6}$。分离的 $Y$ 在每个单位厚度内边带中的点数为 $O(B)$，面积亦如此。其余 $U$ 的点数 $O(P)$。将 $k$ 换成 $k(-\cdot)$ 同样成立。

Poisson 求和给出 $\sum_{p\in A_\theta}k(p)=\sum_{\xi\in A_{\theta+\pi/2}}\phi(\xi)$。这里二维余体积一格的对偶正是直角旋转，因按正向基 $a,b$ 的对偶基为 $-Jb,Ja$，$J$ 是正直角旋转。于是 (2)、(8) 及 $\int k=\phi(0)$ 得到

$$
 \left|V J_\Omega(\phi)-
 \sum_{x\in Z}\sum_{\xi\in A_{\theta_x+\pi/2}\setminus\{0\}}\phi(\xi)\right|
       \ll T\,\mathcal N(k) .                                        \tag{9}
$$

零项剩下的 $(V-N)\phi(0)$ 已由第一节吸收。给定 $0<r<d$，取 $0\le\phi\le1$ 在 $B_r$ 上为一，支撑在 $B_d$ 内部。可把半径 $(r+d)/2$ 的圆盘指标与半径 $(d-r)/4$ 的非负光滑单位质量核卷积。至八阶导数的 $L^1$ 范数均 $O((d-r)^{-8})$，乘一个频率坐标后仍有此界。分部积分得 $\mathcal N(k)\ll(d-r)^{-8}$。此时 (9) 内部的格点和为零，得到 (1)。

## 4　平方根量级不能改善

取边长 $L$ 的方窗 $[0,L]^2$，$\epsilon=L^{-1/3}$，只在 $[0,(1-\epsilon)L]\times[0,L]$ 放置格 $sA$ 的全部点，$s=\sqrt{1-\epsilon}$。按基本胞计数 $N=L^2+O(L)$。当 $L$ 大时只有六个最近邻产生代价，每个方向缺少的边数 $O(L)$，所以
$$
                    P=(6N+O(L))\epsilon^2 .
$$
取非负积分一的 Schwartz 核 $\kappa$，使 $\widehat\kappa$ 支撑在固定 $B_r$ 内。可把频域半径 $r/2$ 内光滑函数的逆变换取模方并归一。$\|\widehat\kappa\|_\infty\le1$。在空条带内离两侧与窗边均超过充分大固定距离的位置，$\kappa*\mu_Z\le1/4$，由统一分离与快速衰减得到。另一方面 $\kappa*\lambda_\Omega\ge3/4$。这部分面积 $\asymp\epsilon L^2$。Plancherel 给出
$$
             S_r\gg_r\epsilon L^2\asymp\sqrt{NP}.
$$
因此若把 (1) 中 $\sqrt{NP}$ 换成 $N(P/N)^\beta$，任意 $\beta>1/2$ 都不成立，即便保留 $P,|V-N|,B$。这是一列有限输入，足以检验统一有限窗界。
