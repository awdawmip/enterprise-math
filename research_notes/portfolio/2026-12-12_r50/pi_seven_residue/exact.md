# 秩七余差的整系数两变量表示

## 1　以 $y=X+Y$ 为新坐标

取素数 $p\ge5$，$\chi=(-1)^{(p-1)/2}$，$z=1/64$。使用 [Gourevitch 全层证明](../pi_seven/powers.md) 的 $\Phi,G,C,\mathcal L,\mathscr K$。作线性换元
$$
 x=X,\qquad y=X+Y .
$$
这在 $\mathscr A=\mathbf Z_p\langle x,y\rangle$ 中保持整性、最低系数赋值 $\nu$ 及模 $p^d$ 总次数。以新坐标改写 $\mathcal L,\mathscr K$，记为 $T,K$。定义
$$
 \begin{aligned}
 A(x,y)&=z(y+1/2)^3((y+1/2)^2-4x^2)^2,\\
 B(x,y)&=y^3(y^2-x^2)^2,\\
 w(x,y)&=168y^3+76y^2+14y+1-16x^2(6y+1),\\
 b_n(x,y)&=\prod_{i=0}^{n-1}\frac{A(x,y+i)}{B(x,y+i+1)},\\
 (\mathcal D h)(x,y)&=A(x,y)h(x,y+1)-B(x,y)h(x,y).
 \end{aligned}
 \tag{1}
$$
$b_n(x,x)$ 等于原始的含参核，$b_n=b_n(0,0)=\binom{2n}n^7/2^{20n}$。原始截断记为 $W_N=\sum_{n<N}b_n w(0,n)$。令 $x_m=m+1/2$，则
$$
 K=\bigcap_{m\ge0}
   \ker\left(f\mapsto\sum_{n=0}^m b_n(x_m,x_m) f(x_m,x_m+n)\right).
$$
由 [前篇 (19)](../pi_seven/powers.md)，
$$
 \begin{aligned}
 \phi(x,y)&=C(x,y-x)=\Phi(x,y-x)/G(x),\\
 T f&=\phi(x,y)\sum_{i=0}^{p-1} b_i(px,py) f(px,py+i),\\
 T K&\subset p^7 K,\qquad g=(Tw-\chi p^3 w)/p^7\in K.
 \end{aligned}
 \tag{2}
$$

**归一化正好相消。** $\phi$ 就是按新参数直接构成的 [整块单位积](../pi_power/block.md)。新上参平移为 $-2,-2,0,0,0,2,2$，新下参平移为 $-1,-1,0,0,0,1,1$。因为相邻 $y$ 的单位积比已相同，只须证 $\Phi(x,-x)=G(x)$。

令 $J$ 为 [单位对数的离散原函数](../jt2_gamma/limit.md)，$c=-1/2$。用旧平移组 $\lambda,\mu$，有
$$
 \begin{aligned}
 \log_p\Phi(X,Y)
   &=(p-1)Y\log_p z\\
   &\quad+\sum_j[J(c+p\lambda_jX+pY)-J(c+p\lambda_jX)]\\
   &\quad-\sum_j[J(p\mu_j X+pY)-J(p\mu_j X)].
 \end{aligned}
$$
先取非负整数 $Y$，右边逐项数出整块乘积中的所有单位，随后由连续性延拓。$J(c+u)$ 与 $J(u)$ 对 $u\in p\mathbf Z_p$ 都为奇函数。代入 $Y=-x,\ X=x$，由新平移组的对称性及 [前篇 (18)](../pi_seven/powers.md)，
$$
 \log_p\Phi(x,-x)-\log_p G(x)
 =-(p-1)x\log_p z+3[J(c+px)+J(px)-J(2px)].
$$
把 $1,\ldots,2px$ 的单位分奇偶两组，得
$$
 J(2px)=J(c+px)+J(px)+2(p-1)x\log_p 2 .
$$
同样先在非负整数 $x$ 处证明，再延拓。由 $z=2^{-6}$，上面的对数差为零。两者均在 $1+p\mathbf Z_p\langle x\rangle$ 内，故相等。于是
$$
 \boxed{\phi(x,0)=1,\qquad
       b_{pn}(px,0)=\phi(x,n)b_n(x,0).}
 \tag{3}
$$
这些含参核的等式在分式域中解读。第二式由剥去各上、下参的 $p$ 倍数得到，亦刻画了归一化单位积。

## 2　差分整除

**定理一。** 有唯一 $L\in\mathscr A$ 满足
$$
 \boxed{g=\mathcal D(\phi L).}
 \tag{4}
$$
当 $p\ge7$ 时 $L\bmod p$ 为常数。当 $p=5$ 时 $\ell(y)=L(0,y)$ 满足 $\deg(\ell\bmod5)\le1$。

先看 $\mathcal D\mathscr A\subset K$。相邻项比使求和逐项抵消，下端 $B(x_m,x_m)=0$，上端 $A(x_m,x_m+m)=0$。若 $h\bmod p$ 非零，$\mathcal D h$ 模 $p$ 的最高次齐次项为 $(A_{\rm top}-B_{\rm top})h_{\rm top}$，其中前两项取总次数七的部分。该乘数非零，因为 $p\ne7$ 时 $y^7$ 系数 $z-1$ 为单位，$p=7$ 时 $x^2 y^5$ 系数 $-8z+2\equiv-6\bmod7$ 为单位。所以 $\mathcal D$ 保持系数赋值，模 $p$ 总次数增加七，(4) 中解唯一。

