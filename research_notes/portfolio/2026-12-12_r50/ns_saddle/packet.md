# 第一驻点上初始包络与末端相位的联合输运

本页证明[主文 (1)](README.md)。记 $\Phi_s$ 为[式 (5)](flow.md)中 $b$ 的实际流。固定 $S\ge0,\ R=e^S$。后续取 $R^3\le c n$，因而 $d(s)\le 2/n^2$。局部坐标写作 $y=y_*+zu+\xi,\ \xi\perp u,\ r=|\xi|$，$M_*=I-3uu^T$。记 $0<\rho\ll1$ 为小的空间宽度常数，本页所有隐常数独立于 $S,n,\rho$。

## 1. 轨道和线性化

初始支撑取 $|z|\le\rho,\ r\le\rho/R$。当 $0\le s\le S$ 时每条轨道有
$$
 r_s\le 2\rho e^s/R,\qquad
 |z_s|\lesssim \rho e^{-2s}+\rho^2(e^s/R)^2,\qquad
 \int_0^S (r_s+|z_s|)ds\lesssim\rho.                                  \tag{7}
$$
事实上 $b_\perp(0,z)=0$，故
$$
   \dot r\le(1+C(r+|z|))r,\qquad
   |\dot z+2z|\le C(r^2+z^2).
$$
初始点在轴上时按不变性直接取 $r_s=0$。先在 $\int_0^s(r+|z|)$ 小于某个固定小常数的区间内估计，得第一界。第二式把 $C|z|$ 视作 $|z|$ 的线性系数，积分因子至多带固定常数，卷积 $e^{-2(s-t)}r_t^2$ 得第二界。两项积分均为 $O(\rho)$，取 $\rho$ 充分小闭合延拓，轨道始终在同一局部坐标内。

沿任一这样的轨道记
$$
      \nabla b=M_*+E_s,\qquad
      \|E_s\|\lesssim r_s+|z_s|,\qquad
      |(I-uu^T)E_su|\lesssim r_s .                                    \tag{8}
$$
末式由轴的不变性及二阶导数有界给出。流从 $t$ 到 $s$ 的导数满足 $\|D\Phi_{s-t}\|\le e^{s-t+C\rho}$，因为 $M_*$ 最大特征值为 1。与常系数解比较，另有
$$
 \|D\Phi_{s-t}-e^{M_*(s-t)}\|\lesssim\rho e^{s-t},
 \qquad \|D^j\Phi_{s-t}\|\lesssim e^{j(s-t)},\quad j=2,3 .                \tag{9}
$$
对第一式用一次常数变易和 (7)。二阶导数方程的新源项是有界二阶导数乘两个一阶导数，三阶则为三个一阶或一阶乘二阶，再积分即得。所有导数都在所述轨道点计算。

## 2. 初始包络

取光滑紧支撑函数 $A_0$，由同一个固定非零函数按轴向尺度 $\rho$、横向尺度 $\rho/R$ 缩放，并使 $\|A_0\|_2=1$，支撑在第 1 节指定区域的内部。令 $A_s=A_0\circ\Phi_{-s}$。由体积保持，$\|A_s\|_2=1$。关键是一阶导数满足
$$
                  \|\nabla A_s\|_2\lesssim
                \rho^{-1}(R e^{-s}+e^{2s}).                           \tag{10}
$$
直接用逆流范数会给第二项多带一个 $R$。

沿轨道，$V_s=\nabla A_s$ 满足 $\dot V_s=-(M_*+E_s)^TV_s$。先取横向初值，单独解横向对角块并在轴向填零，所得 $V_s^0$ 的长度至多 $Ce^{-s}|V_{0,\perp}|$，由 (8) 它只漏掉一个模至多 $C r_s e^{-s}|V_{0,\perp}|$ 的轴向源项。余量用完整方程估计，从 $t$ 到 $s$ 的增长至多 $e^{2(s-t)+C\rho}$。于是
$$
 |V_s|\lesssim e^{-s}|V_{0,\perp}|+
       e^{2s}\left(|V_{0,\parallel}|+\frac{\rho}R|V_{0,\perp}|\right).
$$
由两个初始导数的 $L^2$ 上界分别为 $O(R/\rho)$ 和 $O(1/\rho)$ 得 (10)。

## 3. 末端相位

固定实单位向量 $e\perp u$，取载频参数 $N>0$，令
$$
 \theta_s(y)=R^{-1}e\cdot(\Phi_{S-s}(y)-y_*),\qquad
 f_s=A_s e^{iN\theta_s},\qquad
 N_s=Ne^{-s},\qquad q_s=e^s\nabla\theta_s .
$$
相位只需在支撑附近用局部坐标定义，乘积在外部光滑延零。$\theta_s,A_s$ 同时沿流常数，因此 $(\partial_s+b\cdot\nabla)f_s=0$。由于 $M_*e=e$，由 (9)
$$
       |q_s-e|\lesssim\rho,\qquad
       |\nabla^j q_s|\lesssim(R e^{-s})^j\quad(j=1,2).
$$
特别地 $p_s=e\cdot q_s\ge1/2$。还需要更精确的倾斜度
$$
                         |u\cdot q_s|\lesssim \rho e^s/R .             \tag{11}
