# 细格同余给出的周期函数

记号见[主文](README.md)、[精确优化](discrete.md)。下面的必要性推导先不限制 $|m-T|\le\sqrt T$，也不预设 $\Delta$ 等于 $\lceil\Delta_*\rceil$。只使用最优实例已经给出的
$$
 m/T\to1,\qquad n_-\le n\le n_+,\qquad n\equiv\Delta\bmod8,
 \qquad n+\tau m\le K_\tau=\frac85 T^2+O(T).
$$
最后一个余项来自[首项定理](../a3/README.md)。

## 1. 连续最优点附近

由[式 (4)](discrete.md)，先有 $\Delta\ge\Delta_*$。记
$$
 n_*=\frac{8m}w,\qquad
 n_-=n_*+\frac m\lambda(\Delta-\Delta_*).
$$
因此 $n\ge n_*$。直接由 $w=A+3r$，有 $w=10/T-5/m+O(T^{-2})$。结合 $n_*\le(8/5)T^2+O(T)$，乘以正数 $mw$，得
$$
 8m^2\le16Tm-8T^2+O(T).
$$
故 $u=m-T=O(\sqrt T)$。以下记 $e=(1+|u|)/T$。展开得
$$
 \begin{aligned}
 Tr&=\frac13+3\frac uT-3\frac{u^2}{T^2}+\frac{172}{27T}+O(e/T),\\
 Tw&=5+5\frac uT-5\frac{u^2}{T^2}+\frac{136}{9T}+O(e/T),\\
 n_*&=\frac85T^2+\frac85u^2-\frac{1088}{225}T+O(1+|u|),\\
 \Delta_*&=\frac85(T-u)+\frac{16}5\frac{u^2}{T}
                  -\frac{2648}{225}+O(e).
 \end{aligned}
\tag{9}
$$
为说明余项的一致性，取 $v=u/T,c=1/T$ 两个变量。$Tr,Tw,n_*/T^2,\Delta_*/T$ 在 $(v,c)=(0,0)$ 附近都是解析有理函数，保留 $1,v,v^2,c$ 后剩余 $O(|v|^3+|cv|+c^2)=O(e/T)$。例如
$$
 Tr=\frac{100/9-10/(1+v+2c)}{10/3-100c/27},\qquad
 Tw=4/(1+v+c)+3Tr .
$$
[程序](verify.py)的 `expansions` 在上述截断代数中逐项复核了系数。

由 $n-n_*=O(T)$ 得 $\Delta-\Delta_*=O(1)$，继而由[式 (4)](discrete.md) 得 $n_+-n_-=O(1)$。令
$$
 J=5\Delta+8m,\qquad X=16T-2648/45,\qquad
 H=J-X-16u^2/T .
$$
则 $J-16T=O(1)$，$H=O(1)$，还得到
$$
 \begin{aligned}
 5(\Delta-\Delta_*)&=H+O(e),\\
 n_+-n_-&=4H+O(e),\\
 n+\tau m
 &=\frac85T^2+T\left(\tau-\frac{1088}{225}
                          +\frac{J-X+H}{10}\right)+O(1+|u|).
 \end{aligned}
\tag{10}
$$
其中系数四来自 $m(\kappa-1)w/(Z\lambda)\to20$，与[式 (8)](discrete.md) 的第二个间隙有关。最后一式用 $n=n_*+TH/5+O(1+|u|)$ 和 $16u^2/T=J-X-H$。

## 2. 保留细格的模八条件

写
$$
 D=m(\Delta+8)-n_-=\frac{2mr}{1+2r}(\Delta+8),\qquad
 Y=J-16T .
$$
用 $\Delta=(8T-8u+Y)/5$ 和 (9)，有
$$
 D=\frac{16}{15}T+\frac{48}5u+\frac2{15}Y
           -\frac{32}3\frac{u^2}{T}+\frac{3376}{135}+O(e).
$$
等价地，
$$
 D+6\Delta=\frac23(J+H)-\frac{128}9+O(e).
\tag{11}
$$
检查这个常数时必须保留 $X$ 中的 $-2648/45$。`expansions` 用关于 $Y$ 的仿射性在 $Y=0,1$ 两点复核。

