# 临界增长层的普通素数配对和选层精度

采用[原临界问题](../rh_critical/README.md)的 $s=\log 2,\ z=L/60,\ \xi_*=-c_S-19/24+7s/4,\ r=1/2$ 和同一外窗 $\chi$。写 $M_0=\int\chi,\ h(t)=\log t-M_1/M_0,\ V_\chi=\int\chi h^2>0$。证明使用[相位变化](transition.md)与[指数余项](exponential.md)。它把[固定逆对数阶判据](../rh_critical/odd_second/growing.md)推进到指数随窗口增长的情形。仍只比较指定的真实整层，不允许在层内拆选。

取 $J_0=\sqrt{L/\ell},\ \ell=\log L$。定义
$$
 d_j=[w^j]\frac{\sin\pi w}{\pi},\quad
 E_j=\exp(-4bj^2/(\pi^2 L)),\qquad
 b=\gamma+\sum_{p\le z}\frac{\log p}{p-1}.
$$
对每个固定 $D_0>0$，以下结果对 $j\le D_0 J_0$ 一致，$t$ 遍历闭窗口。

* 偶数 $j\ge2$ 有 $A_j(Xt)/(Xt)=2s c_j(1/2) E_j(1+o(1))$。
* 奇数 $j\ge3$ 有 $A_j(Xt)/(Xt)=d_j E_j(-s h(t)+o(1))/L$。误差在括号内取绝对值，允许 $h(t)=0$。
* 若奇数 $j\to\infty$，普通素数与该层的双向混合满足
$$
 \boxed{\displaystyle
 \frac{2L^2}{X}\langle P,A_j\rangle_\chi
 =-240s^2 M_0\,d_{j-2} E_j\,(1+o(1)).} \tag{1}
$$
连续积分和闭整数求和均成立。若 $j/J_0\to a>0$，轮积阻尼 $E_j\to e^{-4a^2/\pi^2}$。固定奇数层的混合项仍须保留 [原二阶公式](../rh_critical/odd_second/README.md) 中与 $d_j$ 成正比的常数。

## 1. 中心移位后的奇投影

沿用[相位证明](transition.md)的 $G_M,H^*,Y,B_*,q$。本篇 $\mathcal E(w)=e^{\pi|\Im w|}$。记
$$
 D_*(w)=D(w,\tfrac12-bw/L),\quad
 \widehat d_j=[w^j]D_*(w),\quad
 a_2=\sum_{p>z}\frac{(p-1)\log p}{p^3}\sim1/z .
$$
$D_*$ 是奇函数。对 $|w|\le q\le D_1 J_0,\ q\ge1$，记 $[f]_{\rm o}=(f(w)-f(-w))/2$。我们先证
$$
 [G_M]_{\rm o}
 =s w+\frac{D_*}L(-s h(t)+2s a_2 w^2)
 +O\left(\mathcal E(w)
 \left\{\frac q{L^2}+\frac{q^{7/2}\ell^3}{L^3}\right\}\right).
 \tag{2}
$$
这比直接对一般相位公式取奇投影精细。第一项 $s w$ 在本文的合数层上没有系数。

令 $u_0=1/2-bw/Y$，则
$$
 B_*/Y=u_0+\Delta/Y,\qquad
 \Delta=\xi_*-\tfrac12\log(tv)+O(X^{-1/2}).
$$
$\mathscr C(w,u)=w+\mathscr C(-w,1-u)$ 在内部邻域解析延拓，故 $\mathscr C(w,u_0)$ 的奇部恰为 $w/2$。而 $D(w,u_0)$ 为奇函数。对 $u$ 的前两阶导数分别有 $O(q\mathcal E)$ 和 $O(q^2\mathcal E)$ 界，这是因为 $q^2\ell/L$ 有界。又
$$
 D(w,u_0)=D_*(w)+O(\mathcal E q^2\ell/L^2)
         =D_*(w)+O(\mathcal E/L).
$$
所以零阶项的奇部为 $w/2+\Delta D_*/L+O(\mathcal E q/L^2)$。

一次项为 $H^*_{01}D(w,B_*/Y)/Y$。后一个因子可换成 $D_*/L$，代价 $O(\mathcal E q/L^2)$。由[相位证明 (4)](transition.md)，$H^*_{01}$ 的偶部为
$$
 c_S+a_2 w^2+O(q^4/z^3).
