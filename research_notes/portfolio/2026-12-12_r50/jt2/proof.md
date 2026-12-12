# 七个终止和确定原截断的模 $p^3$ 值

**定理。** 对每个素数 $p>3$，
$$
 \boxed{\displaystyle
 W_p=\sum_{n=0}^{p-1}(6n+1)\frac{\binom{2n}{n}^{\!2}\binom{3n}{n}}{216^n}
 \equiv \varepsilon p\pmod{p^3},\qquad
 \varepsilon=
 \begin{cases}1&p\equiv1\pmod3,\\-1&p\equiv2\pmod3.\end{cases}}
 \tag{1}
$$
即 $\varepsilon=(\frac{-3}{p})$。以下只使用有限有理恒等式、分块和一个固定秩的线性系统。尤其不把已知的首位同余或 (1) 的任何猜想当作证明输入。

## 1　精确终止和

引入
$$
 b_n(s)=2^{-n}\frac{(1/2+s)_n(1/3)_n(2/3)_n}
 {(1)_n(1+s)_n(1+2s)_n},\qquad w(s,n)=1+6s+6n.
$$
$(a)_n$ 为上升阶乘。$b_n(0)$ 恰为 (1) 的未加权项。对整数 $H\ge0$，令
$$
 x_H=-H-\tfrac12,\quad
 S_H=\sum_{n=0}^H b_n(x_H)w(x_H,n).
$$
上、下分别出现 $(-H)_n,(-2H)_n$，所用下标都没有零分母。断言
$$
 S_H=-2\prod_{i=1}^H\frac{(6i-1)(6i+1)}{(6i-3)^2}.
 \tag{2}
$$

为证此式，写 $v_H(n)=b_n(x_H)$，$w_H(n)=6n-6H-2$，
$$
 C_H=\frac{36H^2-1}{9(2H-1)^2},\qquad
 g_H(n)=\frac{n(12H-12n-2)}{n-2H}.
$$
对 $H\ge2,\ 0\le n\le H$ 有
$$
 \begin{aligned}
 &v_H(n)w_H(n)-C_H v_{H-1}(n)w_{H-1}(n)\\
 &\hspace{15mm}=v_H(n+1)g_H(n+1)-v_H(n)g_H(n).
 \end{aligned}
 \tag{3}
$$
确实，除以 $v_H(n)$ 后只需代入
$$
 \frac{v_H(n+1)}{v_H(n)}
 =\frac{(n-H)(3n+1)(3n+2)}
 {9(n+1)(2n+1-2H)(n-2H)},
$$
$$
 C_H\frac{v_{H-1}(n)}{v_H(n)}
 =\frac{2(H-n)(36H^2-1)}
 {9(2H-2n-1)(n-2H)(n-2H+1)} .
$$
乘去分母并展开即为多项式恒等式。[复算程序](verify.py) 也按两个符号变量逐项检查。$n=H$ 时把 $v_{H-1}(H)$ 取为其确切的零值，此处 $(-2H+2)_H$ 仍非零。又 $H+1<2H$，故 $v_H(H+1)=0$ 且 $g_H(H+1)$ 有定义。$g_H(0)=0$，求和得 $S_H=C_H S_{H-1}$。单独算 $S_0=-2,\ S_1=-70/9$，这也避免在 $H=1$ 的右端点使用 $g_1(2)$。得到 (2)。

## 2　终止和的一次伸缩

精确等式先在 $\mathbf Q$ 中计算，取同余时再检查 $p$ 整性。记 $h=(p-1)/2$。本节只需 $p>3$。对整数 $r\ge0$，置
$$
 k=2r+1,\quad H=h+rp,\quad x=x_r=-r-\tfrac12,\quad x_H=px.
$$
用奇数双阶乘改写 (2)，$N=2H+1$ 时有
$$
 S_H=-\frac{2N^2(3N)!!}{3^{3H+1}(N!!)^3}.
 \tag{4}
$$
确实，(2) 中的分子积就是不超过 $3N$ 的奇数中剔除三的倍数后的乘积，其中因子 $1$ 可略去。它等于 $(3N)!!/(3^{H+1}N!!)$，分母积为 $3^{2H}(N!!/N)^2$。

令 $N=kp$。记 $D_p(N)$ 为不超过 $N$、不被 $p$ 整除的正奇数之积。将 $N!!$ 中的 $p$ 倍数**整个**抽走，含其单位部分，得
$$
 N!!=p^{(k+1)/2} k!!\,D_p(N).
