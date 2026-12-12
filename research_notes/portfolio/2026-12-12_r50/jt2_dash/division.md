# 在基数为一的差分中逐次计入阶乘

沿用[整块插值](block.md)的 $\Phi,B_j$。以下证明[主文式 (1)](README.md)，不假设两个和已知的任何同余。

## 1. 移动一块的余差

令
$$
 F_\sigma(A,X)=\Phi(A,X)\sum_{j=0}^{p-1}B_j(A,X)v_\sigma(pX+j)
                   -\lambda_\sigma v_\sigma(X).
$$
由[式 (9)](block.md) 分块，有精确恒等式
$$
 S_{pM,\sigma}(a)-\lambda_\sigma S_{M,\sigma}(A)
 =\sum_{n=0}^{M-1} C_n(A) F_\sigma(A,n).
\tag{12}
$$

**估计。** 两个 $F_\sigma$ 均属于 $\mathbf Z_p\langle A,X\rangle$。总次数 $t$ 的系数赋值至少
$$
 b_t=\min_{r\ge t+1}\big(r-1-\nu(r!)\big).
\tag{13}
$$
$\sigma=+$ 时各 $B_j$ 的总次数 $t$ 系数被 $p^t$ 整除，因为分母常数均为单位。结合 $\Phi$ 的[系数界 (10)](block.md)，得到更强的 $t-\nu(t!)$。$\sigma=-$ 时 $j\ne h$ 的项也如此。将剩余两项合并，记 $\Psi=\Phi B_h$，利用[半点等式 (11)](block.md)，得到
$$
 \frac{\Psi(A,X)-\Psi(A,-1/2)}{p(2X+1)} .
$$
对次数为 $r$ 的单项式先作差再除 $2X+1$，所得多项式总次数小于 $r$ 且整。贡献到总次数 $t$ 时须有 $r\ge t+1$，除以 $p$ 后的赋值下界为 $r-1-\nu(r!)$。

这里需要留意 $r-\nu(r!)$ 在 $p^2$ 倍数处可能下降。因此在 (13) 中对所有可能的 $r$ 取最小值。对 $t=0,1,2$，$b_t=t$。对 $t\ge3$，
$$
 b_t\ge 3+\nu(t!),\qquad b_t-\nu(t!)\longrightarrow+\infty.
\tag{14}
$$
事实上，对 $r\ge4$ 有 $\nu(r!)+\nu((r-1)!)\le r-4$。$r=4,5,6$ 直接检查。对 $r\ge7$ 使用 $\nu(n!)\le(n-1)/4$ 即可，且所余位数趋于无穷。于是两权都满足 (14) 及前三个次数的界。

## 2. 终止泛函给出低次部分

对 $r\ge0$，置
$$
 \Lambda_r(f)=\sum_{j=0}^{r} C_j(-r) f(-r,j).
$$
由 [Legendre 节点值](../jt2_gamma/interpolation.md)，
$$
 S_{r+1,+}(-r)=(-1)^r,\qquad S_{r+1,-}(-r)=\frac1{2r+1}.
$$
在 (12) 取 $A=-r,\ M=r+1$。此时 $a=-i-pr$，左侧两和分别在 $i+pr$ 和 $r$ 处终止。正号的比为 $(-1)^i$，负号的比为 $(2r+1)/(2i+2pr+1)$。于是
$$
 \Lambda_r(F_\sigma)=0\quad(r\ge0).
\tag{15}
$$
该等式是精确等式，未对节点值中可能出现的 $p$ 分母取模。

引入差分
$$
 \mathcal D f(A,X)=(X+A)(X+1-A) f(A,X+1)-X^2 f(A,X).
$$
它满足
$$
 \sum_{j=0}^{M-1} C_j(A)(\mathcal D f)(A,j)
     =M^2 C_M(A) f(A,M)
\tag{16}
$$
因为相邻项直接消去。特别地，$\Lambda_r(\mathcal D f)=0$。

由第一节，$F_\sigma\bmod p^3$ 有总次数至多二的多项式代表。对这些多项式有
$$
 (-1)^r\left(\Lambda_r(1),\,\Lambda_r(X),\,\Lambda_r(X^2)\right)
 =\big(1,\,r(r+1),\,r^2(r+1)^2/2\big).
$$
可以从
$\sum_{j=0}^r C_j(-r)t^j=\frac1{r!}(\frac d{dt})^r[t^r(1-t)^r]$
在 1 处求一、二阶导数得到。具体地，$X(X-1)$ 的读数是 $r(r-1)(r+1)(r+2)/2$，已去掉符号。

因 $A=-r$，$1,A,A^2,AX,X^2$ 的去符号读数依次为次数 $0,1,2,3,4$ 的多项式且首项系数均为单位。用 $r=0,\ldots,4$ 的 Vandermonde 矩阵即可确定这五项，$p=5$ 仍然成立。故 (15) 在总次数二以内的全部自由度只有
$\mathcal D1=X+A-A^2$。又 $A^2$ 的系数属于 $p^2\mathbf Z_p$，于是存在标量 $k_\sigma\in\mathbf Z_p$ 使
$$
 F_\sigma\equiv p^2 k_\sigma\,\mathcal D1\pmod{p^3}.
\tag{17}
$$

## 3. 收敛的整除

将 $F_\sigma-p^2 k_\sigma\mathcal D1$ 按 $X$ 的幂次消元，系数环为 $\mathbf Q_p\langle A\rangle$。对 $j\ge1$，$\mathcal D X^{j-1}$ 关于 $X$ 的首项是 $jX^j$，其余系数均整。故一个 $X^j$ 的整除最多损失 $\nu(j!)$ 位，其商及常数余项都服从该界。可按 $j$ 归纳，因为除以 $j$ 后剩余各次都小于 $j$。常数项自身不损失精度。

对 $A^s X^j$ 用 $t=s+j$ 计总次数。若 $t\le2$，(17) 保证减去低次部分后的系数被 $p^3$ 整除，$j!$ 是单位。若 $t\ge3$，(14) 保证损失 $\nu(j!)$ 后仍至少有三位，而且该下界随 $t$ 趋于无穷。逐个单项式相加，得收敛分解
$$
 F_\sigma=p^2\mathcal D Q_\sigma+R_\sigma(A),
 \qquad Q_\sigma\in k_\sigma+p\mathbf Z_p\langle A,X\rangle,
 \qquad R_\sigma\in\mathbf Z_p\langle A\rangle.
$$
由 (15)、(16)，$(-1)^r R_\sigma(-r)=0$ 对所有 $r$ 成立，故余项恒零。这里若限制幂级数非零，在足够靠近零的非零点其最低次项占优，与 $-p^n$ 处的值矛盾。

因此在 (12) 代入此分解、用 (16) 求和，再用[整块恒等式 (9)](block.md)，得到
$$
 S_{pM,\sigma}(a)-\lambda_\sigma S_{M,\sigma}(A)
  =p^2 M^2 C_M(A) Q_\sigma(A,M)
  =(pM)^2 C_{pM}(a)\frac{Q_\sigma(A,M)}{\Phi(A,M)} .
$$
取 $L_\sigma=Q_\sigma/\Phi$，即得所需整性与模 $p$ 的常数性。对每个正整数 $M$，$C_{pM}(a)$ 是非零多项式，故可在幂级数整环中消去，$L_\sigma(A,M)$ 唯一。再按每个 $A$ 次数利用 $M=p^n$ 趋零，得整级数唯一。
