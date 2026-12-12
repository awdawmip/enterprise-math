# 上确界处的半轴算子

令 $s=\Theta-1/2>0$，设
$$
 \Gamma=\{\gamma:\zeta(1/2+s+i\gamma)=0\}.
$$
本节只用 $H_L=H^1_0(-L,L)$，范数为[主文](README.md)的 $\|\cdot\|_1$，复内积对第一变量线性。$Q$ 在其上对应自伴算子 $A_L$。以下实部严格小于 $1/2+s$ 的非临界零点，始终按反射对计入。

## 1. 迹范数控制

对任意非平凡零点，$z_\rho=\gamma-i(\beta-1/2)$，$|\beta-1/2|\le s$。有
$$
 |F(z_\rho)|\ll_s \frac{e^{sL}}{1+|\gamma|}\|f\|_1.
$$
对小 $|\gamma|$ 直接用 $\int_{-L}^L e^{2s|x|}dx\le e^{2sL}/s$ 及 Cauchy。对 $|\gamma|\ge1$ 先换成 $f'$ 的变换，端点迹为零，再除以 $|z_\rho|$。[零点展开](spectrum.md)的每项因而是一个秩至多一的算子，迹范数至多为 $O_s(e^{2sL}/(1+\gamma^2))$。该和绝对收敛，$A_L$ 为迹类。对固定的 $|\beta-1/2|<s$，上界中的 $s$ 可换成介于偏离量与 $s$ 之间的任意正数。因此将算子乘 $e^{-2sL}$ 后，由支配收敛，全部严格内点在迹范数下只贡献 $o(1)$。并不要求有统一的横向间隔。

## 2. 两端分离

在 $H=H^1_0(0,\infty)$ 采用同样的范数。定义
$$
 R_\gamma(g)=\int_0^\infty g(u)e^{-(s+i\gamma)u}du,\qquad
 \langle B(t)g,h\rangle=
 \sum_{\gamma\in\Gamma}m_\gamma e^{2i\gamma t}
                   R_\gamma(g)\overline{R_{-\gamma}(h)} ,
$$
其中 $m_\gamma$ 是对应零点的重数。先对光滑紧支撑函数分部积分再取极限，得 $\|R_\gamma\|\ll_s(1+|\gamma|)^{-1}$。因此 $B(t)$ 的级数在迹范数下一致绝对收敛，是三角多项式的一致极限。若 $\Gamma$ 为空就取零算子。

定义 $U_+f(u)=f(L-u)$ 与 $U_-f(u)=f(-L+u)$，均在 $u>2L$ 时取零。这是从 $H_L$ 到 $H$ 的两个等距映射。对 $\gamma\in\Gamma$，
$$
 F(\gamma-is)=e^{(s+i\gamma)L}R_\gamma(U_+ f),\qquad
 F(\gamma+is)=e^{(s-i\gamma)L}R_{-\gamma}(U_- f).
$$
因此在迹范数下
$$
 e^{-2sL}A_L=U_-^* B(L)U_+ + U_+^*B(L)^*U_- + o(1). \tag{1}
$$
同一个 $f$ 的两个像互相关联，不能直接视为独立变量。以下用支撑分离处理这一点。

任给 $\varepsilon>0$，先对 $\Gamma$ 截取有限段，再以 $H$ 中的光滑紧支撑函数逼近这有限多个泛函的 Riesz 向量，得到有限秩族 $B_0(t)$，可使 $\sup_t\|B(t)-B_0(t)\|_{\rm tr}<\varepsilon$。具体地，一个秩一项的迹范数是两向量范数的乘积，按两向量分别替换即得逼近误差。取有限维空间 $V$ 包含所有这些逼近向量，支撑共同包含于 $[0,K]$。$B_0(t)$ 在 $V^\perp$ 上为零，值域在 $V$。

当 $L>K$ 时，$U_+^*,U_-^*$ 在 $V$ 上的限制均为等距映射，两个像的支撑不交，导数支撑也不交。故在 (1) 中用 $B_0$ 代替 $B$ 后的两项之和，恰在这两个像上对应
$$
 \begin{pmatrix}0&B_0(L)^*\\ B_0(L)&0\end{pmatrix},
$$
在正交补上取零。这一有限矩阵的非零特征值即 $\pm\operatorname{sing}_k(B_0(L))$。用算子范数估特征值与奇异值的变化，误差至多为相应的迹范数误差，令 $\varepsilon\downarrow0$，得
$$
 \sup_{k\ge1}\left|
 e^{-2sL}\lambda_k^\pm(A_L)-\operatorname{sing}_k(B(L))
 \right|\longrightarrow0 . \tag{2}
$$
此处 $\lambda_k^\pm$ 分别表示正、负特征值的绝对值按降序排，不足处补零。按极小极大原理 $\lambda_k^-(A_L)=b_k(L)$。同一逼近还给出
$$
 e^{-2sL}\operatorname{Tr}(A_L)_\pm=\|B(L)\|_{\rm tr}+o(1),
$$
因为自伴迹类算子的正部迹为 $\sup_{0\le P\le I}\operatorname{Tr}(PA_L)$，变化量不超过迹范数误差，负部同理。

## 3. 相位变化不会消去固定阶的奇异值

把 $e^{2i\gamma t}$ 任意换成单位复数 $\zeta_\gamma$，所得 $B_\zeta$ 关于整个相位族在乘积拓扑下连续，因迹范数级数有一致可和的尾部。我们证明其秩恰为 $\#\Gamma$，其中无限秩记为无穷。秩上界由展开直接得到。

写 $v_\gamma$ 为 $R_\gamma$ 的 Riesz 向量。若 $B_\zeta$ 的值域为有限维空间 $W$，取 $g_z(u)=u e^{-zu}$，$\Re z>0$，则
$$
 B_\zeta g_z=
 \sum_{\gamma\in\Gamma}
 \frac{m_\gamma\zeta_\gamma}{(z+s+i\gamma)^2}\,v_{-\gamma}\ \in W.
$$
因 $\|v_{-\gamma}\|\ll_s(1+|\gamma|)^{-1}$，右端在避开所示离散极点的紧集上一致绝对收敛，给出向量值亚纯延拓。投影到 $W^\perp$ 用恒等定理，可知每个极点的二阶主部向量都在 $W$。这就给出 $v_{-\gamma}\in W$。这些向量的任意有限子集线性无关，因相应的指数函数在任意开区间上线性无关，可用光滑紧支撑函数配对后作 Vandermonde 检验。因此 $\dim W\ge\#\Gamma$，也排除了 $\Gamma$ 无穷时的有限秩情形。

单位圆的乘积紧，故对每个固定的 $k\le\#\Gamma$，
$$
 \inf_{t\in\mathbb R}\operatorname{sing}_k(B(t))
 \ge\min_\zeta\operatorname{sing}_k(B_\zeta)>0 .
$$
若 $k>\#\Gamma$，对应奇异值恒为零。结合 (2)，即得[主文第 3 节](README.md)的判别。该判别在 $s>0$ 的假设下成立，未预设 $\Gamma$ 非空或纵坐标有任何算术独立性。
