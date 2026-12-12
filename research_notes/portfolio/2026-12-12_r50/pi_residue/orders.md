# 精确赋值与素数七的唯一额外零点

沿用 [式 (9)](transfer.md) 与 [式 (17)](horizontal.md)。对正整数 $a,N$，令
$$
 D_{a,N}=W_{p^aN}(0)-p^2 W_{p^{a-1}N}(0),\qquad
 \ell(Y)=L(0,Y).
$$
精确等式为
$$
 \frac{D_{a,N}}{(p^a N)^5 b_{p^a N}}=\ell(p^{a-1}N).
 \tag{33}
$$
下述结果给出归一化后可能多出来的 $p$ 因子。

## 1　前若干阶的系数增益

对 $p\ge7$ 有
$$
 \boxed{\deg(\ell\bmod p^{d+1})\le d\qquad(0\le d\le p-5).}
 \tag{34}
$$
在本节只取 $X=0$。先证 $\Phi^{\pm1}\bmod p^t$ 次数至多 $t-1$，$1\le t\le p-1$。按 [一变量界 (6)](../pi_power/block.md)，$\log\Phi$ 除一次项外，每个编号 $r\ge1$ 的贡献次数至多 $r+1$，赋值至少
$$
 r+1-v_p(r)-\lfloor\log_p(r+1)\rfloor .
$$
$r\le p-2$ 时这个下界为 $r+1$。$r=p-1,p$ 时为 $p-1$。$r\ge p+1$ 时也至少为 $p-1$，因为 $r+1-2\lfloor\log_p(r+1)\rfloor\ge p-1$。取指数时，少于 $p$ 个因子的乘积没有阶乘损失。$k\ge p$ 个因子除以 $k!$ 后赋值仍至少 $k-(k-1)/(p-1)\ge p-1$，结论成立。

由 $p^5 F/\Phi$ 是 [式 (1)](transfer.md) 的内和减去 $p^2 w/\Phi$，内和的 $j$ 次系数属于 $p^j\mathbf Z_p$。对 $0\le d\le p-5$，$w/\Phi$ 在模 $p^{4+d}$ 下至多 $5+d$ 次，所以
$$
 \deg(F/\Phi\bmod p^{1+d})\le 5+d .
$$
各 $d$ 同时成立，乘回 $\Phi$ 后仍有同样次数界。具体地，用 $p$ 进数位展开，$\Phi$ 的第 $i$ 位多项式次数至多 $i$，$F/\Phi$ 的第 $j$ 位次数至多 $5+j$，只需保留 $i+j\le d$ 的项。

由 (3)，$F=\mathcal D(\Phi\ell)$。在 $X=0$ 时 $\mathcal D Y^j$ 首项为 $(z-1)Y^{j+5}$，这里 $z-1$ 是单位。故模 $p^{1+d}$ 后 $\Phi\ell$ 至多 $d$ 次。再乘 $\Phi^{-1}$ 得 (34)。

一个直接后果是，对 $1\le k\le p-4$，$\ell$ 的 $k$ 次及以上全部系数可被 $p^k$ 整除。取 $u_i=p^{a-1+i}$，$0\le i<k$，有
$$
 \ell(0)\equiv
 \sum_{i=0}^{k-1}
  \left(\prod_{0\le j<k,\ j\ne i}\frac{-u_j}{u_i-u_j}\right)
  \frac{D_{a+i,1}}{p^{5(a+i)}b_{p^{a+i}}}
   \pmod{p^{ak+k(k-1)/2}} .
$$
确实，插值多项式就是 $\ell$ 除以 $\prod_i(Y-u_i)$ 的余式。商的系数均含 $p^k$，因为低于 $k$ 次的部分不贡献商，首一整除保持整性。代 $Y=0$ 即得。

## 2　精确赋值

记 $e_p=v_p(14\kappa\,\mathcal H_p)$，允许无穷。由 (17)、(33) 及 $\ell\bmod p$ 的常数性，
$$
 e_p<a+v_p(N)\ \Longrightarrow\
 v_p(D_{a,N})=5a+5v_p(N)+v_p(b_{p^aN})+e_p .
 \tag{35}
$$
例如 $p=5$ 时 $\mathcal H_5\equiv1\bmod5$，两种族都可对一切 $a,N$ 使用 (35)，$e_5=0$。

对 $p=7$，两族都有 $e_7=1$，因为 [式 (9)](../gauss_dual/central.md) 给出 $\mathcal H_7\equiv1/10\bmod7$。第一层整倍截断可能还有更多七因子，以下精确处理。

**定理二。** 对两种族各有唯一 $\omega\in\mathbf Z_7$ 使 $\ell(\omega)=0$。有
$$
 \begin{array}{c|cc}
  &\omega\bmod7&\omega\bmod 7^4\\\hline
  {\rm A}&5&173\\
  {\rm B}&2&968
 \end{array}
$$
对任意 $a,N\ge1$，
$$
 \boxed{v_7(D_{a,N})=5a+5v_7(N)+v_7(b_{7^aN})+
                  1+v_7(7^{a-1}N-\omega).}
 \tag{36}
$$

由 (34) 取 $d=1$，知 $\ell(Y)/7\bmod7$ 至多一次。直接将 $a=1,\ N=1,2$ 代入 (33)，两族的 $\ell(1),\ell(2)\bmod49$ 分别为 $(21,28)$ 和 $(28,0)$。因此
$$
 \ell(Y)/7\equiv
  \begin{cases}
  Y+2&{\rm A},\\
  3Y+1&{\rm B}
  \end{cases}\pmod7 .
$$
模七都是斜率非零的一次多项式。由 Hensel 提升，各有一个根。对任意 $s\ne t$，$(\ell(s)-\ell(t))/(7(s-t))$ 是单位，因为模七就是上式的斜率。取 $t=\omega$ 得唯一性与 (36)。[复算程序](residues.py) 的 `zero7` 只在正整数使用 (33) 计算函数值，给出 [前三次提升的数位](checked.json)。

$\omega$ 不会等于正整数。事实上 $D_{a,N}$ 都非零，这也可从实数估计看出。A 族 $3\le W_n(0)<16$，上界由 $b_j\le16^{-j}$ 和 $\sum_{j\ge0}16^{-j}(120j^2+34j+3)<16$ 得到。B 族 $99/128\le W_n(0)\le1$，因为首两项是 $1,-29/128$，从下标一开始相邻权值比小于四，$|b_{j+1}/b_j|<1/4$，交错项绝对值递减。这些界对所有 $n\ge1$ 成立。
