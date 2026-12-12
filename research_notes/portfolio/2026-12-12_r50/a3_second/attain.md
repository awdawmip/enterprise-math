# 把右端点放到有理坐标上

本篇证明[双边估计 (13)](phase.md) 的上界。选择 $J$ 后既要有细格整数 $n$，还要有分母不超过 $n$ 的右端点。下面给出两步的统一控制。

## 1. 选粗容量和细格余量

用[相位表](phase.md)，取
$$
 J=\iota(X+C/T),\qquad z=\theta_J-X,\qquad s=\sqrt{Tz}.
$$
其中 $C$ 是待选的大常数。相邻分界的间距至多二，故对充分大的 $T$ 有 $C/T\le z\le3$，从而 $\sqrt C\le s\le\sqrt{3T}$。取正数 $B$ 充分大，又取 $\sqrt C\ge8(B+40)$。以下误差常数在这些选择下可与 $B,C$ 无关。

令 $m$ 为不超过 $T+s/4-B$ 且满足
$$
 m\equiv3\bmod8,\qquad 8m\equiv J\bmod5
$$
的最大整数。两式给出一个模四十剩余类。取 $\Delta=(J-8m)/5$。写 $u=m-T,\ e=(1+|u|)/T$，则
$$
 s/8\le u\le s/4-B,\qquad B\le s/4-u<B+40 .
$$
尤其 $|u|<\sqrt T$。令 $H=J-X-16u^2/T$，有
$$
 H-h_J=z-16u^2/T=\frac{16}{T}(s/4-u)(s/4+u).
$$
故 $H-h_J$ 介于 $4Bs/T$ 和 $8(B+40)s/T$ 之间，$e\asymp s/T$。此时 $u=O(\sqrt T)$，$J-16T=O(1)$，满足[式 (9) 至 (11)](phase.md)的展开条件。由 $5(\Delta-\Delta_*)=H+O(e)$，又因 $2/15\le h_J\le29/15$，有 $0<\Delta-\Delta_*<1/2$。

取实现[式 (12)](phase.md) 中最小值的代表 $b$，即
$$
 b\in\frac23J-\frac{128}9+8\mathbf Z,\qquad
 0\le b+\frac23h_J\le4h_J .
$$
写 $\tfrac23J-\tfrac{128}9-b=8a$，取整数
$$
 n=m(\Delta+8)+6\Delta-8a.
$$
因 $m\equiv3\bmod8$，有 $n\equiv\Delta\bmod8$。由[式 (11)](phase.md) 直接得到
$$
 \begin{aligned}
 n-n_-&=b+\tfrac23H+O(e),\\
 n_+-n&=\tfrac{10}3H-b+O(e).
 \end{aligned}
$$
把 $H$ 换成 $h_J$ 时两式的主项均非负。取 $B$ 充分大后，两式都至少为 $c_1 B e$，其中 $c_1>0$ 绝对。至此细容量可行，且可用[式 (10)](phase.md)的最后一行估计 $n+\tau m$。

## 2. 右端分母的逼近

由[区间式 (8)](discrete.md)，在 $y$ 坐标中，右端点的允许区间
$$
 [\,\max(g_0,g_1),g_+\,]
$$
长度至少为 $c_2 B e/T^2$，$c_2>0$ 绝对。设其中点为 $g$，则 $g=4-r+O(1/T^2)$，因为 $n-n_-=O(1)$。代入[式 (9)](phase.md)得到
$$
 \frac m{g-2}+1=\frac m2+\frac{13}{12}+\delta,\qquad
 \delta=\frac56\,\frac uT+O(1/T).
\tag{14}
$$
具体地，先将左边改成 $m/(2-r)+1+O(1/T)$，再用 $mr/4=1/12+(5/6)u/T+O(1/T)$。由于 $u\ge s/8$，取 $C$ 充分大就有 $0<c_3 e\le\delta\le c_4 e$，其中 $c_3,c_4$ 为绝对常数。

让 $v$ 取 $[2m,3m]$ 内所有九十六的倍数。每个 $(m/2+13/12)v$ 都是八的倍数，而 $\delta v$ 以步长 $96\delta$ 变化，扫过的区间长度至少 $(m-192)\delta\gg s$。增大 $C$ 后，该长度保证覆盖八的倍数。因此存在这样的 $v$ 和整数 $a'$ 满足
$$
 \left|\left(\frac m{g-2}+1\right)v-8a'\right|\le96\delta .
$$
令 $d=8a'-v$。则 $d=mv/(g-2)+O(e)$，故
$$
 (1+o(1))m^2\le d\le(3/2+o(1))m^2<n
$$
且 $d>0$。有理点 $x_4=a'/d$ 对应 $y=2+mv/d$，与所选中点 $g$ 的误差至多 $c_5 e/T^2$，其中 $c_5$ 绝对。预先选 $B$ 大到 $c_2 B>2c_5$，再选满足上述要求的 $C$，则该坐标确实在允许区间之内。

常数选择在此可以统一。展开只需要 $|u|\le\sqrt T$、$|J-16T|$ 有绝对上界以及 $H=O(1)$，这些由 $z\le3$、$s\ge8(B+40)$ 得到。区间长度下界里的 $c_1,c_2$ 只用 $H-h_J$ 的下界和[式 (8)](discrete.md)中系数的正极限。$c_3,c_4,c_5$ 可先按 $u\ge s/8$ 和 (14) 的绝对误差取定，只需随后把 $s$ 的下界取大。

## 3. 代价

上述 $d(I)\le d<n$，由[九坐标构造](discrete.md)有 $K_\tau\le n+\tau m$。再由 $H=h_J+O((B+40)e)$ 和[式 (10)](phase.md)，
$$
 n+\tau m=\frac85T^2+
 T\left(\tau-\frac{1088}{225}+\frac{\sigma_J-X}{10}\right)
 +O(\sqrt T).
$$
这就给出所需上界。若扩大 $C$ 以统一上下界，取 $\iota(X+C/T)$ 只会使上界更宽，因 $\sigma_j$ 非降。

[程序](verify.py)用最小分母递归直接取右端点。它检验相位表十二行各自相邻区间的中点，以及距离两个极端分界 $1/100$ 的点。所有 $T$ 按有理数取值。输出中 `scaled_correction` 为 $(K-\tfrac85T^2)/T-\tau$，这里 $K$ 为该窗口的最小候选代价，`predicted` 为 $F(X)$。程序另以低、高行向两边各扩展两行，共六行，独立求 $R,E$，观察到的数值与证明中分母逼近的选择无关。每个见证的 `R,E` 是在 $y$ 坐标下的半径，`vertices` 按 $A_0,B_1,C_2,B_3,A_4,C'$ 排序，存每个坐标的容量和低行分子。
