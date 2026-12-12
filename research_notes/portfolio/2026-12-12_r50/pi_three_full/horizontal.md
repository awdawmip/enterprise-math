# 水平平移、全部偶次系数和负奇次矩

这里证明[主文式 (3)、(4)](README.md)。同时确定 $L(x,0)$ 在每个偶次幂处的精确赋值。沿用[双变量差分](analytic.md)及[同轮水平 WZ](../pi_seven_residue/axis.md)。后者原范围为 $p\ge5$。下面给出 $p=3$ 需要的检验，尤其是首项消失时的单射。

## 1. 水平恒等式

设
$$
 \begin{aligned}
 q_\pm&=(4x\pm2y+1)(4x\pm2y+3),&
 P&=(x+y)^2 q_-^2,\\
 \rho&=(y-x-1)^2 q_+^2,&
 r&=\frac{(y-x)^2 q_+^2}{(y+x+1)^2 q_-^2},\\
 F&=-8192(2x+1)(2y-1),&
 H_0&=F/P,\qquad E=B H_0.
 \end{aligned}
$$
置 $\mathcal J f=f(x,y)-r(x,y)f(x+1,y)$，$r_j(x,y)=\prod_{0\le i<j}r(x+i,y)$。清分母后[水平式 (13)、(14)](../pi_seven_residue/axis.md) 为有理系数恒等式，给出
$$
 \mathcal J w=-\mathcal D H_0,\quad
 \mathcal J\mathcal D h=\mathcal D\big((P h-\rho h(x+1,y))/P\big),
 \qquad
 b_i(x,y) r_j(x,y+i)=r_j(x,y)b_i(x+j,y).
\tag{17}
$$
最后一式由一步相邻比逐项相乘。$r_j(x,0)=x^2/(x+j)^2$，故由[整块式 (9)](analytic.md)，
$$
 r_3(3x,3y)=r(x,y)\frac{\phi(x+1,y)}{\phi(x,y)}.
$$
确实，先置 $y=n\ge0$，在 (17) 取起点 $(3x,0)$ 和 $i=3n,j=3$，再取起点 $(x,0)$ 和 $i=n,j=1$，用 (9) 化简。清分母再以稠密性延拓。

令
$$
 Z=\frac{\phi(x,y)}{B(x,y)}
       \sum_{j=0}^2 r_j(3x,3y) E(3x+j,3y).
$$
将 $\mathcal J(Tw)$ 展开，先用 $r_3$ 把 $w(3x,3y+i)-r_3(3x,3y+i)w(3x+3,3y+i)$ 写成三次水平差之和。用 (17) 交换步序，再对 $i=0,1,2$ 内部求和。下端为 $B(x,y)Z(x,y)$，上端利用
$$
 \phi(x,y)b_3(3x,3y)B(x,y+1)=A(x,y)\phi(x,y+1)
$$
化为 $-A(x,y)Z(x,y+1)$。上式由[式 (7)](analytic.md) 抽去 $A(3x,3y+1)$ 和 $B(3x,3y+3)$ 中的 $3^7$ 得到。于是
$$
 \mathcal J(Tw)=-\mathcal D Z .
$$

需核实 $PZ$ 整。$P/B=q_-^2/(y^3(y-x)^2)$，而 $E=y^3(y-x)^2 F/q_-^2$。每项都保留 $3^5 y^3(y-x)^2$，其中 $(3y-3x)^2$ 在 $j>0$ 时来自 $r_j$ 首项。$r_j$ 中的 $(3y+3x+i+1)^2$ 分母只涉及 $i=0,1$，均为单位。余下分母 $q_-(3x+i,3y)^2$ 中每个 $i=0,\ldots,j$ 只出现一次。六个可能的常数 $1,3,5,7,9,11$ 中非单位对应
$$
 3(4x-2y+1),\qquad 3(4x-2y+3).
$$
整个线性因子的平方分别由 $q_-^2$ 抵掉，最多损失四位。第二个括号常数为三，无需对它取逆。因此 $PZ\in3\mathscr A$。

