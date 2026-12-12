# 主特征在首个密度零区间的次级尺度

沿用 [计数定理](count.md)，令 $\eta=1$。对 $a_0=\pi/2$ 及 $a_0\le a<b\le3a_0$，式 (12) 的 $X/L$ 阶主项为零。这里求出仍然存在的零点数。主特征下共轭素理想配对，故负高度的对称窗也有同样结论。

**定理 2**　固定 $a_0<b\le3a_0$、$\varepsilon>0$。允许 $a=a(X)$ 满足 $a\le b-\varepsilon$、$a\ge a_0-o(1)$。定义
$$
 M=(1-a_0/a)L,\quad
 e^{-\lambda_*/3}=\frac{a}{L}(\lambda_*-M),\qquad
 d=\lambda_*-M,\quad Y=Xe^{-\lambda_*},\quad \ell=\log Y .
$$
方程取唯一的 $\lambda_*>\max(M,0)$。则
$$
 \boxed{\quad
 N_X([a/L,b/L])\sim
       \frac{3aY}{\pi L\ell}\left(1+\frac d4\right).
 \quad}                                                             \tag{13}
$$
这是对任意上述序列的等价式。固定 $a_0<a<b$ 时，令 $\tau=a_0/a$，得到
$$
 N_X([a/L,b/L])\sim \frac{3a}{\pi\tau}\frac{X^\tau}{L^2}.
$$
特别是 $a=\pi,\ b=3\pi/2$ 时得到 $6\sqrt X/L^2$。这一量比按原 $\delta$ 计算的全带抵消预算小得多，需要另选实部截线。

## 转折的三个区域

由 $d e^{d/3}=(L/a)e^{-M/3}$ 和 $Y=X(ad/L)^3$，定理给出 $a=a_0+\gamma(\log L)/L$、固定实数 $\gamma$ 时的下列首项。表内每式均与 $N_X$ 渐近等价，$d_0$ 是 $d_0e^{d_0/3}=1/a_0$ 的正根。

| 条件 | 零点总重数的首项 |
| --- | --- |
| $\gamma<3a_0$ | $\displaystyle\frac{3(3a_0-\gamma)^4}{4\pi}\frac{X(\log L)^4}{L^5}$ |
| $\gamma=3a_0$ | $\displaystyle\frac{3a_0^4d_0^3(1+d_0/4)}{\pi}\frac{X}{L^5}$ |
| $\gamma>3a_0$ | $\displaystyle\frac{3a_0}{\pi}\frac{X}{L^{2+\gamma/a_0}}$ |

事实上 $M=(\gamma/a_0)\log L+o(1)$。依次有 $d\sim(3-\gamma/a_0)\log L$、$d\to d_0$、$d\to0$。而固定 $a>a_0$ 时 $M=(1-\tau)L$，$d\to0$ 且 $Y\sim X^\tau$。这解释两个对数尺度之间的差异。

## 最大有效范数

对定理条件中的序列，$M$ 的负部为 $o(L)$，正部至多 $(1-a_0/b)L$。所以方程在所述区间有唯一解，$\lambda_*\to\infty$。确实，若 $\lambda_*$ 有界，则方程右侧趋零而左侧不趋零。故 $d=o(L)$ 且
$$
 \ell/L=a_0/a-d/L\gg1,\qquad
 d\lambda_*/L=\lambda_*e^{-\lambda_*/3}/a=o(1).
$$

沿用式 (9)。对 $Q\ge Y$，写 $v=\log(Y/Q)\le0$，令 $w=t\log Q$。大于 $X$ 的 $Q$ 不可能贡献，因为已知 $Q\le2X$，此时 $w\in[a_0-o(1),3a_0+O(1/L)]$，余弦上界趋零而实部要求的阈值至少是 $1$。对 $Y\le Q\le X$ 有
$$
 a_0-\frac{a(d+v)}L\le w\le3a_0,\quad
 \cos w\ge r(v)-O(Q^{-1/3}),\quad
 r(v)=\frac{ad}L e^{-v/3}\left(1-\frac{\lambda_*+v}L\right).
