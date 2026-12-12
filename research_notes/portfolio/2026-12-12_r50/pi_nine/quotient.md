# 从公共核得到精确差分

取 [终止篇](wz.md) 的 $\mathcal D$ 与 $D_z$，使用 [公共核 (18)–(20)](kernel.md)。本篇证明
$$
 \boxed{ g=128\,\mathcal D(C L_p),\qquad L_p\in\mathscr A
                  \text{ 存在且唯一}.}
 \tag{21}
$$
这里 $128$ 和 $C$ 都是单位。乘 $128$ 是为了消去 [式 (6)](wz.md) 中的常数。

**赋值与总次数。** 若 $u\in\mathscr A$ 模 $p$ 非零，则 $\deg(\mathcal D u\bmod p)=15+\deg(u\bmod p)$。最高齐次项由 $(A_{\rm top}-B_{\rm top})u_{\rm top}$ 给出。代入 $Y=-X$，$A_{\rm top}=0$，$B_{\rm top}=(-X)^5(-X/2)^{10}$，故乘数不为零。去掉共同 $p$ 幂可知在 $\mathscr A[1/p]$ 上
$$
 \nu(\mathcal D u)=\nu(u).
 \tag{22}
$$
因此只需要在 $\mathscr A[1/p]$ 中证明差分原函数的存在。即使 $z\equiv1\bmod p$，两变量的 (22) 依然成立。

## 1　$z-1$ 为单位

先取 $p\notin\{3,5,7,13\}$，此时 $2^{12}-1=3^2\cdot5\cdot7\cdot13$ 与 $p$ 互素。$\mathcal D(Y^j)$ 关于 $Y$ 的次数为 $15+j$，首项系数是 $z-1$。按 $Y$ 降幂，进而连续延拓，整分解为
$$
 g=\mathcal D u+R,\qquad\deg_Y R<15,\quad R\in K .
$$
最后一个条件用 $\mathcal D\mathscr A\subset K$。由 [式 (19)](kernel.md)，$\kappa R=R(0,Y)/P(0,Y)$ 是次数小于九的整多项式。若 $\kappa R\ne0$，在一变量的差分商上看 $T^a\kappa R$。由 [秩任意的一变量商定理二](../pi_power/quotient.md)，因上参数 $1/2$ 七个和 $1/4,3/4$ 在抽出 $p$ 倍数后只作重排，九维商的转移矩阵逆每步至多损失八位，且投影不损精度。于是 $T^a\kappa R$ 的商坐标赋值至多 $\nu(\kappa R)+8a$。但由 [式 (18)、(20)](kernel.md)，
$$
 T^a\kappa R=\kappa\mathcal L^a R\in p^{9a}\mathbf Z_p\langle Y\rangle .
$$
取 $a$ 充分大矛盾。因此 $R(0,Y)=0$。$R/X\in K$ 且仍有 $Y$ 次数小于十五。重复可知 $R=0$，即得 (21)。

## 2　四个奇异素数的降幂

取 $p=3,5,7,13$。因 $z\in1+p\mathbf Z_p$，可令 $u^\circ=z^Y u$，$z^Y=\exp(Y\log_p z)$。对算子上标 $\circ$ 表示用这个乘法共轭。于是
$$
 \mathcal D^\circ u=z^{-1}A(X,Y)u(X,Y+1)-B(X,Y)u(X,Y),\qquad
 \mathcal L^\circ K^\circ\subset p^9 K^\circ,\quad K^\circ=z^Y K .
 \tag{23}
$$
在 $\mathcal L^\circ$ 里短积去掉 $z^i$，$C$ 换成 $C^\circ=z^{(1-p)Y}C$。对 $T^\circ$ 同样去掉基数，记 $\phi^\circ=C^\circ(0,Y)$。$\kappa$ 与乘 $z^Y$ 交换，[式 (19)、(20)](kernel.md) 的取整与交织性均保留。