$$
对 $(3N)!!$ 同理。将其代入 (4)，所有抽出的短阶乘重新组成 $S_r$，$p$ 的总幂为 $2+(3k+1)/2-3(k+1)/2=1$，故精确等式为
$$
 S_{h+rp}=pS_r\,3^{-3kh}\frac{D_p(3N)}{D_p(N)^3}.
 \tag{5}
$$
这没有约去 $S_r$。任意大 $r$ 时，它本身允许有 $p$ 分母。

对 $D_p(N)$ 的每个因子 $u$，配上 $2N-u,2N+u$。这两批数恰好列出 $N$ 与 $3N$ 之间的全部正奇数 $p$ 单位。共有 $kh$ 对。因而
$$
 \frac{D_p(3N)}{D_p(N)^3}
 =(-1)^{kh}
 \prod_{\substack{1\le u<N,\ u\ {\rm odd}\\ p\nmid u}}
 \left(1-\frac{4N^2}{u^2}\right)\equiv(-1)^{kh}\pmod{p^3}.
 \tag{6}
$$
为证最后一步，把 $N=2rp+p$ 按长 $2p$ 的整段和最后长 $p$ 的半段拆开。整段中奇数的非零剩余类恰遍历一遍，逆平方和为零模 $p$。半段中恰取每对 $\pm u$ 的一个代表，逆平方和也为零模 $p$。乘积中两次及以上修正已含 $p^4$。

写
$$
 U=\varepsilon(-1)^h 3^{-3h}.
$$
由 Euler 判别及二次互反，$(-1)^h 3^{-3h}\equiv(\frac{-3}p)=\varepsilon\bmod p$，故 $U\equiv1\bmod p$。记 $t=(U-1)/p$。在后面使用的短积 $S_r$ 为 $p$ 整的范围中，由 (5)、(6) 得
$$
 \boxed{\displaystyle
 S_{h+rp}/p\equiv\varepsilon U^{2r+1}S_r\pmod{p^3},\qquad
 S_{h+rp}/p\equiv\varepsilon(1-2ptx_r)S_r\pmod{p^2}.}
 \tag{7}
$$
第二式的关键是乘数关于 $x_r$ 为一次式，常数项就是 $\varepsilon$。无需另算 $t$。

## 3　对有限和作相同分块

现取 $p\ge13,\ 0\le r\le6$。定义包含整块 $p$ 项的二变量有理函数
$$
 \begin{aligned}
 \mathcal F(s,y)
 =\sum_{i=0}^{p-1}
 &(1+6s+6y+6i)\,2^{-i}\\
 &{}\cdot\frac{(1/2+s+y)_i(1/3+y)_i(2/3+y)_i}
 {(1+y)_i(1+s+y)_i(1+2s+y)_i}.
 \end{aligned}
 \tag{8}
$$
它在 $(0,0)$ 的 Taylor 系数全属于 $\mathbf Z_{(p)}$，因为 $i<p$。所求 $W_p=\mathcal F(0,0)$。在 $S_{h+rp}$ 中按下标 $n=qp+i$ 分块，得到
$$
 S_{h+rp}=\sum_{q=0}^{r} b_{qp}(px)\,\mathcal F(px,pq).
 \tag{9}
$$
最后一块也可写满 $p$ 项。此时 $1/2+px+rp=-h$，$i>h$ 时分子为零，而 (8) 的分母始终是单位。因此 (9) 是精确有理数等式。

取 $r=0$，(9) 和 (7) 说明 $\mathcal F(-p/2,0)\equiv0\bmod p$，故 $\mathcal F(0,0)\in p\mathbf Z_{(p)}$。于是有总次数至多二的多项式 $P(X,Y)$，使
$$
 \mathcal F(pX,pY)/p\equiv P(X,Y)\pmod{p^2}.
 \tag{10}
$$
准确地说，先在形式幂级数中代入再除以 $p$，其常数项为 $W_p/p$，一次项为原函数的两条一阶系数，二次项系数全含因子 $p$，其余项都含 $p^2$。取到二次就得到 $P$，对所有 $p$ 整的 $X,Y$ 可用。

接下来只需把 (9) 的前因子化到模 $p^2$。对
$a\in\{1/2,1/3,2/3,1\}$，令 $0\le k_a<p$ 唯一满足 $a+k_a\equiv0\bmod p$，并置
$$
 a^*=\frac{a+k_a}{p},\qquad
 U_a=\prod_{\substack{0\le i<p\\ i\ne k_a}}(a+i).
$$
$1/2,1$ 各自固定，$1/3,2/3$ 或固定或互换。把 $(a+pz)_{qp}$ 分成长 $p$ 的各块，恰有
$$
 (a+pz)_{qp}=p^q(a^*+z)_q
 \prod_{j=0}^{q-1}\prod_{i\ne k_a,\ 0\le i<p}(a+i+p(z+j)).
 \tag{11}
