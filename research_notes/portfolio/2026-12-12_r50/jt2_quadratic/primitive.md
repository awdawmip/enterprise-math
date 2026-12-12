# 原函数的整系数与整张多项式的 Frobenius 公式

对 $a\ge1$ 写 $n=n_a=(p^a-1)/3$，$P_n$、$I_n$ 如[主文](README.md)。本节先在变量 $T$ 上计算，直到最后才取 $T=t$。设 $r=(p-1)/3$，$h=(p-1)/2$。

**定理。** 对全部 $a$，$I_{n_a}\in\mathbf Z_{(p)}[T]$。对 $a\ge2$ 有
$$
 \boxed{\displaystyle I_{n_a}(T)\equiv I_{n_{a-1}}(T^p)
       +\big(I_r(T)-3T^p\big)P_{n_{a-1}}(T^p)^2
           \pmod{p\mathbf Z_{(p)}[T]}.}
 \tag{29}
$$
特别地，右侧的 $T^p$ 项不能由微分检测出来。其系数为
$-2P_{n_{a-1}}(0)^2\bmod p$，非零。事实上对偶数 $n' = n_{a-1}$，
$P_{n'}(0)=(-1)^{n'/2}2^{-n'}\binom{n'}{n'/2}$
为单位，因为 $n'/2$ 的每个有效数位均为 $r/2$，加倍无进位。

## 1　先逐项去掉所有分母

置 $z=1-T^2$，令
$$
 C_{n,k}=\frac{(-n)_k(n+1)_k}{(k!)^2}
   =(-1)^k\binom nk\binom{n+k}k,\qquad
 d_i(z)=\frac{(1/2)_i}{i!}z^i,\qquad
 E_k(z)=\sum_{i=0}^k d_i(z),\qquad E_{-1}=0 .
$$
有两个有理多项式恒等式
$$
 P_n(T)^2=\sum_{k=0}^n C_{n,k}d_k(z),\qquad
 \frac{I_n(T)}T=\sum_{k=0}^n\frac{C_{n,k}}{2k+1} E_k(z).
 \tag{30}
$$
第一式是[平方变量的 Legendre 公式 (14)](matrix.md)中
$\;{}_2F_1(-n/2,(n+1)/2;1;z)$ 的 Clausen 平方。可用经典 Clausen 恒等式
$\;{}_2F_1(A,B;A+B+1/2;z)^2
={}_3F_2(2A,2B,A+B;2A+2B,A+B+1/2;z)$
直接代入。第二式来自
$$
 (2k+1)\int_0^T (1-v^2)^k\,dv
    =T(1-T^2)^k+2k\int_0^T (1-v^2)^{k-1}\,dv .
$$
乘 $(1/2)_k/k!$ 递推即得。

对 $0\le k\le n$，设 $s=v_p(2k+1)$。由于 $2n+1<p^a$，有 $s<a$。$k$ 的最低 $s$ 个 $p$ 进数位全为 $h$。而 $n$ 的全部 $a$ 个数位均为 $r<h$。计算 $n-k$ 时最低 $s$ 位每一位都要向上借位，故由 Kummer 定理，$p^s\mid\binom nk$。所以 (30) 的每一项均已 $p$ 整，允许逐项模 $p$。此处不需把原函数形式地除以特征 $p$ 中的零元。

## 2　低数位不等于 $h$ 的部分

写 $n=p n'+r$，$n'=n_{a-1}$，$k=pK+i$，$0\le i<p$。将 $C_{n,k}$ 在 $k>n$ 时定义为零，允许 $K$ 取遍 $0,\ldots,n'$。由 Lucas 定理
$$
 C_{n,pK+i}\equiv C_{n',K} C_{r,i}\pmod p .
$$
确实 $i>r$ 时第一二项式已为零，$i\le r$ 时 $r+i\le2r<p$，第二二项式的低位无进位。因此对 $i\ne h$，只须取 $i\le r$。另由中央二项式的 Lucas 公式，
$$
 d_{pK+i}(z)\equiv d_K(z^p)d_i(z),\qquad
 E_{pK+i}(z)\equiv D E_{K-1}(z^p)+d_K(z^p)E_i(z),\qquad
 D=\sum_{i<p}d_i(z)\equiv (1-z)^h=T^{p-1}.
 \tag{31}
$$
$i>h$ 时 $d_i(z)\equiv0$，且 $d_{pK+i}(z)$ 也因进位为零。$i\le h$ 时 $(1/2)_i/i!\equiv(-1)^i\binom hi\bmod p$，得到 $D$。

所需常数为
$$
 \sum_{i=0}^r \frac{C_{r,i}}{2i+1}=\frac1{2r+1}\equiv3\pmod p .
$$
等号可用终止的 Pfaff–Saalschütz 恒等式
$\;{}_3F_2(-r,r+1,1/2;1,3/2;1)$，取值为
$(-r)_r(1/2)_r/((1)_r(-r-1/2)_r)$。于是对固定 $K$，低位 $i\ne h$ 的和在 (30) 第二式中贡献
$$
 C_{n',K}\left(3D E_K(z^p)
     +\big(I_r(T)/T-3D\big)d_K(z^p)\right)\pmod p .
 \tag{32}
$$

## 3　低数位为 $h$ 的部分

先从 $C_{n,pK}$ 抽出每个整块中的 $p$ 倍数，恰得
$C_{n,pK}=C_{n',K}\Phi_K$，其中单位部分 $\Phi_K\equiv1\bmod p$。因为每条上参和下参在每个整块均留下各个非零剩余类一次。再乘长度 $h$ 的短块，只在 $-n+pK+r=p(K-n')$ 处出现一个 $p$ 倍数。因此
$$
 C_{n,pK+h}=p(K-n')C_{n',K}\,\Phi_K\,u_K,\qquad
 u_K\equiv
 \frac{(-1)^r(h-1-r)!(h+r)!}{(h!)^2}\equiv-6\pmod p .
$$
这里短块的第二上参没有 $p$ 倍数，因为 $p-1-r>h$。$r$ 偶，Wilson 定理给 $(h-r)!(h+r)!\equiv (h!)^2$，而 $1/(h-r)\equiv-6$。$K=n'$ 时等式右边有零因子，正好对应超出截止点。把 $2k+1=p(2K+1)$ 完整除去后，$C_{n',K}/(2K+1)$ 仍整，所以可以把两单位因子直接约化。

由于 $E_h\equiv D$，由 (31) 得 $E_{pK+h}\equiv D E_K(z^p)$。用
$-6(K-n')=-3(2K+1)+3(2n'+1)$
以及 $3(2n'+1)\equiv1\bmod p$，低位 $h$ 的贡献为
$$
 D E_K(z^p)\left(-3C_{n',K}+\frac{C_{n',K}}{2K+1}\right)\pmod p.
 \tag{33}
$$
(32)、(33) 第一项恰好相消。将余项对 $K$ 求和，由 (30) 及 $z^p\equiv1-T^{2p}\bmod p$，乘回 $T$ 即得 (29)。

## 4　回到两个位置

当 $p\equiv13,19\bmod24$ 时，$t^p\equiv-t$。由[矩阵证明 (16)](matrix.md)，对每个 $a\ge1$，$P_{n_a}(\pm t)\equiv0\bmod p$。故 (29) 给
$$
 I_{n_a}(t)\equiv I_{n_{a-1}}(-t)=-I_{n_{a-1}}(t)\pmod p .
$$
这里用到原函数为奇多项式，得到[主文 (2)](README.md)的 $J_a$ 公式。整张多项式的 (29) 其实适用于所有 $p>3,\ p\equiv1\bmod3$，这最后一步才使用两位置交换及 CM 处的消失。
