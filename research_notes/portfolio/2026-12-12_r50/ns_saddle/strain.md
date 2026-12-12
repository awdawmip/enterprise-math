# 第二驻点激发的连续频率响应

采用[第二驻点](flow.md)的 $M$ 和正交基 $E_1,E_2,E_3$。令
$$
           \gamma=1+\beta,\qquad d_*=(1-\beta)/2>0 ,
           \qquad R_s=e^s.
$$
本页的连续频率函数只为构造下一页的环面试探解。每项主张都由显式积分验证。记 $P(k)=I-kk^T/|k|^2$，$k\ne0$，$P(0)=0$。

## 1. 选择一对无散输入

取 $\rho=1/100$，用固定实非负光滑函数 $\psi$，支撑在半径 $\rho$ 的球内，在半径 $\rho/2$ 的球上至少为一。定义两个频率函数
$$
      F(k)=\psi(k-E_1)P(k)E_2,\qquad
      G(k)=\psi(k-E_2)P(k)E_3 .
$$
现阶段允许物理空间为复场。原对称对流在频率侧的未投影和为
$$
 C(k)=\frac i2\int_{\mathbb R^3}
    \big[(F(l)\cdot(k-l))G(k-l)+(G(k-l)\cdot l)F(l)\big]\,dl ,
 \qquad Z(k)=i k\times C(k).                                           \tag{15}
$$
$C$ 光滑紧支撑在 $E_1+E_2$ 的 $2\rho$ 邻域。$Z$ 是实向量，在 $|k-E_1-E_2|\le\rho/4$ 时
$$
                       Z(k)\cdot E_1\le-c_0<0 .                         \tag{16}
$$
确实去掉两个非负 $\psi$ 因子后，$P(l)E_2,P(k-l)E_3$ 各自离 $E_2,E_3$ 至多 $2\rho$。两个点积分别离 $1,0$ 至多 $3\rho$，方括号离 $E_3$ 至多 $8\rho$。与 $k$ 叉乘后的第一坐标离 1 至多 $2\rho+(\sqrt2+2\rho)8\rho<1/2$。而在 $|l-E_1|\le\rho/4$ 的球中两项 $\psi$ 均至少为一。得到 (16)。因此投影后仍有一部分涡量同号，不能因对称化消失。

## 2. 线性应变的精确公式

取非零实光滑函数 $\chi$ 紧支撑在 $(0,\rho/100)$。定义 $k_r=e^{M(s-r)}k$，并设
$$
 \begin{aligned}
  \Omega(s,k)
      &=\int_0^s
       e^{M(s-r)} Z(k_r)\chi(r)^2
           \exp\left(-\int_r^s |k_t|^2dt\right)\,dr,\\
  H(s,k)&=\frac{i k\times\Omega(s,k)}{|k|^2}\quad(k\ne0),\qquad H(s,0)=0 .
 \end{aligned}                                                         \tag{17}
$$
对每个有限的 $s$，支撑避开零点。$M$ 对称及 $k_r\cdot Z(k_r)=0$ 保证 $\Omega\perp k$，故 $i k\times H=\Omega$。沿算子 $\mathcal T=\partial_s-(Mk)\cdot\nabla_k$ 的特征线求导得
$$
        \mathcal T\Omega-M\Omega+|k|^2\Omega=\chi(s)^2 Z(k).
$$
无迹对称矩阵满足 $M(k\times H)=-(Mk)\times H-k\times(MH)$。因此
$$
      \partial_s H+P(k)[-(Mk)\cdot\nabla_k H+M H]+|k|^2 H
                =\chi(s)^2 P(k) C(k),\qquad H(0,k)=0 .                 \tag{18}
$$
这是线性速度场 $M y$ 和单位黏性的公式。真正时变黏性及非线性空间依赖在[环面误差估计](lattice.md)中保留。

## 3. 保持到末端的频带

置 $S=\tfrac12\log n,\ R=e^S=\sqrt n$，用 $k_i$ 表示 $E_i$ 下的坐标，本节用 $k(r)$ 表示上节的 $k_r$。考虑
$$
  |R k_1-1|\le\rho/100,\qquad
  |R^\beta k_2-1|\le\rho/100,\qquad
                 R^{-\beta}\le k_3\le 1 .                             \tag{19}
$$
此时 $k(0)=e^{MS}k$ 的第三坐标最多 $R^{-\gamma}$，充分大的 $n$ 下 $|k(0)-E_1-E_2|<\rho/16$。在 $\chi$ 支撑上 $k(r)=e^{-Mr}k(0)$ 与 $k(0)$ 的距离至多 $8r$，所以 (16) 全程同号。又
$$
     \int_0^S |k(r)|^2\,dr\le
            (1+\rho)^2\left(\frac12+\frac1{2\beta}\right)
                       +\frac1{2\gamma}<3 .
$$
由 (17) 第一坐标得 $|\Omega(S,k)|\gtrsim R$。由于 $|H|=|\Omega|/|k|$ 且 (19) 上 $k_3\le|k|\le 3k_3$，故
$$
               |k|\,|H(S,k)|^2\gtrsim R^2/k_3 .                       \tag{20}
$$
两个横向区间的面积为常数乘 $R^{-1-\beta}$。所以这个频带上的临界范数平方积分至少是常数乘 $R^{1-\beta}\log R$。下一页将对实际格点直接得出同样下界。

## 4. 频率导数的一致界

在 $0\le s\le S$ 及任意 $k$ 上，有
$$
  \begin{gathered}
    \operatorname{supp}H(s,\cdot)\subset
        \{cR_s^{-1}\le k_1\le C R_s^{-1},\
          c R_s^{-\beta}\le k_2\le C R_s^{-\beta}\},\\
    |\nabla_k^j H(s,k)|
             \lesssim |k|^{-1}R_s^{1+j}e^{-c k_3^2},
                 \qquad 0\le j\le2,\quad k\ne0.                       \tag{21}
  \end{gathered}
$$
$c,C$ 可取固定正数。支撑和 $k(r)$ 的关系由 $Z$ 的支撑和 $r\in\operatorname{supp}\chi$ 直接给出。对 (17) 求导时，$\|e^{M(s-r)}\|\le R_s$，$Z$ 各阶导数有界。衰减项是 $\exp(-k^T D k)$，$D=\int_r^s e^{2M(s-t)}dt$ 非负，$\|D\|\lesssim R_s^2$，故每阶导数最多再付 $O(R_s)$ 并把指数折半，可由 $|Dk|\le\|D\|^{1/2}(k^T D k)^{1/2}$ 直接看出。若 $s-r\ge1$，第三坐标给出所列高斯衰减。若 $s-r<1$，$Z$ 的支撑已迫使 $|k_3|$ 有界。最后 $k\mapsto i k\times/|k|^2$ 的第 $j$ 阶导数为 $O_j(|k|^{-1-j})$，支撑上 $|k|^{-1}\lesssim R_s^\beta\le R_s$，即得 (21)。
