# 同一即时平方壳能命中多少个不同比例

[唯一比例定理](proof.md)在 $N\ge64M^3$ 给出精确的唯一性。本篇进一步确定**每个固定重数**的临界首项。格点计数的一小段使用[有限有理区间核验](lattice.py)。

## 1. 结论

沿用奇素数 $p<q,\ N=pq,\ 1\le m\le M$。设 $N\ge16M$，保证平方差的两个因子都小于 $N$，可无歧义地写成 $up,vq$。令 $n$ 为命中得到的不同比例 $u:v$ 的个数。同一比例的多个平方细化只算一次。置 $R=\sqrt{MN}+1$，则
$$
 \boxed{\quad n\le 1+\frac{2R\sqrt{2R}}{N}.\quad} \tag{1}
$$
任给正整数 $k$，若有 $k+1$ 个比例，就有
$$
 \frac{N}{M^3}\le\frac{64}{k^4}\left(1+\frac1{\sqrt{MN}}\right)^6 .
$$
而且
$$
 \boxed{\quad
 \limsup_{\substack{M\to\infty,\ N\ge16M,\ n\ge k+1\\ N=pq,\ 1<q/p<2}}
 \frac{N}{M^3}=\frac{64}{k^4}.
 \quad} \tag{2}
$$
去掉 $q/p<2$ 的限制也一样。锐性对全体乘子和模 8 代表集同时成立。例如三种不同比例的临界首项是 $4M^3$，五种是 $M^3/4$。

## 2. 平面格的方向数

**引理。** 设 $\Lambda$ 是满秩平面格，基本面积为 $\Delta$。在
$$
 K=\{(x,y):0<x\le1,\ y^2\le x\}
$$
中含格点的不同射线数为 $m$，射线从原点出发。则
$$
 (m-1)\Delta\le2. \tag{3}
$$

两条射线的代表行列式绝对值至少为 $\Delta$，又至多为 2。同一半面 $y\ge0$ 或 $y\le0$ 中的两项行列式绝对值至多 1，所以 $m=2,3$ 已证，$m\le1$ 显然。若 $\Delta>1/2$，同半面有两项，绝对斜率较小者记 $|y|=b$，较大者的横坐标记 $z^2$。则
$$
 \Delta\le z-bz^2,\qquad 0<z\le1.
$$
若 $b\ge1/2$，右端最大值至多 $1/2$。故 $b<1/2$，且 $b\le1-\Delta$。同半面不能有三项，因为中间一项的 $|y|<1/2$，再与更内的一项就达不到所需行列式。若恰有四项，正负侧各二项，两内侧项的行列式绝对值至多 $2(1-\Delta)$，给出 $\Delta\le2/3$。故后文只需 $\Delta\le1/2$。

### 按格线计数

从格点沿射线缩短到本原点仍在 $K$ 内。等价地，在对称集合 $K\cup(-K)$ 中每对相反本原点只计一次。取无穷范数最短的非零格向量，长度记 $a$。用 Minkowski 凸体定理于正方形，$a^2\le\Delta$。令
$$
 \lambda=a/\Delta,\qquad a\le\min(\lambda/2,1/\lambda).
$$
两轴独立反射不改变对称集合。最短向量可取为 $(a,a\tau)$ 或 $(a\tau,a)$，$0\le\tau\le1$。因其本原，可补成格基。第一种情形按 $y=\tau x+j/\lambda$ 排列格线，第二种按 $x=\tau y+j/\lambda$。选好另一基向量的符号后 $j$ 正是第二个基坐标。取 $j>0$ 每对只计一次。$j=0$ 至多一对，第二种情形若 $a>\tau$，则连这一对也不存在。

记 $J=\lfloor(1+\tau)\lambda\rfloor$。因两坐标绝对值至多 1，只需 $1\le j\le J$。格线上分别以 $x$ 或 $y$ 作参数，相邻格点的参数差为 $a$。$j$ 偶时本原点的第一个基坐标只能是奇数，参数差至少 $2a$。一段参数长度 $L$ 因而贡献至多
$$
 1+\left\lfloor L/(s_j a)\right\rfloor,\qquad
 s_j=1\ (j\text{ 奇}),\quad s_j=2\ (j\text{ 偶}). \tag{4}
$$
目标等价于 $a(m-1)\le2\lambda$。

### $\lambda\ge6$

暂以整个 $[-1,1]^2$ 放大区域。格线常数项为 $z\ge0$ 时的参数长度 $L(z)$ 单调不增，$L(0)=2$ 且 $\int_0^\infty L(z)\,dz=2$，可由面积或直线截段直接求出。因此
$$
 \sum_{j\ge1}L(j/\lambda)\le2\lambda,\qquad
 \sum_{j\ge1}L(2j/\lambda)\ge\lambda-2.
$$
代入 (4)，$J\le2\lambda$，故
$$
 a(m-1)\le2\lambda-\tfrac12(\lambda-2)+2\lambda a\le2\lambda .
$$

### $J\le1$

$J=0$ 时直接成立。$J=1$ 时 $\lambda\ge1/2$，写 $c=1/\lambda>1/2$。

