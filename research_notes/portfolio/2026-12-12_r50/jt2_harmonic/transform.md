# 从移动截断的三次项到单个调和和

本页证明[主文式 (4)](README.md)。先在有限场有理函数中逐个移参数，再用 Legendre 多项式的二项式系数作差分。最后一步只用整数区间的换元。全篇 $p>3$，$r=\lfloor p/3\rfloor,\ h=\lfloor p/2\rfloor,\ s=\lfloor p/6\rfloor,\ H=H_h,\ E=H_s$。

## 1. 整个 $p$ 项的边界

写
$$
 b_i(X,Y)=
 \frac{(1/2+X+Y)_i(1/3+Y)_i(2/3+Y)_i}
 {2^i(1+Y)_i(1+X+Y)_i(1+2X+Y)_i},
 \qquad w(X,Y)=1+6X+6Y,
$$
$$
 F_X(Y)=\sum_{i=0}^{p-1} b_i(X,Y)w(X,Y+i).
$$
故 $\mathcal W=F_0$。引入
$$
 A(X,Y)=\frac{4(X+1/3)(X+2/3)(X+Y+1/2)}
 {(1+X+Y)(1+2X+Y)(2+2X+Y)},\qquad
 g(X,Y)=\frac{-4Y(3X+3Y+2)}{1+2X+Y}.
$$
[前稿式 (3)](../jt2/proof.md)在 $X=-H_{\rm old}-1/2$ 的有理函数形式如下，亦可直接通分验证，
$$
 w(X,Y)-A(X,Y)w(X+1,Y)= b_1(X,Y)g(X,Y+1)-g(X,Y).
$$
在 $Y+i$ 处乘 $b_i(X,Y)$，用 $b_i(X,Y)A(X,Y+i)=A(X,Y)b_i(X+1,Y)$ 得
$$
 F_X(Y)-A(X,Y)F_{X+1}(Y)
 =b_p(X,Y)g(X,Y+p)-g(X,Y).
\tag{11}
$$
这一步保留了截断上端。固定 $X\in\mathbb F_p$ 后，在 $\mathbb F_p(Y)$ 中每个长度 $p$ 的上升阶乘都是 $Y^p-Y$，上下各三个，故 $b_p(X,Y)=1/2$。于是 (11) 右侧为 $-g(X,Y)/2$。这里先保留不定元 $Y$，没有对含零分母的逐项值取模。

依次取 $X=0,1,\ldots,r$。因 $r$ 是 $-1/3,-2/3$ 的两个正代表中较小的一个，$A(r,Y)=0$。展开 (11)，用 $\{-r,r+1\}=\{1/3,2/3\}$ 在模 $p$ 下成立，得到
$$
 F_0(Y)=2Y\sum_{j=0}^r a_{rj}(3j+3Y+2)\,
 \frac{(1/2+Y)_j(j!)^2}
 {(1+Y)(1+Y)_j(1+Y/2)_j(3/2+Y/2)_j},
\quad a_{nj}=(-1)^j\binom nj\binom{n+j}j .
\tag{12}
$$
具体地，$\prod_{i<j}A(i,Y)$ 先产生 $(1/2+Y/2)_j$ 作下参数，再把 $g(j,Y)$ 中的 $1+2j+Y$ 并入，便得到 (12)。因 $2r+1<p$，此时右侧各分母常数项均为单位。

记 $d_j=2j+1$。式 (12) 的末分式在 $Y=0$ 取 $1/d_j$，其对数导数和二阶对数导数分别为
$$
 L_j=H_{2j}-2H_j-1/d_j,\qquad
 M_j=-3S_{2j}+2S_j+1/d_j^2.
$$
这些式子是各线性因子的倒数与逆平方和，包含前面的 $1+Y$。取 $C_3=[Y^3]F_0(Y)$ 有
$$
 C_3=\sum_{j=0}^r a_{rj}\frac{(3j+2)(L_j^2+M_j)+6L_j}{d_j}.
\tag{13}
$$

## 2. 有理差分

这一节全在 $\mathbb Q$ 中。记 $\langle f\rangle_n=\sum_{j=0}^n a_{nj}f_j$，规定超出行长的系数为零。对 $n\ge1$，$\Delta f_j=f_j-f_{j-1}$，有
$$
\begin{aligned}
\langle j f\rangle_n+\langle j f\rangle_{n-1}
 &=n(\langle f\rangle_n-\langle f\rangle_{n-1}),\\
n(\langle f\rangle_n+\langle f\rangle_{n-1})
 &=\langle j\Delta f\rangle_n-\langle j\Delta f\rangle_{n-1}.
