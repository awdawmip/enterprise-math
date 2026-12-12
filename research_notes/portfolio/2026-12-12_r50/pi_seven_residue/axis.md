# 互补的水平平移与奇剩余类倒数和

沿用 [中心坐标](exact.md)。本篇的水平步保持 $y$ 不变，即在 [原坐标](../pi_seven/wz.md) 中走 $(X,Y)\mapsto(X+1,Y-1)$。这一改变使水平端点的比化成 $x^2/(x+1)^2$。

## 1　中心坐标的 WZ 证书

定义
$$
 \begin{aligned}
 q_\pm(x,y)&=(4x\pm2y+1)(4x\pm2y+3),\\
 P(x,y)&=(x+y)^2 q_-(x,y)^2,\\
 \rho(x,y)&=(y-x-1)^2 q_+(x,y)^2,\\
 r(x,y)&=\frac{(y-x)^2 q_+(x,y)^2}{(y+x+1)^2 q_-(x,y)^2},\\
 F(x,y)&=-8192(2x+1)(2y-1),\\
 H_0(x,y)&=F(x,y)/P(x,y),\\
 E(x,y)&=B(x,y)H_0(x,y)
       =y^3(y-x)^2F(x,y)/q_-(x,y)^2 .
 \end{aligned}
$$
这里 $H_0$ 是有理函数，与调和原函数 $H$ 不同。令 $\mathcal J f=f(x,y)-r(x,y) f(x+1,y)$，则
$$
 \mathcal J w=-\mathcal D H_0,\qquad
 \mathcal J\mathcal D h
  =\mathcal D\left(\frac{P h-\rho h(x+1,y)}P\right).
 \tag{13}
$$

第一式只需展开下列清分母恒等式，
$$
 \begin{aligned}
 &(y-x)^2 q_+^2 w(x+1,y)-(y+x+1)^2 q_-^2 w(x,y)\\
 &\quad=-(2y+1)^4(4x+2y+1)^2(4x-2y+3)^2(2x+1)\\
 &\qquad\quad-y^3(y-x)^2(x+y+1)^2 F(x,y).
 \end{aligned}
$$
两边总次数至多九，[程序](certificate.py) 的 `centered_wz` 在 $x,y=0,\ldots,9$ 的整数网格精确验证，逐变量插值足够。第二式由
$$
 r(x,y)B(x+1,y)/B(x,y)=\rho/P
$$
及相邻项比直接得到。具体地，令 $V(x,y)=A(x,y)/B(x,y+1)$，有
$$
 r(x,y+1)V(x,y)=r(x,y)V(x+1,y).
 \tag{14}
$$

## 2　走满一个块

记 $r_j(x,y)=\prod_{0\le i<j}r(x+i,y)$，空积为一。由 $r(x,0)=x^2/(x+1)^2$，有
$$
 r_j(x,0)=\frac{x^2}{(x+j)^2},\qquad
 r_p(px,py)=r(x,y)\frac{\phi(x+1,y)}{\phi(x,y)} .
 \tag{15}
$$
第二式先取 $y=n\ge0$。由 (14)，
$r_p(px,pn)=r_p(px,0)b_{pn}(px+p,0)/b_{pn}(px,0)$。
由 (3) 和 $r_p(px,0)=r(x,0)$ 即得。清掉分母，由 $n$ 的稠密性延拓。所有等式先按分式域计算，避免在连乘中直接代入零分母点。

定义
$$
 Z(x,y)=\frac{\phi(x,y)}{B(x,y)}
       \sum_{j=0}^{p-1}r_j(px,py) E(px+j,py).
$$
则
$$
 \mathcal J(Tw)=-\mathcal D Z,\qquad
 PZ\in p\,\mathscr A .
 \tag{16}
$$
说明第一式。利用 (15) 展开 $\mathcal J(Tw)$，并在每个块内下标 $i$ 使用 (14)，得到
$$
 \phi(x,y)\sum_{i<p}b_i(px,py)
     [\,w(px,py+i)-r_p(px,py+i)w(px+p,py+i)\,].
$$
方括号沿水平方向分成 $p$ 步，等于
$$
 -\sum_{j<p}r_j(px,py+i)(\mathcal D H_0)(px+j,py+i).
$$
这时
$b_i(px,py)r_j(px,py+i)=r_j(px,py)b_i(px+j,py)$，
故对 $i$ 求和后只剩下端和上端。下端为 $B(x,y)Z(x,y)$。上端用
$$
 \begin{aligned}
 r_j(px,py)b_p(px+j,py)&=b_p(px,py)r_j(px,py+p),\\
 \phi(x,y)b_p(px,py)B(x,y+1)&=A(x,y)\phi(x,y+1)
 \end{aligned}