$$
对 $p$ 整的 $z$，每个内层乘积都是单位，且与 $U_a$ 模 $p^2$ 同余，因为所有非零剩余类的倒数和为零。分式精度先在这些单位上计算。

用于 (9) 时，(11) 给出各自 $p^q$，上下各三次，严格抵消。剩下分母里的短积为
$$
 (1)_q,\quad (1+x)_q=(1/2-r)_q,\quad
 (1+2x)_q=(-2r)_q .
$$
当 $0\le q\le r\le6,\ p\ge13$，它们都是单位。特别 $r=0$ 时只有 $q=0$，空积为一。分子短积可含额外的 $p$，不需要除以它们。综上
$$
 b_{qp}(px)\equiv b_q(x)K^q\pmod{p^2},\qquad
 K=2^{1-p}\frac{U_{1/2}U_{1/3}U_{2/3}}{U_1^3}\equiv1\pmod p.
 \tag{12}
$$
令 $K=1+p a_0$。将 $(1+p a_0Y)P(X,Y)$ 舍去三次项，得总次数至多二的 $Q(X,Y)$。因 $P$ 的二次项都含 $p$，舍去的三次项全含 $p^2$。于是
$$
 Q(0,0)=W_p/p,\qquad
 \frac{S_{h+rp}}p
 \equiv\sum_{q=0}^r b_q(x_r)Q(x_r,q)\pmod{p^2}.
 \tag{13}
$$
(10) 和 (12) 分别在除以 $p$ 后保留了二位与在乘法前保留了二位。

## 4　七个线性泛函

对总次数至多二的多项式 $F$ 定义
$$
 \Lambda_r(F)=\sum_{q=0}^r b_q(x_r)F(x_r,q)
 \quad(0\le r\le6).
$$
令
$$
 Q_0(X,Y)=\varepsilon(1-2ptX)(1+6X+6Y).
$$
由 $S_r=\Lambda_r(1+6X+6Y)$，(7) 和 (13) 给出
$$
 \Lambda_r(Q-Q_0)\equiv0\pmod{p^2},\qquad 0\le r\le6.
 \tag{14}
$$
**有限秩检验。** 在有序基 $(1,X,Y,X^2,XY,Y^2)$ 下，取前五行 $r=0,\ldots,4$，末行分别用 $5,6$，行列式为
$$
 d_5=\frac{356382605312}{1453099965194745},\qquad
 d_6=\frac{10454421864448}{15070722496162641}.
$$
两个分母分别为 $3^{25}5\cdot7^3$ 和 $3^{26}7^2\cdot11^2$，分子最大公因数为 $65536=2^{16}$。所以每个 $p\ge13$ 都至少有一个单位行列式。为直接复核该小计算，第 $r$ 行为
$$
 (M_0,x_rM_0,M_1,x_r^2M_0,x_rM_1,M_2),\quad
 M_j=\sum_{q=0}^r q^j
 \frac{(-r)_q(1/3)_q(2/3)_q}{2^q q!(1/2-r)_q(-2r)_q}.
$$
$M_0$ 中 $0^0=1$。附录 [有理矩阵](rows.json) 和 [程序](verify.py) 给出逐项值及按排列展开的行列式。

由 (14) 有系数同余 $Q\equiv Q_0\bmod p^2$，在 $(0,0)$ 取值得
$$
 \frac{W_p}{p}=Q(0,0)\equiv Q_0(0,0)=\varepsilon\pmod{p^2}.
$$
这证明 $p\ge13$ 的 (1)。对 $p=5,7,11$，原始二项式和模 $p^3$ 的最小非负剩余依次是 $120,7,1320$，均符合。至此所有 $p>3$ 都已包括。

## 5　同一证明给出的二变量结论

比较 $Q$ 和 $Q_0$，还得到整个截断的二变量同余。对 $p\ge13$ 及任意 $X,Y\in\mathbf Z_{(p)}$，
$$
 \boxed{\displaystyle
 \mathcal F(pX,pY)\equiv
 \varepsilon p(1+6X+6Y)
 \big(1-2ptX-p a_0 Y\big)\pmod{p^3}.}
 \tag{15}
$$
这里 $t=(U-1)/p,\ a_0=(K-1)/p$ 都由明确单位积给出。(15) 由 (10) 和 $Q\equiv(1+p a_0Y)P$ 直接推出。其各一次、二次系数同时受 (14) 控制。特别 $1+6X+6Y=0$ 的整条直线上，这个截断都为零模 $p^3$。