\end{aligned}
\tag{14}
$$
第一式逐项用 $a_{n-1,j}/a_{nj}=(n-j)/(n+j)$。第二式取 $j\Delta f$ 在零处为 0，利用
$$
\sum_j a_{nj}\frac{j^2}{n+j}(f_j-f_{j-1})
=\sum_j a_{nj}\left(\frac{j^2}{n+j}-(j-n)\right) f_j .
$$
这里用了 $a_{n,j+1}/a_{nj}=(j-n)(j+n+1)/(j+1)^2$。另由逐极点比较留数，
$$
\left\langle\frac1{j+z}\right\rangle_n
=\frac1z\prod_{i=1}^n\frac{i-z}{i+z}.
\tag{15}
$$
两边同趋于零，$z=-j$ 的留数皆为 $a_{nj}$。在以下各式里用 $d=2n+1,\ l=2n-1,\ e=(-1)^n$，由 (15) 在无穷、$\pm1/2$ 和 0 处的展开得到
$$
\begin{aligned}
\langle1\rangle_n=e,\quad
\langle 1/d_j\rangle_n=1/d,\quad
\langle 1/(d_j-2)\rangle_n=-d,\quad
\sum_{j=1}^n a_{nj}/j=-2H_n,\\
\langle 1/(d_j-2)^2\rangle_n
=2d-2d(H_{2n}-H_n/2)-1.
\end{aligned}
\tag{16}
$$

写
$$
\begin{aligned}
 Z_n&=\langle L\rangle_n,\quad W_n'=\langle L_j/d_j\rangle_n,\quad
 T_n=\langle L_j/(d_j-2)\rangle_n,\\
 U_n&=\langle L^2+M\rangle_n,\qquad V_n=\langle(L_j^2+M_j)/d_j\rangle_n,\\
 P_n&=H_n+H_{\lfloor n/2\rfloor},\quad
 J_n=H_{2n}+H_{\lfloor n/2\rfloor}-H_n .
\end{aligned}
$$
$W_n'$ 是本页的局部记号。由 (14)–(16)，
$$
\begin{aligned}
 Z_n&=-eP_n-1/d,\\
 W_n'&=-2J_n/d-1/d^2,\\
 T_n&=d(7/2+2H_{\lfloor n/2\rfloor}-2H_{2n})-1-2e+1/(2d).
\end{aligned}
\tag{17}
$$
为使这些差分可以手算复核，先用
$j\Delta L_j=-1+1/(d_j-2)+1/(2d_j)$（$j\ge1$），在第二条 (14) 的两侧作差时 $j=0$ 的同项抵消。得到
$$
 n(Z_n+Z_{n-1})=-2e-2-1/(dl).
