# 一个无零点、双指数衰减的权重

用[主文](README.md)的 $h,k,w$。沿 $h(v)$ 的积分线平移到 $\Im u=b\,\operatorname{sgn}v$，其中 $0<b<\pi/2$。由
$\Re\cosh(x+iy)=\cosh x\cos y$，连接两条直线的两段在无穷远消失，$h(v)\ll_b e^{-b|v|}$。故 $w$ 在 $|\Re z|<\pi$ 内全纯。

## 1. 无零点

在虚轴 $z=it$ 上将乘积变为频域卷积，
$$
 w(it)=\frac1{2\pi}\int_{\mathbb R} e^{-2\cosh u-2\cosh(t-u)}\,du
     =\frac1\pi\int_0^\infty e^{-4\cosh(t/2)\cosh v}\,dv.
$$
写 $B(\lambda)=\int_0^\infty e^{-\lambda\cosh v}\,dv$，即右半平面上的 $K_0$。由解析延拓，
$$
 w(z)=B(4\cos(z/2))/\pi,\qquad |\Re z|<\pi .                 \tag{1}
$$
这里 $\Re\cos(z/2)=\cos(\Re z/2)\cosh(\Im z/2)>0$。

直接证明 $B$ 在右半平面无零点。令 $y(r)=B(r\lambda)$，$\Re\lambda>0,r\ge1$。把
$\partial_v(\sinh v\,e^{-r\lambda\cosh v})$ 从零积到无穷得 $(r y'(r))'=r\lambda^2 y(r)$。$y,y'$ 在无穷处指数衰减。若 $y(1)=0$，乘 $\overline y$ 后分部积分得到
$$
 -\int_1^\infty r|y'|^2\,dr=\lambda^2\int_1^\infty r|y|^2\,dr.
$$
后一个积分严格正。否则 $B$ 沿整条射线为零，违反它在正实轴为正与全纯性。于是 $\lambda^2$ 是非正实数，与 $\Re\lambda>0$ 矛盾。

## 2. 高阶导数

若 $|\sigma|\le2$，则 $4\cos(\sigma/2)\ge4\cos1>2$。因此
$$
 |w(\sigma+iu)|\ll \exp(-e^{|u|/2}).
$$
事实上 (1) 中 $\Re\lambda\ge e^{|u|/2}$，再用 $\cosh v\ge1+v^2/2$ 即可。对整数 $r\ge1$ 和实数 $u$，
$$
 (2+|u|)^r e^{-e^{|u|/2}/2}\le [8\log(r+2)]^r .
$$
令 $x=2+|u|$。在 $x\le 8\log(r+2)$ 时直接成立。超过此值时左式的对数导数为
$r/x-e^{(x-2)/2}/4<0$，因为 $(r+2)^4>4er$。在 $\sigma=-2\operatorname{sgn}v$ 上作反演。由余下的一半双指数可积，得常数与 $r$ 无关的估计
$$
 |k^{(r)}(v)|\ \le\ C e^{-2|v|}[8\log(r+2)]^r,\qquad r\ge0.      \tag{2}
$$
反演直接用于 $e^{-\sigma v}k(v)$，其傅里叶变换为 $w(\sigma+iu)$，故微分得到的因子为 $(\sigma+iu)^r$。

## 3. 先补成无穷和再截断

令 $P(t)$ 表示将主文有限读数 $A(t)$ 延长到所有 $m\ge2$。利用 $\Lambda(m)\le\log m$，在 $t\ge0$ 时有
$$
 \begin{aligned}
 \sum_{m\ge2}\frac{\Lambda(m)}{\sqrt m} e^{-2|t-\log m|}
 &\le e^{-2t}\sum_{m\le e^t}m^{3/2}\log m
      +e^{2t}\sum_{m>e^t}m^{-5/2}\log m\\
 &\ll(1+t)e^{t/2}.
 \end{aligned}
$$
$t<0$ 时整个和是 $O(e^{2t})$。逐阶导数在有界区间一致绝对收敛，故有
$$
 |P^{(r)}(t)|\le C(1+t)e^{t/2}[8\log(r+2)]^r\quad (t\ge0).
$$
同时
$$
 0\le P(t)-A(t)\ll e^{2t}\sum_{m>e^{2t}}m^{-5/2}\log m
       \ll (1+t)e^{-t}\quad(t\ge1). \tag{3}
$$
截断点随 $t$ 跳变。导数估计只施于光滑的 $P$，(3) 用于实际读数的离散误差。