$$
这是因为对 $k\ge2$，局部 $w^k$ 系数为 $(p-1)\log p/p^{k+1}$，且 $q/p=o(1)$。乘上 $1/L$ 后余项可并入 $O(q/L^2)$。积分用
$\int\Omega_1(\Delta+c_S)=-s h(t)+O(X^{-1/2})$。

## 2. 为什么二阶项没有同量级污染

由 (3) 的系数界及 (6) 的导数界，三次起的总和由首项控制，为
$O(\mathcal E q^{7/2}\ell^3/L^3)$。二次项需分开。设 $b_2=f''(0)$，其中 $f$ 如[相位证明第 1 节](transition.md)。有
$$
 H^*_{11}=-w b_2+O(1),\qquad
 H^*_{02}=-w b_2/2+O(1),\qquad b_2\ll\ell^2 .
$$
确实，大素数对数尾在 $|S|,|U|\le c/\ell$ 上为
$O(q^2/(z\ell))$，在前篇的估计中用
$\sum_{p>z}p^{-2+4c/\ell}\ll 1/(z\ell)$ 即得。其二次系数为 $O(q^2\ell/z)=O(1)$。无标记部分除 $Z(U)$ 外每个局部因子在 $|U|\le c/\ell$ 的二阶对数导数是 $O((\log p)^2/p^2)$，故合计有界。把对数换回乘积时的一次系数平方由 (4) 有界。

余下可能大的项为
$$
 -w b_2(\partial_Y+\tfrac12\partial_B)\partial_B I(Y,B_*)
 =-\frac{w b_2}{Y^2}
   \{-D(w,u)+(1/2-u)D_u(w,u)\}_{u=B_*/Y}.
$$
将 $u$ 换为 $u_0$，括号内为奇函数，乘 $w$ 后无奇部。这次替换的代价是 $O(\mathcal E q^2\ell^2/L^3)$，因为括号对 $u$ 的导数为 $O(\mathcal E(q+q^3\ell/L))=O(\mathcal E q)$。故整个二阶奇贡献是 $O(\mathcal E q/L^2)$，证明 (2)。

## 3. 逐层取系数和混合

对增长奇数 $j$ 取 $q=j/\pi$。同前文用角平均，$O(\mathcal E)$ 的第 $j$ 系数为 $O(|d_j|)$。又
$$
 D_*(w)=\frac{\sin\pi w}{\pi}\exp(4bw^2/L)
        +O(\mathcal E q^4\ell^3/L^3).
$$
因为 $\lambda(1/2-u)=4u+O(u^3)$。用[相位证明第 4 节](transition.md)同一阶乘比，得到
$\widehat d_j=d_j(E_j+O(1/j+q^4\ell^3/L^3))$。
每个固定 $j$ 直接用定圆收敛。因此在整个范围内
$\widehat d_j=d_j(E_j+o(1))$，$E_j$ 一致离零。类似地，偶层由相位定理给出，固定偶层用原定圆展开及 $c_j\ne0$。这两处的一致性均可用任意指标序列取有界或趋于无穷子列来检验。

联立 (2) 和指数余项，在所有奇数 $3\le j\le D_0 J_0$ 上有
$$
 \frac{A_j(Xt)}{Xt}
 =\frac{-s h(t)\widehat d_j+2s a_2\widehat d_{j-2}}L
 +O\!\left(|d_j|\left\{\frac j{L^2}+
 \frac{j^{7/2}\ell^3}{L^3}\right\}\right). \tag{3}
$$
第二项除以 $|d_j|/L$ 为 $O(j^2/L)=O(1/\ell)$，给出所述一致主项。取 $P(Xt)/(Xt)=-s+O(1/L)$，在外窗上第一项与常数配对为零。闭整数和中 $\sum\chi(t)h(t)/X=O(1/X)$，由有界变差即得。常数的离散矩同样只差 $O(1/X)$。于是
$$
 \frac{2L^2}{X}\langle P,A_j\rangle_\chi
 =-4s^2 M_0 L a_2\widehat d_{j-2}
 +O\left(|d_j|(j+j^{7/2}\ell^3/L)\right).
$$
用 $|d_{j-2}/d_j|=j(j-1)/\pi^2,\ j^{3/2}\ell^3/L=o(1),\
L a_2\to60$ 和 $E_{j-2}/E_j\to1$ 得 (1)。

## 4. 可增长的指数精度