$$
再用第一条 (14) 得
$d W_n'-l W_{n-1}'=l T_n-d T_{n-1}=Z_n+Z_{n-1}$。
初值 $(Z_0,W_0',T_0)=(-1,-1,1)$。代入
$\Delta P_n=(2+e)/n,\ \Delta J_n=(e+1/2)/n+1/l$，可逐式核对 (17)。

令 $A_n=\langle j\Delta(L^2+M)_j\rangle_n$，只需其相邻差，故 $j=0$ 的值可任取一致常数。在 $j\ge1$ 处，
$$
j(\Delta M_j-(\Delta L_j)^2)
=-2/d_j+3/(d_j-2)-4/(d_j-2)^2-1/j .
$$
用 $j\Delta(L^2+M)=2L_j(j\Delta L_j)+j(\Delta M_j-(\Delta L_j)^2)$，其中单独的 $1/j$ 在零处取 0。由 (16)、(17) 得（允许差一个与 $n$ 无关的常数）
$$
 A_n=2e(P_n-2)+4d(J_n-1)+2+2H_n+(1-2J_n)/d-1/d^2.
$$
因此 $n(U_n+U_{n-1})=A_n-A_{n-1}$，且 $d V_n-l V_{n-1}=U_n+U_{n-1}$。特别当 $n\ge2$ 为偶数时，
$$
 U_n+U_{n-1}=
 \frac{4P_n}{n}+\left(\frac4n+\frac4l+\frac4d\right)J_n
 +\frac2{d^2}-\frac{12}l-\frac2{l^2}+\frac6n-\frac7{n^2}.
\tag{18}
$$
取 $Y_n=(-1)^n U_n+(2n+1)V_n$，则 $Y_0=4$，且
$$
 Y_r=4+2\sum_{i=1}^s(U_{2i}+U_{2i-1}).
\tag{19}
$$
因为奇数步的增量完全为零。至此所有分母只用到 $1,\ldots,2r+1$ 和 2 的幂，可回到 $\mathbb F_p$。

## 3. 区间换元与折叠

以下在 $\mathbb F_p$ 中。对 $0\le i\le s$ 记
$$
 b=h-2i,\qquad D_i=H_{b-1},\quad E_i=H_i,\quad A_i^*=H_{2i}.
$$
$b\ge1$，而 $i\ge1$ 时
$\Delta D_i=-1/b-1/(b+1)$。从 $H_{h-j}=H+2H_{2j}-H_j$（$0\le j\le h$，反射奇下标）得
$$
 P_{2i}=A_i^*+E_i,\qquad
 J_{2i}=E_i+\tfrac12(D_i+1/b-H-A_i^*).
$$
在 (18)、(19) 中用 $4i+1=-2b,\ 4i-1=-2(b+1)$。令
$$
 \Sigma=\sum_{i=1}^s(H_{2i}-H_i)
 \left(\frac1i+\frac1{h-2i}+\frac1{h-2i+1}\right),\qquad D=D_s .
$$
逐项展开再望远镜求和得到
$$
\begin{aligned}
 Y_r={}&4+2\Sigma-2H(E+D-D_0)+5E^2+D^2-D_0^2+2ED+\frac32 S_s\\
 &+\sum_{i=1}^s\left[-\frac2{i(b+1)}+\frac{12}{b+1}+\frac6i\right].
\end{aligned}
\tag{20}
$$
下面列出核对 (20) 的中间式。式 (19) 中每一项 $2(U_{2i}+U_{2i-1})$ 的含调和数部分可整理为
$$
 2\left[(A_i^*-E_i)\Delta(E_i-D_i)-H\Delta(E_i+D_i)
 +5E_i\Delta E_i+D_i\Delta D_i+D_i\Delta E_i+E_i\Delta D_i\right].
$$
纯有理部分为
$$
 \frac2b(\Delta E_i+\Delta D_i)+\frac1{b^2}+\frac{12}{b+1}
 -\frac1{(b+1)^2}+\frac6i-\frac7{2i^2}.
$$
将 $2E_i\Delta E_i=\Delta(E_i^2)+(\Delta E_i)^2$ 和相应的乘积公式代入，余下的纯有理部分正好等于
$\frac3{2i^2}-\frac2{i(b+1)}+\frac{12}{b+1}+\frac6i$。

只需化简 $\Sigma$。置 $c=h-2s$。将 $j=2i,2i-1$ 配对，有
$$
\begin{aligned}
\Sigma={}&
 \sum_{i=1}^s\frac{H_{2i}-H_i}{i}
 +\sum_{j=1}^{2s}\frac{H_j-H_{\lfloor j/2\rfloor}}{h-j}
 -\sum_{i=1}^s\frac1{2i(b+1)}\\
={}&
 \sum_{i=1}^s\frac{H_{2i}-H_i-H_{h-2i}}{i}
 +H^2-S_h-\sum_{i=1}^{c-1}\frac{H_{h-i}}i+ED
 -\sum_{i=1}^s\frac1{2i(b+1)} .
\end{aligned}
\tag{21}
$$
第一行末项来自 $H_{2i-1}-H_{i-1}=H_{2i}-H_i+1/(2i)$。第二行用
$\sum_{i<h}H_{h-i}/i=H_h^2-S_h$，由按两下标之和分组或部分分式可得。含 $\lfloor j/2\rfloor$ 的和则先取 $1\le i\le s$，内层为 $\sum_{j=2i}^{2s}1/(h-j)=H_{h-2i}-D$。

当 $p=6s+1$ 时 $c=s$，当 $p=6s+5$ 时 $c=s+2$。故
$$
 \sum_{i=1}^{c-1}\frac{H_{h-i}}i-
 \sum_{i=1}^s\frac{H_{h-i}}i
 =
 \begin{cases}
 -H_{h-s}/s & (p=6s+1),\\
 H_{h-s-1}/(s+1)&(p=6s+5)
 \end{cases}
 =6H_r .
$$
其中第一种情形 $s\ge1$。在 (21) 用 $H_{h-j}=H+2H_{2j}-H_j$ 两次，得到
$$
 \Sigma=-2B-2HE-6H_r+H^2+ED-\sum_{i=1}^s\frac1{2i(b+1)} .
$$
代回 (20)，所有纯有理求和同时消失，因为 $b+1=h+1-2i=1/2-2i$ 使
$-3/(i(b+1))+12/(b+1)+6/i=0$。由 $D=E+6,\ D_0=H+2$ 及[主文 (6)](README.md)，
$$
 Y_r=-4B+10E^2-8HE+3H^2+24E+36+\frac{15}{2}S_r .
$$

最后 $(-1)^r=\varepsilon,\ 2r+1=\varepsilon/3$ 在模 $p$ 下成立。反射 $H_{2r}=H_{p-1-2r}$ 后，$J_r=E+3(1-\varepsilon)/2$。由 (13) 和 (17)，
$$
 C_3=\tfrac32 U_r+\tfrac12 V_r+6W_r'
 =\frac{3\varepsilon}2\left(Y_r-24J_r-\frac{12}{2r+1}\right).
$$
故得到式 (4)。$p=5$ 时的偶数步和为空，上述端点换元和 $D=D_0$ 仍成立。
