# 第二个终止和确定原点常数

记 $a=1/2$，$h=(p-1)/2$。使用 [水平篇](horizontal.md) 的 $G,H_j,f_t$，以及 [前篇](../pi_nine/transfer.md) 的 $J,J_0,J_h$。置
$$
 Dv(y)=y^4 v(y)-(y+a)^4 v(y+1).
$$

**原点定理。** 设 $V\in\mathbf Q_p\langle y\rangle$ 满足
$$
 D V(y)=\frac p{G(y)}\sum_{j=0}^{p-1}H_j(py)f_0(py+j)-f_0(y).
 \tag{7}
$$
则
$$
 \boxed{V(0)=-60[t^5]J_h(t)=-1860[t^5]J_0(t).}
 \tag{8}
$$
证明只用 (7)，可以移用于给出同一差分的其他权。

## 1　同时移动两个极点

引入第二个变量 $t$，令
$$
 b(t,y)=\frac p{G(y)}\sum_{j=0}^{p-1}H_j(py)f_{pt}(py+j)-\frac{f_t(y)}{G(t)} .
 \tag{9}
$$
证明 $b\in\mathbf Z_p\langle t,y\rangle$。短积 $H_j(py)$ 的分母在 $j<p$ 时均为单位。潜在的两个极点为 $y=t$ 和 $y=-a-t$。第一个由 $j=0$ 的项消去。第二个用
$$
 D_h(y):=H_h(py)=G(y)/G(-a-y).
 \tag{10}
$$
确实 $j=h$ 时第二个分母为 $p(y+a+t)$，对应系数 $D_h(y)/G(y)=1/G(-a-y)$ 正好消去余下的极点。整限制幂级数的差商仍为整限制幂级数，可先对单项式验证再取极限。

为证 (10)，记 $R y=-a-y$ 和 $A_p(y)=H_p(py)$。由于 $H_1(-a-u-1)=H_1(u)^{-1}$，
$$
 A_p(Ry-1)=H_p(py+h)^{-1},\qquad
 \frac{D_h(y+1)}{D_h(y)}=\frac1{A_p(y)A_p(Ry-1)} .
$$
结合 [水平篇 (2)](horizontal.md) 的 $A_p(y)=H_1(y)G(y)/G(y+1)$，得
$D_h(y)G(Ry)/G(y)$ 的周期为一，故由连续性为常数。在 $y=-1/4$ 有 $Ry=y$，而 $H_h(-p/4)=1$，因为首末因子的自变量之和为 $-a-1$，逐对互逆，若有中项则值为一。这就证明 (10)。

## 2　Dougall 求和的一阶导数

取 $m\ge0$，$t_m=-m-a$，故 $t_{pm+h}=p t_m$。令
$$
 Q(n)=\sum_{k=0}^{n-1}\frac1{k+a}.
$$
我们需要以下精确有理和，
$$
 \sum_{j=1}^m H_j(t_m)\left(\frac1j+\frac1{j+2t_m+a}\right)
       =4Q(m)-Q(2m).
 \tag{11}