$$
化为 $-A(x,y)Z(x,y+1)$，得第一式。

再核对整性。$P/B=q_-^2/(y^3(y-x)^2)$。每一项的分子含 $p^3 y^3$，并含 $p^2(y-x)^2$。$j=0$ 时这个平方因子来自 $E$，$j>0$ 时来自 $r_j$ 的首因子。$r_j$ 中 $(px+py+i+1)^2$ 的常数项都是单位，因为 $i<j\le p-1$。余下分母为 $q_-(px+i,py)^2$，$0\le i\le j$，各出现一次。全部可能的常数 $4i+1,4i+3$ 中，只有 $p,3p$ 不是单位。对应的线性因子分别为 $p(4x-2y+1),p(4x-2y+3)$，平方后由 $q_-^2$ 抵消变量部分，至多损失四位。故 $PZ$ 仍含一个 $p$。

## 3　确定整条坐标轴

写 $h=\phi L$。由 $Tw-\chi p^3 w=p^7 \mathcal D h$，联立 (13)、(16) 得
$$
 p^7\left(h-r\,\frac{B(x+1,y)}{B(x,y)}h(x+1,y)\right)
         =-Z+\chi p^3 H_0 .
 \tag{17}
$$
这里消去 $\mathcal D$ 是合法的。两边同乘 $P$ 后都属于 $\mathscr A$，而映射
$$
 v\longmapsto P(x,y)P(x,y+1)\mathcal D(v/P)
 = A P v(x,y+1)-B P(x,y+1)v(x,y)
$$
单射。事实上，先除去 $v$ 的公共 $p$ 因子再约化，最高次部分为 $(A_{\rm top}-B_{\rm top})P_{\rm top} v_{\rm top}$，由 [定理一的总次数检验](exact.md) 非零。

将 (17) 同乘 $B(x,y)/y^3$，再取 $y=0$。由 (3) 有 $h(x,0)=L(x,0)$。设
$$
 f(x)=\frac{F(x,0)}{q_-(x,0)^2}
 =1024\left(\frac1{(4x+1)^2}-\frac1{(4x+3)^2}\right).
$$
由 (15)，求和项中的 $r_j(px,0)$ 恰与来自 $E$ 的 $(px+j)^2$ 相消，乘积留下 $(px)^2$。于是在分式域消去 $p^5 x^2$ 并调整符号，得到
$$
 p^2\big((x+1)^2 L(x+1,0)-x^2 L(x,0)\big)
       =\sum_{j=0}^{p-1} f(px+j)-\chi p^{-2} f(x).
 \tag{18}
$$
右边的有理式在非负整数 $x$ 处无实际零分母，故也可取 $x=0$。

令 $\chi_4(j)$ 为模四奇特征。取 $m\ge1,\ N=pm$，对 $x=0,\ldots,m-1$ 累加。第一项数出所有 $1\le j\le4N$ 的 $1024\chi_4(j)j^{-2}$，第二项恰好扣除其中的 $p$ 倍数，因为 $\chi_4(p)=\chi$。于是
$$
 \boxed{\displaystyle
 L(m,0)=\frac{1024}{N^2}
       \sum_{\substack{1\le j\le4N\\p\nmid j}}\frac{\chi_4(j)}{j^2}.}
 \tag{19}
$$
这也解释了选用中心坐标的作用。$y=0$ 的水平连乘是一个有理平方，留下的求和只涉及两条模四剩余类。

## 4　原点处的三阶导数

取 [调和原函数](../jt2_gamma/limit.md) $H$，由 $H(x)-H(x-1)=\mathbf1_{p\nmid x}/x,\ H(0)=0$ 确定。其反射为 $H(-1-x)=H(x)$，对差分求导得到单位逆平方和的原函数 $-H'$。由 (19)，令 $c=-3/4$，则
$$
 \begin{aligned}
 L(m,0)
 &=\frac{64}{N^2}\{H'(-3/4)-H'(N-3/4)
                 -H'(-1/4)+H'(N-1/4)\}\\
 &=-64\,\frac{H'(c+N)+H'(c-N)-2H'(c)}{N^2}.
 \end{aligned}
 \tag{20}
$$
右边在 $m=0$ 的奇点可去，因为 $H$ 在 $c+p\mathbf Z_p$ 上局部解析，而 $N=pm$。由连续性与限制幂级数唯一性，(20) 也是整条坐标轴上的解析等式。因此
$$
 \boxed{L(0,0)=-64\,H'''(-3/4).}
 \tag{21}
$$