写 $h=\phi L$，用[式 (14)](analytic.md) 得
$$
 3^7\left(h-\frac{\rho}{P}h(x+1,y)\right)=-Z-27 H_0 .
\tag{18}
$$
消去 $\mathcal D$ 的理由如下。待消的差为 $v/P$，$v\in\mathscr A$。若 $\mathcal D(v/P)=0$，则
$$
 A(x,y)P(x,y)v(x,y+1)=B(x,y)P(x,y+1)v(x,y).
$$
在 $y=0$，左端乘数为非零多项式，右端为零，故 $v(x,1)=0$。以 $y=1,2,\ldots$ 依次取值，均有 $A(x,y)P(x,y)\ne0$ 作为 $x$ 的多项式，故 $v$ 在全部正整数处为零，进而 $v=0$。这一步避免了用模 3 时已消失的最高齐次项判断单射。

## 2. 轴上的精确和式

置
$$
 f(x)=F(x,0)/q_-(x,0)^2=
 1024\left(\frac1{(4x+1)^2}-\frac1{(4x+3)^2}\right).
$$
将 (18) 乘 $B/y^3$ 再取 $y=0$。此时 $\phi(x,0)=1$，$r_j(3x,0)(3x+j)^2=(3x)^2$。在分式域消去 $3^5 x^2$，得
$$
 9\big((x+1)^2 L(x+1,0)-x^2 L(x,0)\big)
      =\sum_{j=0}^{2}f(3x+j)+\frac19 f(x).
$$
沿 $x=0,\ldots,m-1$ 累加。因 $\chi_4(3)=-1$，右边的第二项恰好消去第一项分母下标为三倍数的贡献。故对 $N=3m,\ m\ge1$，
$$
 \boxed{\displaystyle
 L(m,0)=\frac{1024}{N^2}
          \sum_{\substack{1\le j\le4N\\3\nmid j}}\chi_4(j)j^{-2}.}
\tag{19}
$$

## 3. 负奇次矩决定整条轴

令 $\mathcal H(t)=J'(t)-J'(0)$。由[三进原函数](../pi_three_alt/transfer.md)，$\mathcal H$ 在每个模三剩余类局部解析，满足
$$
 \mathcal H(t)-\mathcal H(t-1)=\mathbf1_{3\nmid t}/t,\qquad
 \mathcal H(-1-t)=\mathcal H(t),