$$
用 [Dougall 终止的 ${}_7F_6$ 求和，DLMF 16.4.10](https://dlmf.nist.gov/16.4.E10)。其参数按原式顺序取
$$
 A=2t_m+a=-2m-1/2,\quad b=c=-m,\quad d=-m-e,\quad f=e,\quad n=m .
$$
条件 $2A+1=b+c+d+f-m$ 正好满足。左端第 $j$ 项为
$$
 \frac{A+2j}{A}\frac{(A)_j}{j!}
 \prod_{u\in\{b,c,d,f,-m\}_{\rm mult}}\frac{(u)_j}{(1+A-u)_j},
$$
其中按重数取全部五个因子。右端为
$$
 \frac{(1+A)_m(a)_m(a+e)_m^2}
 {(a-m)_m^2(a-m+e)_m(a+m+e)_m}.
$$
所有分母在 $e=0$ 非零。左端第零项为一，其余项均含 $(e)_j$。取 $e=0$ 的一阶导数，利用 $(e)'_j|_{e=0}=(j-1)!$，得到 (11) 左端。右端在 $e=0$ 取一，对数导数为
$$
 2Q(m)-\sum_{k<m}(a-m+k)^{-1}-\sum_{k<m}(a+m+k)^{-1}
 =4Q(m)-Q(2m).
$$

## 3　终止泛函的精确值

定义
$$
 \Lambda_m(u)=\sum_{n=0}^m H_n(t_m)u(t_m,t_m+n),\qquad
 B(t)=4J_h'(t)-J_h'(2t)-3J_h'(0).
$$
**等式。**
$$
 \boxed{\Lambda_m(b)=B(t_m)/G(t_m).}
 \tag{12}
$$
证明如下。在 (9) 中先令 $y\to t$，两个奇项的差商给出
$$
 \lim_{y\to t}\frac{G(y)^{-1}-G(t)^{-1}}{y-t}
   =-G'(t)/G(t)^2 .
$$
在 $t=t_m$ 的其余实际求值处均无未消极点。由 [水平篇 (2)](horizontal.md) 逐步相乘，
$$
 H_{pn}(pt)=H_n(t)G(t)/G(t+n).
$$
于是 $G(t)\Lambda_m(b)$ 第一组分块项合并到 $pm+h$ 为止，超过该数的权含零因子。将 $f_t(t)$ 的奇项去掉，余下 $1/(2t+a)=-1/(2m+a)$。由 (11)，记 $m'=pm+h$，得到
$$
 G(t)\Lambda_m(b)=p[4Q(m')-Q(2m'+1)]
    -[4Q(m)-Q(2m+1)]-G'(t)/G(t).
 \tag{13}
$$
对 $Q(m')$ 和 $Q(2m'+1)$ 的半整数分母剥去 $p$ 倍数，余下的单位倒数和由 $J'$ 给出。确实在
$J(x+n)-J(x)=\sum_{0<j\le n,\ p\nmid x+j}\log_p(x+j)$
中取 $x=-a$ 的导数，求导时只在固定剩余类上变化。因 $m'-a=-pt-1$ 且 $2m'+1-a=-2pt-a$，$J_0,J_h$ 为奇函数，
$$
 \begin{aligned}
 pQ(m')-Q(m)&=J_0'(t)-J_h'(0),\\
 pQ(2m'+1)-Q(2m+1)&=J_h'(2t)-J_h'(0).
 \end{aligned}
$$
再由 $G'/G=4(J_0'-J_h')$ 代入 (13)，即得 (12)。

由奇偶性，$B(t)$ 常数项、二次项和全部奇次项消失。故
$$
 q(t)=B(t)/(t^4G(t))\in\mathbf Q_p\langle t\rangle,\qquad q(0)=-60[t^5]J_h .
 \tag{14}
$$
这里 $q$ 作为二变量函数时不依赖 $y$。按 $y$ 作用 $D$，有
$\Lambda_m(Dq)=t_m^4 q(t_m)$，下端为 $y=t_m$，上端含 $(t_m+m+a)^4=0$。所以
$$
 \Lambda_m(b-Dq)=0\qquad(m\ge0).
 \tag{15}
$$

## 4　十四列的公共核

记 $\mathscr B=\mathbf Z_p\langle t,y\rangle$，$K_4=\bigcap_m\ker\Lambda_m\subset\mathscr B$。令
$$
 d(t,y)=D(y-t)=y^4(y-t)-(y+a)^4(y+1-t).
$$
相邻项相消给出 $d\in K_4$。$d$ 总次数四，$ty^3$ 系数为二，$y^4$ 系数为 $-3$。

**低次引理。** 若 $u\in K_4$ 且 $u\bmod p$ 次数至多四，则该约化是 $d\bmod p$ 的常数倍。特别次数至多三时只能为零。

先按 $m$ 改写行。令 $k=m-n$，由 $H_1(-a-u-1)=H_1(u)^{-1}$ 有
$H_n(t_m)=H_k(0)/H_m(0)$。忽略非零行倍数，权可以取
$$
 z_{mk}=\binom{2k}k^4\,256^{m-k}\qquad(0\le k\le m)
$$
再除该行所有权的最大公因数。在
$$
 e_{ij}=(-t-a)^{\underline i}(-y-a)^{\underline j}
$$
基下，行列坐标为
$m^{\underline i}\sum_k z_{mk} k^{\underline j}$，这里包含所述行归一化。$0\le i,j<40$ 按总次数和 $i$ 递增排列，唯独将 $(1,3)$ 放到最后。前十四列是所有次数至多四的基元中删去该列所得。

取 $m=0,\ldots,39$ 和前十四列。连续十四行形成的二十七个子式的最大公因数为
$$
 2^{160}3^{21}5^{11}7^6 11^8 13^3 17\cdot19 .
$$
对剩余奇素数，取全部 $1600$ 列，逐行模 $p$ 消去已保存主元。若全行被 $p$ 整除则除以 $p$ 后重新消元，否则取最左非零坐标为主元，乘整数使其模 $p$ 为一后保存。前十四列全部成为主元所需行数如下。

| $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 行数 | 34 | 31 | 16 | 35 | 22 | 26 | 29 |

$i$ 或 $j$ 不小于四十的基元在采样点为零。基变换按次数双向整三角，所以每次除法都保持对整多项式取整，由连续性也对 $\mathscr B$ 取整。前十四列的独立性使次数至多四的核约化至多一维，而 $d$ 在删去列的坐标为二，奇素数下非零。引理得证。[程序](verify.py) 的 `algebra` 完全以整数计算，[记录](checked.json) 给出每个子式、主元位置和整除次数。

## 5　多一位收缩决定原函数的常数项

令
$$
 T u(t,y)=G(y)^{-1}\sum_{i=0}^{p-1} H_i(py)u(pt,py+i).
$$
按第 3 节的短积关系，
$$
 \Lambda_m(Tu)=G(t_m)^{-1}\Lambda_{pm+h}(u),
 \qquad T Dv=p^4D\!\left(\frac{v(pt,py)}{G(y)}\right).
 \tag{16}
$$
第二式在块内直接相消，上端用 $H_p(py)=H_1(y)G(y)/G(y+1)$。记 $K_{\le4}$ 为 $K_4$ 中模 $p$ 次数至多四的元素。则
$$
 T K_4\subset p^4 K_{\le4},\qquad
 T K_{\le4}\subset p^5 K_{\le4}.
 \tag{17}
$$
第一式中，若 $u\in K_4$ 且 $\nu(Tu)=j<4$，则 $Tu/p^j$ 仍在 $K_4$。$G\equiv1\bmod p$，而短和的总次数 $i$ 系数含 $p^i$。故该约化非零且次数至多三，矛盾。除以 $p^4$ 后同理可知模 $p$ 次数至多四。对第二式，用低次引理将 $u\in K_{\le4}$ 写成 $c\,d+p u_1$，$c\in\mathbf Z_p$，$u_1\in K_4$。由 (16)，$Td=p^5D((y-t)/G(y))$，除以 $p^5$ 后约化就是 $d$。另一项用第一式即可。

现在取 $u=b-Dq$。由 (15)，可取固定 $e\ge0$ 使 $p^e u\in K_4$。于是 $\nu(T^r u)\ge5r-1-e$，$r\ge1$。在 $t=0$ 由 (7) 有 $u(0,y)=D(V(y)-q(0))$。反复使用 (16) 并取 $y=0$，得到
$$
 T^r u(0,0)=-a^4 p^{4r}\big(V(p^r)-q(0)\big)
                 \prod_{j=0}^{r-1}G(p^j)^{-1}.
$$
因所有单位不改变赋值，$V(p^r)-q(0)$ 的赋值至少 $r-1-e$。令 $r\to\infty$ 即得 $V(0)=q(0)$。结合 (14) 和 $J_0(2t)=J_0(t)+J_h(t)+2(p-1)t\log_p2$ 得 (8)。这一论证只提取原函数在零点的值，不要求预先构造随 $t$ 变化的一族原函数。