* 对 $y=\tau x+c$，若只有负 $x$，参数长度至多 1。$\lambda\ge2/3$ 时由 $1+a\le1+\lambda/2\le2\lambda$ 即得。$\lambda<2/3$ 时 $c>3/2$，而 $c\le\sqrt{|x|}+|x|$，可用长度至多 $1/2$。若还有正 $x$，则 $c\le\max_{0\le z\le1}(z-\tau z^2)$ 迫使 $\tau<1/2,\ c\le1-\tau$。正负两段的 $|x|$ 下界分别为 $z_+^2,z_-^2$，其中 $z_\pm\mp\tau z_\pm^2=c$，$0\le z_\pm\le1$。于是 $z_++z_-\ge2c$。两段总长至多 $2-2c^2<1/c=\lambda$，再加 $2a\le\lambda$ 足够。
* 对 $x=\tau y+c$，负 $x$ 要求 $y^2+\tau y+c\le0$，不可能。$\lambda<1$ 时 $y<0$，若 $\lambda<2/3$ 还须 $y<-1/2$，沿用上面的单段长度界。$\lambda\ge1$ 时，若 $a>\tau$，零线没有本原点，直接用长度 2 即可。若 $a\le\tau$，令 $r=1-c$，长度至多 $1+\min(1,r/\tau)$，加上 $a$ 后至多 $2+r\le2\lambda$。

### 剩余紧区间的有理核验

只剩 $1\le\lambda\le6,\ J\ge2$。写
$$
 l\le\lambda\le h,\quad t\le\tau\le u,\quad
 A=\min(h/2,1/l),\quad c=j/h,\quad C=j/l .
$$
于是 $a\le A$，$c\le j/\lambda\le C$，只需核到 $j\le h(1+u)$。下列外包都与参数的 $[-1,1]$ 范围取交，允许重复覆盖。

1. $y=\tau x+j/\lambda$ 时，对 $z=|x|\in[0,1]$，正、负两侧分别用
   $$
   (c+tz)^2\le z,\qquad(c-uz)^2\le z.
   $$
   第二个式子必要，因为 $c-uz\le j/\lambda-\tau z\le\sqrt z$，同时 $c-uz\ge-z\ge-\sqrt z$。
2. $x=\tau y+j/\lambda$ 时，负 $x$ 要求 $y<0$，用 $y^2+uy+c\le0$。正 $x$ 要求 $y^2\le\tau y+j/\lambda\le1$，所以用
   $$
   (t-\sqrt{t^2+4C})/2\ \le y\le\ (u+\sqrt{u^2+4C})/2 .
   $$
   若 $c>1$，右端再截在 $(1-c)/u$，$u=0$ 时无解。若 $c\le1$ 且 $t>0$，右端再截在 $(1-c)/t$。

[核验代码](lattice.py) 解以上各二次不等式时，根号统一向上取到 $2^{-24}$ 的倍数，左端用减号，右端用加号。用整数开方并回代核对方向。将得到的每段长度除以 $s_j$ 后记作 $w_i$，共有 $e$ 段，令 $W=\sum w_i$。由 (4) 有
$$
 a(m-1)\le a\left(\sum_i(1+\lfloor w_i/a\rfloor)-\eta(a)\right), \tag{5}
$$
其中第二种格线且 $a>u$ 时 $\eta=1$，其余为 0。先试用 $W+\max_{0<a\le A}a(e-\eta(a))$ 与 $2l$ 比较。否则对 $e>0$ 令 $a_0=(2l-W)/e$，$a\le a_0$ 已满足。若 $a_0<1/32$ 则直接二分方框继续核验。其余情况下只需在 $[a_0,A]$ 内检查 $A$、$u$ 和各个 $w_i/k$（正整数 $k$）。因为 (5) 右端在相邻断点之间单调不减，断点值等于左极限。

程序从 $[1,6]\times[0,1]$ 的五个单位方框出发。若 $h(1+u)<2$，用上一段的 $J\le1$ 结论。否则按上述判据，暂不通过则将较长边等分，等长时先切 $\lambda$。未能证毕将报错。运行 `python3 -B lattice.py` 得[输出](lattice.txt)。两种格线各自只需 34、45 个终止方框，最大二分深度均为 7。各项上界皆不超过 $2l$。这完成引理。

## 3. 回到平方壳

把同奇偶整数对映入
$$
 (u,v)\longmapsto
 \left(\frac{up+vq}{2R},\frac{up-vq}{2\sqrt{2R}}\right).
$$
同奇偶整数对在 $\mathbb Z^2$ 中指数为 2，故所得格的基本面积为 $N/(R\sqrt{2R})$。对命中项记 $x_m=\lceil\sqrt{mN}\rceil$。因
$$
 x_m<R,\qquad (up-vq)^2/4=x_m^2-mN<2x_m-1 ,
$$
其像在 $K$ 内。不同比例给出不同射线。代入 (3) 即得 (1)。

最后证明 (2) 的下界。取 $0<t_0<t_1<8/k^2$，用大整数 $L$ 构造 $k+1$ 对
$$
 (u_j,v_j)=(L+j+2,L+j),\qquad 0\le j\le k,\qquad M=(L+k+2)(L+k).
$$
比例互异且乘子都在模 8 代表集中。由[短窗引理](proof.md)取 $p,q$ 为素数，
$$
 t_0L^3<p<t_1L^3,\qquad
 q=\left(1+\frac1L+\frac1{L+k}\right)p+e,\qquad |e|<\varepsilon L .
$$
写 $s=p/L^3$。$u_jp-v_jq$ 随 $j$ 仿射变化，两个端点分别为 $kp/(L+k)-Le$ 和 $-kp/L-(L+k)e$。故对所有 $j$，
$$
 \frac{|u_jp-v_jq|}{L^2}\le ks+\varepsilon+o(1),\qquad
 \frac{4(u_jp+v_jq)-4}{L^4}=8s+o(1).
$$
可固定 $\varepsilon>0$ 足够小，使 $(ks+\varepsilon)^2<8s$ 在整个区间成立。因此全部命中，且 $N/M^3=s^2+o(1)$。将 $t_0$ 取到任意接近 $8/k^2$ 即证。