$$
事实上 $\nabla\theta_s$ 沿流也解上节的梯度方程，但终值为 $e/R$。轴向分量的方程有系数 $2+O(\|E_s\|)$、源项 $O(r_s e^{-s})$，后者用 (8) 和 $|\nabla\theta_s|\lesssim e^{-s}$。从终值零反向积分，即得
$|u\cdot q_s|\lesssim e^s\int_s^S e^{-2(t-s)}r_t e^{-t}dt\lesssim\rho e^s/R$。

## 4. 控制压力投影的损失

设 $w_s=\mathbb P(uf_s)$，$\eta_s=\|(I-\mathbb P)(uf_s)\|_2$。下式场无散且均值为零，
$$
      \frac1{iN_s}(u\partial_e-e\partial_u)(f_s/p_s).
$$
它在导数只击中相位时给 $uf_s-e f_s(u\cdot q_s)/p_s$。由 (10)、(11) 及 $|\nabla p_s|\lesssim R e^{-s}$，投影的最佳逼近性质给
$$
         \eta_s\lesssim\rho e^s/R+\frac{R+e^{3s}}{\rho N},
   \qquad
         \int_0^S\eta_s\,ds\lesssim \rho+\frac{R^3}{\rho N}.            \tag{12}
$$
这里 $SR\lesssim R^3$，未把第一项的逐时上界 $\rho$ 乘以整个时间长度。另由 (10) 有
$$
 \|\nabla w_s\|_2\le\|\nabla f_s\|_2
       \lesssim Ne^{-s}+\rho^{-1}(Re^{-s}+e^{2s}).
$$
只要 $R^3\le\rho N$，就有 $\int_0^S d(s)\|\nabla w_s\|_2^2ds\lesssim N^2/n^2$。

## 5. 真实方程

令 $h$ 是初值 $w_0$ 的真齐次解，$v_s=e^{-2s} h(t(s))$。定义
$$
        \mathcal D z=\partial_s z+2z+
                   \mathbb P[(b\cdot\nabla)z+(\nabla b)z] .
$$
由[应变界 (6)](flow.md)，$\mathcal D-\partial_s$ 的实二次型非负。写 $V_s=(I-\mathbb P)(u f_s)$，它是梯度加常向量，所以
$\mathbb P(b\cdot\nabla)V_s=-\mathbb P(\nabla b)^T V_s$。结合 $f_s$ 的输运式得到
$$
 \mathcal D w_s=
    \mathbb P\big[(2I+\nabla b)u f_s+
                  ((\nabla b)^T-\nabla b)V_s\big].
$$
第一项只在包络支撑上出现且 $(2I+M_*)u=0$，第二项可直接用全局系数上界。由 (7)、(8)、(12) 有
$\int_0^S\|\mathcal D w_s\|_2ds\lesssim \rho+R^3/(\rho N)$。

现在 $Z_s=v_s-w_s$ 满足
$$
          (\mathcal D-d(s)\Delta)Z_s=-\mathcal D w_s+d(s)\Delta w_s,
          \qquad Z_0=0 .
$$
与 $Z_s$ 配对，末项以一次分部积分、Young 不等式花去一半耗散，得到
$$
 \sup_{s\le S}\|Z_s\|_2
        \lesssim\int_0^S\|\mathcal D w_s\|_2\,ds+
                   \left(\int_0^S d(s)\|\nabla w_s\|_2^2 ds\right)^{1/2}.
$$
确实将积分后的左侧取上确界，右侧第一项的积分只多乘同一个上确界，解二次不等式即可。综合 (12)，
$$
 \boxed{\displaystyle
 \sup_{s\le S}\|e^{-2s}h(t(s))-u f_s\|_2
         \lesssim \rho+\frac{R^3}{\rho N}+\frac N n .}                  \tag{13}
$$
没有要求输运跟黏性算子可交换。

## 6. 参数与末端频带

先取 $\rho=(R^3/n)^{1/4},\ N=\sqrt{R^3n}$，令 $R^3/n$ 小于充分小的绝对常数。满足上述小量条件，右端 $O((R^3/n)^{1/4})$。由 $\|u f_S\|_2=1,\ \|w_0\|_2\le1$ 得 (1) 的 $L^2$ 下界。上界见 (6)。

为同时估计临界范数及下一页的外力代价，另可依次取充分小的固定 $\rho$、充分小的固定 $\kappa>0$、$N=\kappa n$，最后将 $R^3/n$ 的上限取得充分小。使 (13) 的右端低于 $1/10$。末端相位此时严格线性，故
$$
        \|(\nabla-iN_S e)f_S\|_2=\|\nabla A_S\|_2
               \lesssim R^2/\rho .
$$
Parseval 给出 $|k-N_S e|>N_S/2$ 的 Fourier 系数二范数至多 $O(R^3/(\rho N))$。把这一项也控制在 $1/10$ 内。真实输出在 $N_S/2\le |k|\le2N_S$ 内至少有 $R^2/2$ 的 $L^2$ 范数。初始由 (10) 和 $\|w_0\|_2\le1$ 有 $\|w_0\|_{\dot H^{1/2}}\lesssim\sqrt N$。故临界比值至少为常数乘 $R^2\sqrt{N_S/N}=R^{3/2}$，即[主文 (1)](README.md)。两个固定时刻的范数均为 Hilbert 范数，取实部和虚部中比值较大者可返回实场。三角或范数估计都在完整场上进行。