取 [式 (16)](transfer.md) 的 $\delta$。$z^{\pm Y}$ 的 $Y^j$ 系数赋值至少为 $\delta j$，因为 $v_3(\log_3 z)=2$，其余三素数至少一。于是 $\phi^\circ,C^\circ$ 仍有 $\delta$ 的衰减下界。由 [式 (14)](transfer.md) 和 $F$ 总次数十，
$$
 \nu([Y^j]g^\circ)\ge\delta j-O(1),\qquad
 \nu([Y^j]T^\circ v)\ge\nu(v)+\delta j .
 \tag{24}
$$
后一式对一变量普通限制幂级数 $v$ 成立，因为取 $X=0$ 后九个下参均为一，短积与 $v(pY+i)$ 的次数 $j$ 系数均至少有相应的 $j$ 位增益。

关于 $Y$，$\mathcal D^\circ(Y^j)$ 的次数为 $j+14$，首项系数 $j+9/2$。确切地说，$z^{-1}A$ 的十五条平移量之和为 $7+5X$，$B$ 的为 $5/2+5X$。故在 $\mathbf Q_p\langle X\rangle$ 上，对任一 $Y^n$ 可降幂至 $Y$ 次数小于十四。商与余项的赋值损失至多
$$
 \sum_{0\le j\le n-14}v_p(2j+9)\le n/(p-1)+O(\log(n+2)).
$$
每个可能的首项只需除一次，数出奇数列中每个 $p^a$ 的倍数即得上界。由 $\delta>1/(p-1)$ 和 (24)，逐项降幂后可求和，得
$$
 g^\circ=\mathcal D^\circ u+R,\qquad
 \deg_Y R<14,\quad u,R\in\mathscr A[1/p],\quad R\in K^\circ[1/p].
 \tag{25}
$$
这里 $\kappa R$ 是次数小于八的多项式。下面证明相应的八维商足以消去 $R$。

## 3　八维商与矩阵

取一变量 $D_1$，即 [式 (6)](wz.md) 中令 $z=1$。$D_1(Y^j)$ 次数 $j+8$，首项系数仍是 $j+9/2$。对 $Y^n$ 降幂至次数小于八的投影记 $\pi$，其损失上界为
$$
 \beta_n=\sum_{0\le j\le n-8}v_p(2j+9),\qquad
 \beta_n\le\frac{2n-7}{2(p-1)}+\frac12\lfloor\log_p(2n-7)\rfloor
       \quad(n\ge8).
 \tag{26}
$$
从九至 $2n-7$ 的奇数中数 $p^a$ 倍数，每个 $a$ 至多有 $(2n-7)/(2p^a)+1/2$ 项。$n<8$ 时 $\beta_n=0$。

满足 $\nu([Y^n]v)\ge\delta n-O(1)$ 的一变量级数可取此投影，分解为 $v=D_1 u_0+\pi(v)$，其中 $u_0\in\mathbf Q_p\langle Y\rangle$。若 $w_1$ 本身满足同一衰减界，先截断后取极限，得到 $\pi(D_1w_1)=0$，因为 $Y^n$ 经 $D_1$ 再投影最多损失 $\beta_{n+8}$。分块内的相邻项相消给出
$$
 T^\circ D_1 u_0=p^9D_1(\phi^\circ(Y)u_0(pY)).
$$
下端用 $(pY)^9$，上端用 [式 (12)](transfer.md) 去基数后的单位积比，和 [一变量商 (20)](../pi_power/quotient.md) 同一计算。括号内满足上述衰减界，即使 $u_0$ 仅为普通限制幂级数。故 $\pi(T^\circ v)=M\pi(v)$，其中 $M$ 的第 $k$ 列是 $\pi(T^\circ H_k)$ 在 $H_j=Y^{\underline j}$，$0\le j<8$ 中的坐标。

