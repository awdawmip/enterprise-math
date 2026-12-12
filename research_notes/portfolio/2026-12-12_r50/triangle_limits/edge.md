# 第一圈的可行测度与三个独立的方向选择

以下按[主文](README.md)取原点为中心的圆或固定方向方窗，尺度 $R$ 连续增大，$N_R/V_R\to1,\ P_R/V_R\to0$。记闭圆盘 $D=\{|\xi|\le d\}$。

## 1　为何必须是紧连通子集

$\mathcal P(\Theta)$ 是紧度量空间。由[极限稿](laws.md)第 3 节，也可直接在[有限估计 (9)](local.md)取一个盖住 $D$ 的固定非负测试，$\Sigma_R=1_DJ_R$ 的总质量一致有界。故二者的联合极限子列总存在。若 $\nu_R\to\nu,\ \Sigma_R\to\sigma$，则由 $0\le\Sigma_R\le J_R$ 及 (3)，有
$$
               0\le\sigma\le 1_D(I_\nu-\delta_0)=H_\nu .
$$
每个 $J_R$ 都是实测度 Fourier 变换的模平方乘 Lebesgue 测度，因而是偶测度，$\sigma$ 也必须如此。映射 $\nu\mapsto H_\nu$ 对弱收敛连续，因为在一张格上恰取六个随角度一起转动的点。因此主文的 $\mathcal C$ 是紧凸集。

还须证明聚点集连通。比较 $R\le R'\le R+1$，添入的点数为 $o(V_R)$，面积变化 $O(R)$。两种窗都嵌套。对 $\Sigma_R$，令 $W=Z_{R'}\setminus Z_R$。按箱分解，取光滑紧支撑非负函数盖住 $D$ 并展开平方，得
$$
 \int_D|\widehat{\mu_W}|^2
       \ll\sum_i \#(W\cap\text{箱 }i)^2\ll\#W+P_{R'}=o(V_R).
$$
第一步因核在相距 $j$ 个箱宽的箱对之间为 $O((1+j)^{-4})$，用两箱点数平方和控制乘积即可。背景之差由 Plancherel 控制。再用
$\||f|^2-|g|^2\|_1\le(\|f\|_2+\|g\|_2)\|f-g\|_2$
及 $V_{R'}/V_R\to1$，得 $\|\Sigma_{R'}-\Sigma_R\|_{\rm TV}=o(1)$。

为比较角分布，取光滑径向 $\chi$，支撑在 $d/2<|z|<3d/2$，在 $|z|=d$ 上为一。由 (7)，对 $\Theta$ 上上确界范数和 Lipschitz 常数都不超过一的 $f$ 一致有
$$
 \nu_R(f)=\frac{1}{6N_R}\sum_{x\ne y\in Z_R}
         \chi(y-x) f(\arg(y-x)\bmod \pi/3)+o(1).                    \tag{13}
$$
右边因新增点引起的有界距离对数为 $O(\#W+P_{R'})$。在 $Z_{R'}$ 的分离部分每点只遇有界多个近邻，涉及移去点的近对总数由 (4) 控制。故 $\nu_R,\nu_{R'}$ 的有界 Lipschitz 距离也趋零。此论证避免了要求角度选择随窗连续。

因此整数尺度的聚点集与连续尺度相同，且相邻整数项间距趋零。预紧度量空间中这种序列的聚点集必连通。否则可将聚点集分为两个距离正的非空紧集，序列最终总在它们的两个分离小邻域内，且反复访问双方，与单步距离趋零矛盾。

## 2　任意偶子测度均可拆成八种选择的混合

对单位向量 $u(\alpha)=(\cos\alpha,\sin\alpha)$，写
$$
 v_j(\theta)=u(\theta+\pi/2+j\pi/3),\qquad
 L_j(\theta)=\delta_{d v_j(\theta)}+\delta_{-d v_j(\theta)},
 \qquad j=0,1,2.
$$
于是 $H_\nu=\int\sum_j L_j(\theta)d\nu(\theta)$。单个 $L_j$ 在模 $\pi/3$ 上会换号或换序，以下先取 $\theta\in[0,\pi/3)$ 的 Borel 代表，再把角度作为全圆参数处理。

给定 $(\nu,\sigma)\in\mathcal C$，取 $0\le f=d\sigma/dH_\nu\le1$ 的偶版本。按 $\nu$ 选择角度。给定角度后，以概率 $f(dv_j(\theta))$ 选择第 $j$ 对方向，三个选择条件独立即可。记结果为 $\beta\in\{0,1\}^3$。这给出全圆角度与八种标记上的概率测度 $\tau$，满足
$$
 \int\left(\delta_{\theta\bmod\pi/3},
            \sum_{j=0}^2\beta_jL_j(\theta)\right)\,d\tau(\theta,\beta)
                  =(\nu,\sigma).                                    \tag{14}
$$
公式中被积的测度对全圆参数连续，未要求 $f$ 或取代表的操作连续。

## 3　微小形变怎样把指定的对跖点移入闭圆

取 $s_j=1-2\beta_j$，定义实对称矩阵
$$
 K_\beta=\begin{pmatrix}
 s_0 &(s_1-s_2)/\sqrt3\\
 (s_1-s_2)/\sqrt3 &(2s_1+2s_2-s_0)/3
 \end{pmatrix}.
$$
对 $j=0,1,2$，直接代入得
$u(j\pi/3)^\top K_\beta u(j\pi/3)=s_j$。
将它按 $\theta+\pi/2$ 旋转共轭，得 $H$，满足 $v_j^\top H v_j=s_j$。Frobenius 范数小于三。令 $0<\epsilon\le1/100$，构造原空间晶格及其倒格
$$
          \Lambda=(I+\epsilon H)^{-1}A_\theta,\qquad
          \Lambda^*=(I+\epsilon H)A_{\theta+\pi/2}.                   \tag{15}
$$

$\Lambda$ 的强度为 $\det(I+\epsilon H)=1+O(\epsilon)$，最小间距至少 $d/(1+3\epsilon)>0.97d$，覆盖半径小于 $d$。原来倒格的第一圈现在满足
$$
 |(I+\epsilon H)d v_j|^2/d^2
           =1+2\epsilon s_j+\epsilon^2\|Hv_j\|^2 .
$$
若 $\beta_j=1$，则半径小于 $d(1-\epsilon/2)$。否则大于 $d(1+\epsilon/2)$。下一圈的半径至少 $(1-3\epsilon)\sqrt3 d>1.5d$。因此三对对跖点在临界半径两侧能独立选择。原空间变化只有 $O(\epsilon)$，每点短对平方代价为 $O(\epsilon^2)$。此处没有强制每张形变格都恰好强度一或最小间距达到 $d$。

[实现稿](realization.md)会把这些格放在同一个确定性点集中，使用变化的频率测试来控制不同区域之间的相干项。只求每个固定测试的极限不足以通过这个闭圆截取。