$$
右端在非单位处按零取值。取 $c=-3/4$，对差分求导再用反射，(19) 等价于
$$
 L(m,0)=-64
 \frac{\mathcal H'(c+N)+\mathcal H'(c-N)-2\mathcal H'(c)}{N^2}.
\tag{20}
$$
这里 $4j-3$ 与 $4j-1$ 分别对应 $j-3/4$ 和 $j-1/4$。$N=0$ 的奇点可去，因为分子是偶函数且常数项为零。由连续性，(20) 也适用于 $N=3x,\ x\in\mathbf Z_3$。

对非零奇整数 $k$，记
$$
 A_s(k)=\frac1{4\cdot3^s}
 \sum_{\substack{1\le j\le4\cdot3^s\\3\nmid j}}\chi_4(j)j^k ,
 \qquad I_k=\lim_{s\to\infty} A_s(k).
$$
此极限存在。令 $P_s=3^s$。在 $j=i+bP_s$，$1\le i\le P_s,\ 3\nmid i,\ 0\le b<4$ 中，各固定 $i$ 的四个特征值之和为零，故即使对任意整数 $k$ 也有 $A_s(k)\in\mathbf Z_3$。从 $s$ 层提升到 $s+1$，写下标为 $j+4P_s t,\ 0\le t<3$。第 $r\ge1$ 项对平均值贡献为
$$
 \binom{k}{r}(4P_s)^r\left(\frac13\sum_{0\le t<3}t^r\right) A_s(k-r).
$$
$r=1$ 括号整，$r\ge2$ 赋值至少 $-1$，所以 $I_k\equiv A_s(k)\bmod3^s$。

对奇数 $q\ge3$，把 $\mathcal H(t+P_s)-\mathcal H(t)$ 展成单位倒数和，求 $q-1$ 次导数后除以 $P_s$ 取极限，得
$$
 \frac{\mathcal H^{(q)}(t)}{(q-1)!}=
  \lim_{s\to\infty}\frac1{P_s}\!
  \sum_{\substack{1\le j\le P_s\\3\nmid j+t}}(j+t)^{-q}.
$$
因此 $I_{-q}=2\mathcal H^{(q)}(c)/((q-1)!4^{q+1})$，其中两组模四剩余类由反射给出相反值。将 (20) 在 $N=0$ 展开，得到
$$
 \boxed{\displaystyle L(x,0)=-16384
        \sum_{j\ge0} 144^j I_{-3-2j}\,x^{2j}.}
\tag{21}
$$
尤其 $L(0,0)=-16384\,I_{-3}$，对应[主文](README.md)的 $I=I_{-3}$。这是[同轮原点特殊值](../pi_seven_residue/value.md)的三进分支，整条轴的每项都用了同一种平均值。

## 4. 全部非零系数的准确赋值

写 $J_k=I_k/k$，此处下标用来区别前述函数 $J(t)$。对任意不同的奇整数 $k,k'$，
$$
 \boxed{\displaystyle \frac{J_k-J_{k'}}{k-k'}\equiv3\pmod9.}
\tag{22}
$$
证明时保留第 3 节的 $j=i+bP_s$ 分块。除以 $k$ 后的一次项给
$$
 J_k=\lim_{s\to\infty}\frac14
      \sum_{\substack{1\le i\le P_s\\3\nmid i}}
          i^{k-1}\sum_{b=0}^3 b\,\chi_4(i+bP_s).
$$
因为第 $r\ge2$ 项赋值至少 $(r-1)s-\nu(r)$，随 $s$ 一致趋于无穷。令 $d=(k-k')/2$，则
$$
 \frac{i^{k-1}-i^{k'-1}}{k-k'}
 =\frac{i^{k'-1}}2\frac{(i^2)^d-1}{d}
 \equiv\frac{i^2-1}{2}\pmod9 .
$$
确实，$i^{k'-1}\equiv1\bmod3$，二项式展开中二次及以上项的赋值至少 $r-\nu(r)\ge2$。故 (22) 左侧总与 $(J_3-J_1)/2$ 同余。对正整数 $N$，
$$
 \sum_{j=1}^{4N}\chi_4(j)j=-2N,\qquad
 \sum_{j=1}^{4N}\chi_4(j)j^3=6N-32N^3 .
$$
扣除三倍数，在 $N=P_s$ 除以 $4N$ 后分别得到 $-1$ 与 $15-16N^2$，故 $J_1=-1,\ J_3=5$，证明 (22)。

取 $k'=1$，所有奇 $k$ 都满足 $J_k\equiv-1+3(k-1)\bmod9$，尤其 $I_{-3}/3\equiv4\bmod9$。由 (21)，
$$
 \boxed{\displaystyle
 \nu([x^{2j}]L(x,0))=2j+\nu(2j+3)\qquad(j\ge0).}
\tag{23}
$$
这里保留了系数中 $2j+3$ 的全部三因子。不同奇指标的归一化平均值之差的赋值也由 (22) 精确给出。

## 5. 两条误差阶

由[逐系数结论](certificate.md)，$L(x,y)/3=(y+1/2)U(x,y)\equiv y-1\bmod3$。故
$$
 \frac{L(0,M)-L(0,0)}{3M}\equiv1\bmod3 .
$$
结合[主文式 (2)](README.md) 得 (3)。又由 (23)，$L(x,0)$ 的二次项系数赋值为二，所有更高次项的系数赋值至少四。因此 $\nu(L(M,0)-L(0,0))=2+2\nu(M)$。结合 (19) 即得 (4)。[程序](verify.py)用 81 组 (19) 独立检验原函数，并计算 $A_7(-3)\equiv444\bmod3^7$，核对 $L(0,0)\equiv1653\bmod3^7$。