**有限代数结果。** $M$ 是整矩阵。设
$$
 \det(tI-M)=\sum_{i=0}^8 a_i t^{8-i}.
$$
下表给出 $\min(v_p(a_i),36)$，包括 $a_0=1$。

| $p$ | $i=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 2 | 3 | 36 | 11 | 18 | 24 | 32 |
| 5 | 0 | 0 | 1 | 3 | 36 | 11 | 17 | 24 | 32 |
| 7 | 0 | 1 | 1 | 4 | 8 | 12 | 17 | 25 | 32 |
| 13 | 0 | 0 | 1 | 3 | 36 | 11 | 17 | 24 | 32 |

下面说明 [quotients.py](quotients.py) 的截断足够。取 $d=400$ 对 $p=3$，其余取 $d=160$。对 $n<d$ 程序核 $\beta_n\le\delta n$。对 $n\ge d$，
$$
 \delta n-\beta_n\ge36 .
$$
当 $p=3$ 时在 (26) 用 $\log_3(2n-7)\le n/50$，其余用 $\log_p(2n-7)\le n/32$。两式在各自的 $d$ 处成立，之后右侧增长更快。

对 $0\le s<d$ 有精确值
$$
 (T^\circ H_k)(s)=\sum_{i=0}^{p-1}\frac{c_{ps+i}}{c_s}H_k(ps+i),
 \qquad c_s=2^{-20s}\binom{2s}s^8\binom{4s}{2s}.
$$
取这 $d$ 点的插值多项式再投影。对 $n\ge d$，$Y^n$ 的插值多项式是除以首一多项式 $H_d$ 的余式，系数整。因此其投影和原项投影均最多损失 $\beta_n$，乘上 (24) 中的系数后误差至少有三十六位。这也证明投影所得矩阵整。

程序使用 Newton 系数 $\Delta^n(T^\circ H_k)(0)/n!$。取样模数为 $p^{36+\beta_{d-1}+v_p((d-1)!)}$，除以 $n!$ 后仍至少保留 $36+\beta_{d-1}$ 位。用 $H_j(Y+1)=H_j(Y)+jH_{j-1}(Y)$ 和 $Y H_j=H_{j+1}+jH_j$ 计算 $2048D_1 H_j$，其中首项系数 $1024(2j+9)$。递推计算 $p^{\beta_n}\pi(H_n)$ 时，已知项乘 $p^{\beta_{n-1}-\beta_i}$，只除首项系数的单位部分。Newton 系数本身可被 $p^{\beta_n}$ 整除，程序逐项断言后配对，得到模 $p^{36}$ 的矩阵和特征多项式，见 [checked.json](checked.json) 的 `singular`。表中 $36$ 只作下界。

## 4　排除低次余项

由表知 $v_p(a_8)=32$ 且 $v_p(a_i/a_8)\ge-8(8-i)$。Cayley–Hamilton 给出
$$
 M^{-j}=-\sum_{i=0}^7 (a_i/a_8)M^{-(j-8+i)}\qquad(j\ge8).
$$
从前八项归纳，$\nu(M^{-j})\ge-8j-O(1)$。这一步用迭代的增长界，避免要求每次求逆都只损失八位。

对 (25) 的 $R$，先乘固定 $p$ 幂使之在 $K^\circ$ 内，记此整倍为 $R_1$。$v=\kappa R_1$ 本身次数小于八。由 (23)、(24)，
$$
 \nu([Y^n]\,(T^\circ)^j v)\ge9(j-1)+\delta n,\qquad j\ge1 .
$$
取投影再作用 $M^{-j}$，得到 $\nu(v)\ge9(j-1)-8j-O(1)$，故 $v=0$。再用 $X$ 整除后仍属于 $K^\circ[1/p]$ 的性质，反复可知 $R=0$。于是 (25) 去共轭得到 $\mathcal D$ 的原函数，由 (22) 为整，(21) 对四个奇异素数也成立。
