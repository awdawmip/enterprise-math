# 沿水平轴取一阶系数

沿用[主文](README.md)的 $p,\epsilon,\chi,L,\ell$。先从[五及以上素数的水平式 (13) 至 (17)](../pi_seven_residue/axis.md)及[三进水平式 (17)、(18)](../pi_three_full/horizontal.md)出发。两个版本都在中心坐标 $x=X,\ y=X+Y$ 中计算。

## 1. 先沿水平方向走 $m$ 步

令
$$
 \begin{aligned}
 q_\pm(x,y)&=(4x\pm2y+1)(4x\pm2y+3),\\
 B(x,y)&=y^3(y^2-x^2)^2,\\
 H_0(x,y)&=\frac{8192(2x+1)(1-2y)}{(x+y)^2 q_-(x,y)^2},\\
 R(x,y)&=\frac{(y-x-1)^2 q_+(x,y)^2}{(y+x)^2q_-(x,y)^2},
 \qquad R_j(x,y)=\prod_{i=0}^{j-1}R(x+i,y).
 \end{aligned}
$$
若 $r_j$ 取前引水平稿的记号，$R_j=r_j B(x+j,y)/B(x,y)$。前引结果以 $\phi$ 表示中心单位积，$\phi(x,0)=1$，并给出
$$
 \begin{aligned}
 R_p(px,py)&=R(x,y)\phi(x+1,y)/\phi(x,y),\\
 L(x,y)-R_p(px,py)L(x+1,y)
   &=-\sum_{j=0}^{p-1} R_j(px,py)H_0(px+j,py)
       +\frac{\chi H_0(x,y)}{p^4\phi(x,y)}.
 \end{aligned}
\tag{5}
$$
第二式使用 $B(px,py)=p^7 B(x,y)$，并将原式整体除以 $p^7\phi(x,y)$。这是分式恒等式。

记
$$
 \begin{aligned}
 \sigma_j(t)&=\prod_{i=0}^{j-1}
   \left(\frac{i+1-t}{i+1+t}\frac{q_+(i,t)}{q_-(i,t)}\right)^2,\\
 f_j(t)&=\frac{8192(2j+1)(1-2t)}{q_-(j,t)^2},\qquad
 F_n(t)=\sum_{j=0}^{n-1}\sigma_j(t) f_j(t).
 \end{aligned}
$$
直接连乘得 $R_j(0,t)=(j+t)^2\sigma_j(t)/t^2$。于是把 (5) 第二式乘 $R_{pa}(0,py)$，置 $x=a$ 并对 $a=0,\ldots,m-1$ 累加。利用第一式的迭代 $R_{pa}(0,py)=R_a(0,y)\phi(a,y)/\phi(0,y)$，最后同乘 $-y^2$。令 $N=pm$，得
$$
 \boxed{\displaystyle
 (m+y)^2\sigma_N(py)L(m,y)-y^2\ell(y)
   =p^{-2}F_N(py)-\chi p^{-4}\phi(0,y)^{-1}F_m(y).}
\tag{6}
$$
在 $y=0$ 取 Taylor 系数时，$\sigma_j,f_j$ 分母常数全为非零整数，允许其中含 $p$。原来的两阶极点已经消去。

## 2. 一次项变成两个有序和

定义不删 $p$ 倍数的和
$$
 C(v)=\sum_{u=1}^{v}\epsilon(u)u^{-2},\quad
 P(v)=\sum_{u=1}^{v}\beta(u)u^{-1},\quad
 C^*(v)=\tfrac12(C(v)+C(v-1)),\quad
 R_*(n)=\sum_{v=1}^{n}\frac{\beta(v)}v C^*(v).
$$
$\sigma_j(0)=1$ 且对数求导给
$$
 \sigma'_j(0)=\sum_{i=0}^{j-1}
    \left(\frac8{4i+1}+\frac8{4i+3}-\frac4{i+1}\right)=P(4j).
$$
写 $a=4j+1,\ b=4j+3$。则 $f_j(0)=1024(a^{-2}-b^{-2})$，并有
$$
 \frac{f'_j(0)}{1024}
  =(a^{-2}-b^{-2})(-2+4/a+4/b)
  =4a^{-3}-4b^{-3}-8/(ab^2).
$$
在 $b$ 处，$P(b-1)=P(4j)+8/a$，恰对应上式的末项。故
$$
 \begin{aligned}
 F_n(0)/1024&=C(4n),\\
 F'_n(0)/1024
 &=\sum_{u=1}^{4n}\frac{\epsilon(u)}{u^2}
       \left(P(u-1)+\frac4u\right)\\
 &=P(4n)C(4n)-R_*(4n).
 \end{aligned}
\tag{7}
$$
最后一步将乘积中的有序对按两个下标的次序分组。相等时各计一半，因为 $\epsilon(u)\ne0$ 时 $\beta(u)=8$。

由[中心单位式 (8)](../pi_seven_symbol/growth.md)，$\partial_y\phi(0,0)=-20\log(2^{p-1})=\gamma$。$p=3$ 时同式由[三进中心单位](../pi_three_full/analytic.md)的一次项 $-28y l(2)$ 加上 $2y\log z$ 得到。

## 3. 逐个消去分母中含 $p$ 的交叉项

在 (6) 取常数项，得
$$
 m^2L(m,0)=1024p^{-2}\big(C(4N)-\chi p^{-2} C(4m)\big)
           =1024p^{-2}A(4N).
$$
取一次项并用 (7)，左边为
$$
 m^2 L_y(m,0)+(2m+p m^2P(4N))L(m,0).
$$
右边为
$$
 \frac{1024}p\left[
  P(4N)C(4N)-R_*(4N)
   -\chi p^{-3}\big(P(4m)C(4m)-R_*(4m)-\gamma C(4m)\big)\right].
$$
将左侧的 $p m^2P(4N)L$ 移项。因 $\beta(pu)=\beta(u)$，有 $P(4N)-p^{-1}P(4m)=V(4N)$，所以
$$
 \begin{aligned}
 &\frac p{1024}\big(m^2L_y(m,0)+2mL(m,0)\big)\\
 &=-R_*(4N)+\chi p^{-3}R_*(4m)
       +\chi p^{-2}\big(V(4N)+\gamma/p\big) C(4m).
 \end{aligned}
\tag{8}
$$

在 $R_*(4N)$ 内按外层下标 $v$ 是否被 $p$ 整除分类。若 $v=pt$，则 $C^*(v)=A^*(v)+\chi p^{-2}C^*(t)$，其中末项的总贡献正好是 $\chi p^{-3}R_*(4m)$。若 $p\nmid v$，则 $C^*(v)=A^*(v)+\chi p^{-2}C(\lfloor v/p\rfloor)$。后一种交叉项交换求和次序，得
$$
 \sum_{\substack{v\le4N\\p\nmid v}}\frac{\beta(v)}v C(\lfloor v/p\rfloor)
      =\sum_{t=1}^{4m}\frac{\epsilon(t)}{t^2}\big(V(4N)-V(pt)\big).
$$
代回 (8)，$V(4N)$ 项全部消去，右边只剩
$$
 -\sum_{v=1}^{4N}\frac{\beta(v)}v A^*(v)
     +\sum_{\substack{1\le v\le4N\\p\mid v}}
               \frac{\epsilon(v)}{v^2}\big(V(v)+\gamma/p\big).
$$
这就是[定理一](README.md)的 $\sum K(v)$。下面[解析延拓](moments.md)说明第二项中看似可能变大的分母怎样与第一项配对。