令 $U=aP+\sum_{j\ge2}a_j A_j$，所有标签取 $0,1$，允许任意随窗口变化。以 $m,n$ 分别记第一个与 $a$ 不同的偶数合数层和奇数合数层，不存在时相应比值置零。对任意固定 $B_0>0$ 及任意实序列 $0\le T(X)\le B_0\sqrt{L\ell}$，
$$
 \boxed{\quad E_\chi(U)=o(X e^{-2T})
 \quad\Longleftrightarrow\quad
 e^T\frac{\pi^m}{(m+1)!}\to0,\qquad
 \frac{e^T}{L}\frac{\pi^{n-1}}{n!}\to0.\quad} \tag{4}
$$
即逆对数指数 $\beta=T/\ell$ 可以大至 $O(\sqrt{L/\ell})$。这是充要条件。阻尼有意义但在这个范围内有正下界，故不改变小阶判据。

证明取任意 $D_0>2B_0+2,\ J=\lfloor D_0J_0\rfloor$。减去 $a$ 倍完整源，按[指数余项 (3)](exponential.md)只付 $o(e^{-T})$。用[相位定理 (8)](transition.md)丢掉 $J$ 后的全体层，代价仍为 $o(e^{-T})$。写
$$
 C_e=\sum_{2\le j\le J,\ j\ {\rm even}}(a_j-a)c_j E_j,\qquad
 C_o=\sum_{3\le j\le J,\ j\ {\rm odd}}(a_j-a)d_j E_j .
$$
同奇偶族内，后一个绝对权重比前一个至多为共同常数 $\rho<1/2$，由[选层证明第 2 节](../rh_critical/odd_second/selection.md)和 $E_j$ 单调即得。故每个和的模与首个差异项的模可比，也与该和逐项取绝对值的和可比。截断前无差异则两者均取零。于是
$$
 \frac{U(Xt)}{Xt}=2s C_e-\frac{s h(t)}{L}C_o
      +o(|C_e|+|C_o|/L)+o(e^{-T}).
$$
对常数与 $h$ 取范数，连续情形两者正交，闭整数情形的 Gram 矩阵只差 $O(1/X)$，因此
$$
 \sqrt{E_\chi(U)/X}
 =s\sqrt{4M_0 C_e^2+V_\chi C_o^2/L^2}
   +o(|C_e|+|C_o|/L)+o(e^{-T}).
$$
由 $M_0,V_\chi>0$ 和首项比较得到 (4)。若某族首个差异在 $J$ 之后，其阶乘判据自动成立，由 Stirling 公式即可。

## 5. 有限阶的符号核查

正的渐近阻尼不表示每个有限阶系数都保持符号。记 $u=b/L$。复导数中多出来的乘子有两种精确展开，
$$
 \left(\frac{1+2uw}{1-2uw}\right)^w
 =(1+2uw)^w(1-2uw)^{-w}
 =\exp\!\left(\sum_{k\ge1}\frac{2(2u)^{2k-1}}{2k-1}w^{2k}\right).
$$
右侧以 $w^2$ 为变量，令指数中的系数为 $p_l$，所得乘子系数为 $f_l$，则 $f_0=1,\ l f_l=\sum_{i=1}^l i p_i f_{l-i}$。所以对正奇数 $j$，
$$
 \frac{\widehat d_j}{d_j}
 =\sum_{l=0}^{(j-1)/2}
 (-1)^l f_l \frac{j!}{(j-2l)!\pi^{2l}}.
$$

[复算](check_transition.py) 先用广义二项式相乘与右侧递推逐系数核对至 54 次，并核对相位证明中的下降阶乘估计。再取精确的代数测试值 $u=a^2/j^2$，$a=1,2,3$。用 [Machin 公式的有理界](constants.py) 逐项外取整。极限因子用交错指数级数的第 95、96 次部分和夹住。输出 [transition.json](transition.json) 中所有区间的端点都须除以 $10^{15}$。例如 $a=3$ 时，

| $j$ | $\widehat d_j/d_j$ |
|---|---:|
| 15 | $[-0.003626422295813,-0.003626422295812]$ |
| 31 | $[0.008382498856865,0.008382498856866]$ |
| 255 | $[0.023727594556403,0.023727594556404]$ |
| 极限 | $[0.026054556534563,0.026054556534564]$ |

这些是显式平移乘子的核查，没有将代入的 $u$ 当作某个真实二进窗口的轮积。原算术层与乘子之间仍需 (3) 的余项估计。