因 $m\equiv3,\ n\equiv\Delta\bmod8$，
$n-m(\Delta+8)-6\Delta$ 是八的倍数。因此 $n-n_-$ 与 $D+6\Delta$ 相差八的整数倍。对某个 $b$ 有
$$
 b\in\frac23J-\frac{128}9+8\mathbf Z,\qquad
 n-n_-=b+\frac23H+O(e).
$$
由 (10) 的第二式，须满足
$$
 H\ge \max(3b/10,-3b/2)-O(e).
$$
对 $b$ 最小化右边，只需比较最靠近零的正、负代表。它们分别是 $r_J/9$ 与 $r_J/9-8$，其中 $r_J=(6J-128)\bmod72$。这恰给出
$$
 \boxed{ H\ge h_J-O(e),\qquad h_J=\min(r_J/30,(72-r_J)/6). }
\tag{12}
$$

## 3. 周期表与双边界

定义 $\theta_j=j-h_j,\ \sigma_j=j+h_j$。为便于复核，后三列同乘十五。

| $j$ | $r_j$ | $15h_j$ | $15\theta_j$ | $15\sigma_j$ |
|---:|---:|---:|---:|---:|
|0|16|8|−8|8|
|1|22|11|4|26|
|2|28|14|16|44|
|3|34|17|28|62|
|4|40|20|40|80|
|5|46|23|52|98|
|6|52|26|64|116|
|7|58|29|76|134|
|8|64|20|100|140|
|9|70|5|130|140|
|10|4|2|148|152|
|11|10|5|160|170|

由表 $\theta$ 严格递增，$\sigma$ 非降。两者每十二步增加十二。设 $\iota(x)=\min\{j:\theta_j\ge x\}$。由 (12) 和 $H$ 的定义，对某个绝对常数 $c_0$，
$$
 X\le\theta_J+\frac{c_0(1+|u|)-16u^2}{T}
      \le \theta_J+C/T .
$$
所以 $J\ge\iota(X-C/T)$。用 (10)、(12)，再结合[下一篇的可达性](attain.md)，得到下述统一双边界。记
$$
 M_\tau(T,j)=\frac85T^2+T\left(\tau-\frac{1088}{225}
                               +\frac{\sigma_j-X}{10}\right).
$$
则有绝对常数 $C,C'>0$ 使
$$
 \boxed{\displaystyle
 M_\tau(T,\iota(X-C/T))-C'\sqrt T
   \le K_\tau(\eta)\le
 M_\tau(T,\iota(X+C/T))+C'\sqrt T .}
\tag{13}
$$
这里下界只依赖必要性，下一篇构造只用[离散优化第 4 节](discrete.md) 的充分性和本篇的代数展开，无循环引用。

当 $X$ 距分界超过 $C/T$ 时，两个下标相同，得[主文式 (1)](README.md)。表中
$$
 \min_j(\sigma_j-\theta_j)=4/15,\qquad
 \max_j(\sigma_{j+1}-\theta_j)=14/3 .
$$
因此 (13) 对任意 $T$ 都给出[主文式 (2)](README.md) 所需的上下界。要达到下极限，取 $j\equiv10\bmod12$，让 $X$ 从 $\theta_j$ 左方逼近。上极限取 $j\equiv6\bmod12$，让 $X$ 从 $\theta_j$ 右方逼近。两者均可先固定小的正距离，再令 $j$ 沿各自剩余类趋于无穷，最后让距离趋零。

## 4. 搜索范围的封闭

由 (10)、(13) 和上面的最大值，任一最优实例的必要参数满足
$$
 16u^2/T+2H=J-X+H\le14/3+o(1).
$$
因 $H\ge h_J-o(1)\ge2/15-o(1)$，有 $|u|<\sqrt T$。又有 $H\le7/3+o(1)$，所以
$$
 0\le\Delta-\Delta_*\le7/15+o(1)<1/2.
$$
这证明 $\Delta=\lceil\Delta_*\rceil$ 和[式 (5)](discrete.md)。必要性得到的实际坐标 $g$ 使 $d(I)$ 不超过最优实例相应上界，构造则从有限区间中的每个候选得到九坐标实例。两边合起来即证明[精确式 (6)](discrete.md)。