**$p\ne7$ 的存在性。** 由 [一变量商定理二](../pi_power/quotient.md)，在 $x=0$，$T$ 在七维差分商上的初等因子赋值为 $0,1,\ldots,6$。与 [秩三两变量整除](../jt2_exact/README.md) 同样，按 $y$ 降幂，因 $z-1$ 为单位，对每个 $f\in K$ 可整分解
$$
 f=\mathcal D h+R,\quad R\in\mathbf Z_p\langle x\rangle[y],\quad\deg_y R<7.
$$
$R\in K$。若 $R(0,y)\ne0$，则 $(T^j R)(0,y)$ 的商坐标赋值至多 $\nu(R(0,y))+6j$，但由 (2) 及商投影不降赋值，该赋值至少 $7j$。所以 $R(0,y)=0$。各 $x_m\ne0$，故 $R/x\in K$。反复使用可知 $R=0$。这证明 $K=\mathcal D\mathscr A$，尤其适用于 $g$。

**$p=7$ 的存在性。** 此时 $z-1$ 非单位，见 [六维商证明](seven.md)。其中只用到 (1)–(3)，不依赖 (4)。

## 3　低次项

若 $p\ge7$，
$$
 \deg(\phi^{\pm1}\bmod p^5)\le4 .
$$
按 [单位积的离散求和构造](../pi_power/block.md)，对数中编号 $r\ge1$ 的项总次数至多 $r+1$，赋值至少 $r-v_p(r)-\lfloor\log_p(r+1)\rfloor$。$r=1,\ldots,4$ 时完整单位逆幂和都在模 $p$ 下消失，实际下界为 $r+1$。$r\ge5$ 时所示下界至少为五，先核对 $5,6,7$，再用 $r-2\lfloor\log_7(r+1)\rfloor\ge5$。计入一次项并取正负指数，五次及以上乘积除以阶乘后赋值仍至少为五。因此
$$
 p^7g/\phi
 =\sum_{i<p} b_i(px,py)w(px,py+i)-\chi p^3 w/\phi
 \pmod{p^8}
$$
的次数至多七。第一项使用总次数 $j$ 系数被 $p^j$ 整除，第二项用 $w$ 总次数三。由于 $\phi\equiv1\bmod p$，得 $\deg(g\bmod p)\le7$。由 (4) 的次数增量，$L\bmod p$ 为常数。

对 $p=5$ 只取 $x=0$。此处 $\deg_y(\phi^{\pm1}\bmod5^5)\le5$。具体地，对数中 $r=1,2,3,4$ 项分别至多 $2,3,4,5$ 次，赋值分别至少 $2,3,4,4$。$r=5$ 时，上参单位组和下参单位组都在 $u\mapsto5-u$ 下不变。成对计算可见每组的逆五次幂和都被 $5^2$ 整除，因为 $u^{-5}+(5-u)^{-5}\equiv0\bmod25$。这给出求和后至少 $5-1-1+2=5$ 位。$r\ge6$ 用 [一变量界 (6)](../pi_power/block.md) 即可。指数展开中第五次幂除以 $5!$ 后只有五个一次项的乘积可能低于五位，六次及以上的乘积都至少五位。少于五个因子时，若总次数超过五，上述逐项赋值也保证至少五位。于是 $\deg_y(g(0,y)\bmod5)\le8$，由 $z-1$ 在五进下为单位得到 $\deg_y(\ell\bmod5)\le1$。

## 4　精确端点

直接在整块内部消去差分项，得到
$$
 T\mathcal D h=p^7\mathcal D\big(\phi(x,y) h(px,py)\big).
 \tag{5}
$$
下端使用 $B(px,py)=p^7 B(x,y)$。上端用
$$
 \phi(x,y)b_p(px,py)B(x,y+1)=A(x,y)\phi(x,y+1),
$$
这由短积中抽出每条上、下参的唯一 $p$ 因子得到，先乘上 $B(x,y+1)$ 再消去分母。

于是
$$
 T^a w-\chi p^3 T^{a-1}w
 =p^{7a}\mathcal D\left(
 L(p^{a-1}x,p^{a-1}y)\prod_{j=0}^{a-1}\phi(p^j x,p^j y)\right).
$$
在 $x=0$ 取 $M_N(f)=\sum_{n<N} b_n f(0,n)$，有
$M_N(T f)=M_{pN}(f)$ 与 $M_N(\mathcal D h)=N^7 b_N h(0,N)$。再由 (3) 合并单位积，得到精确等式
$$
 \boxed{\displaystyle
 \frac{W_{p^a N}-\chi p^3 W_{p^{a-1}N}}
 {(p^aN)^7 b_{p^aN}}=L(0,p^{a-1}N)=\ell(p^{a-1}N).}
 \tag{6}
$$
取 $a=1,N=1,5$，两次直接计算在 $p=5$ 时给出 $\ell(1)\equiv3,\ \ell(5)\equiv0\bmod5$，见 [证书](checked.json) 的 `root5` 与 `diagnostics`。结合第 3 节次数界，得
$$
 \ell(y)\equiv3y\bmod5.
 \tag{7}
$$
这里的 (7) 是系数同余。