$$
若 $w>a_0$，余弦条件迫使它在 $a_0$ 或 $3a_0$ 的 $O(Q^{-1/3})$ 邻域。后一种要求 $\log Q/L\ge1-O(Q^{-1/3})$，于是 $r(v)=1-o(1)$，矛盾。故总有 $\cos w\le a_0-w+O(Q^{-1/3})$，对 $w\le a_0$ 直接用 $\sin u\le u$。于是
$$
 d(1-\lambda_*/L)\le d+v+O(LY^{-1/3}).
$$
从而 $v\ge-o(1)$。另一方面，$Q<Y/L^6$ 的全部贡献用每个范数至多两个素理想和每个素理想至多 $O(1)$ 个根即可界为 $O(Y/L^6)$。后一个界用到窗宽 $O(1/L)$。

## 计数与实部截线

现在只需 $-o(1)\le v\le6\log L$，此处 $Q=Ye^{-v}$。同时做两次局部计数，一次要求 $s=\Re x-1/3>\delta$，一次要求
$$
 s>\Delta=\max(\delta,Y^{-1/3}L^{-3}).
$$
第二次使余弦阈值至多增加 $O(L^{-2})$，因为 $6Q^{1/3}Y^{-1/3}L^{-3}\log Q\ll L^{-2}$。式 (9) 的误差在这两次都远小于 $L^{-2}$。

在所剩区间 $w$ 的下端为 $a_0-a(d+v)/L$，上端至少 $a_0+\kappa$，其中 $\kappa>0$ 固定。这由 $b-a\ge\varepsilon$、$\ell/L\gg1$ 及 $d=o(L)$ 得出。上端距 $3a_0$ 至少为 $b(\lambda_*+v)/L$，故不可能在该端因式 (9) 的微小误差另得根。窗映至角变量的长度小于 $2\pi$。由于 $r(v)=o(1)$，两次的可用角长均为
$$
 W(v)+O(L^{-2}),\qquad
 W(v)=\left[\frac{a(d+v)}L-\arcsin r(v)\right]_+ .
$$
这里的误差可以用端点各放宽、收紧 $O(L^{-2})$ 的弧夹住。角取 $\phi\equiv-w\pmod{2\pi}$。将 $v$ 区间分为长至多 $L^{-4}$、个数 $O(L^4\log L)$ 的小段，端点随 $v$ 的导数有界，故段内可冻结。对这些弧用 [式 (7)](hecke.md)，总计误差为 $O(Y/L^3)$ 加上 $O(Y L^4\log L\,e^{-c'\sqrt L})$，其中 $c'>0$。两次都得到主积分
$$
 \frac3\pi\int \frac{Y e^{-v} W(v)}{\ell-v}\,dv .
$$
可将 $1/(\ell-v)$ 一致换成 $(1+o(1))/\ell$。负的 $v$ 仅占 $o(1)$ 长度，$W(v)\ll d/L$，贡献可略。在 $0\le v\le6\log L$ 上，用 $\arcsin r=r+O(r^3)$ 得
$$
 W(v)=\frac aL\left\{v+d(1-e^{-v/3})+
 O\left(d e^{-v/3}\left(\frac{\lambda_*+v}{L}+\frac{d^2}{L^2}\right)\right)\right\}.
$$
正部的操作不增误差。花括号内误差乘 $e^{-v}$ 积分为 $o(1+d)$。把两个主项积分上界换成无穷也在此误差内，且
$$
 \int_0^\infty e^{-v}[v+d(1-e^{-v/3})]\,dv=1+d/4.
$$
两次局部计数均与 (13) 右侧渐近等价。

第一次计数给全局上界。对第二次计数使用 [式 (3) 及局部重数界](divisor.md)，因为 $1/\Delta\le Y^{1/3}L^3$，至多损失 $O(Y^{2/3}L^7)=o(Y/L^2)$ 个零点重数。由此得到相同的全局下界，证明定理。
