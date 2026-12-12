# 精确恢复平方自由行

采用[全行证明](poisson.md)的两种输入，第二种收窄到 $B\le A\le B^{2-\delta}$。这里对平方因子作完整反演，使低频常数在每一素元上都有确定的局部因子。

## 1. 大平方因子的原变量尾

固定任意小的 $\theta>0$。要证明
$$
     \sum_{\substack{a:\ \exists\,d^2\mid a,\ \mu^2(d)=1\\Nd>B^\theta}}
             W_A(a)|F(b)(a)|^2
      \ll R B^{-\sigma}D'                                                 \tag{8}
$$
对某个 $\sigma>0$ 成立。这里每个有此性质的 $a$ 只计一次。再乘除数函数仍可保留较小的固定幂节省。

写 $a=pq^2j^3$，$p,q$ 互素平方自由，$j$ 任意主生成元。二进长度记作 $P,Q,J$，则 $PQ^2J^3\asymp A$。必有 $d\mid qj$，故 $QJ\gg B^\theta$。因 $Nj\ll A^{1/3}<B$，$j$ 在全部输入列上无影响。除去 $j$ 的个数，对 $F$ 取共轭，剩下[全行证明式 (5)](poisson.md)的矩，内系数为 $\overline b_\pi\overline{G(\pi)}$。这里不对含 Gauss 相位的矩套用普通角度矩结论。

取极限指数 $x=\lim\log_B P,\ z=\lim\log_B Q,\ a_0=\lim\log_B A$，有 $1\le a_0\le2-\delta$。以下各项都已乘 $j$ 个数 $O((A/(PQ^2))^{1/3})$，并除以 $R D'$。每项还可带任意小幂。

- $x>z$，固定 $q$ 用三次大筛，得
$$
 \left(\frac{P^2Q}{AB^2}\right)^{1/3},
 \quad \left(\frac{BQ}{AP}\right)^{1/3},
 \quad \left(\frac{PQ}A\right)^{1/3}.
$$
首项用 $P^2Q\ll A^2$，第二项用 $A\ge B$，第三项用 $PQ/A\ll1/(QJ^3)$，均省固定幂。
- $z>x$，固定 $p$ 用三次大筛，得同一首项，另两项为 $(BP^2/(AQ^2))^{1/3}$ 和 $(P^2/A)^{1/3}$。因 $P\ll A^{1/3}$，均省固定幂。
- $x=z$ 时，若 $a_0>1$，用第一组估计即可。若 $a_0=1$ 且 $x>0$，普通大筛给相对指数 $-x,3x-1$。唯一可能的 $x=1/3$ 已由[混合导子矩](../cubic_prime/mixed.md)排除。

余下 $a_0=1,\ x=z=0$ 只会在允许角度权 $\Gamma$ 的情形发生。由[前稿相位正交式 (10)](../cubic_prime/phase.md)施于 $\Gamma_\pi\overline{\chi_\pi(pq^2)}$，每行 $\ll B^{1-\sigma_0}$，$\sigma_0>0$ 固定。附加扭转只需范数 $B^{o(1)}$。行数 $B^{o(1)}$，$j$ 个数至多 $B^{1/3+o(1)}$，相对 $RB$ 仍有固定幂节省。若全体二进层不存在一致节省，可取节省趋零的反例并按上述长度指数过子列，逐项矛盾。故可预留小幂吸收除数和分层损失，证得 (8)。该证明确切使用了 $QJ\gg B^\theta$，单把每个平方因子固定后分别取绝对上界容易在大 $J$ 处丢失节省。

## 2. 小平方因子与立方类重排

由 (8)，
$$
 \|F(b)\|_*^2=
 \sum_{\substack{Nd\le B^\theta\\\mu^2(d)=1}}
    \mu(d)\sum_x W_{A/(Nd)^2}(x)|F(b^{(d)})(x)|^2
      +O(R B^{-\sigma}D'),\qquad b^{(d)}_\pi=b_\pi\chi_\pi(d).                \tag{9}
$$
确实 $\overline{\chi_\pi(d^2)}=\chi_\pi(d)$。先对任意输入将全行定理中的 $\delta$ 取为当前 $\delta/2$。角度权情形先为附加的 $\chi_\pi(d)$ 预留小导子范围，取得全行定理的 $\epsilon_0$。再取 $\theta$ 足够小，使 $A/(Nd)^2$ 仍在对应范围内。全行误差带有 $(Nd)^{-4/3}$，对 $d$ 绝对可和。

令 $\alpha$ 为全行定理允许的一个截断指数。选 $0<\theta<h$ 且 $h+2\theta<\alpha$，需要时再缩小 $\theta$。对 $v=\eta t$，记 $[dv]$ 为保持 $\eta$ 不变，把 $dt$ 每个素指数取模 3 后的代表。对小范围内的 $v,d$，
$$
               \langle b^{(d)},b_v\rangle=\langle b,b_{[dv]}\rangle ,
$$
因为所去掉的立方因子范数的立方根小于 $B$。

若 $N[dv]> B^h$，则 $Nv>B^{h-\theta}$。由[全行式 (7)](poisson.md)，丢弃这些项的代价 $\ll R B^{-(h-\theta)/3}D(b)/\log B$，已对 $d$ 求和。对每个剩下的 $u$，映射 $v\mapsto[dv]$ 的唯一原像为 $v=[d^2u]$，其范数 $\le B^{h+2\theta}$，仍处在原截断内。故 $u$ 对应的权是
$$
       \sum_{Nd\le B^\theta}\mu(d)(Nd)^{-4/3}
                                    \big(N[d^2u]\big)^{-1/3}.
$$
补为全部 $d$ 后，每个权误差 $\ll B^{-\theta/3}$，再由全行式 (7) 求和。补尾只作用于已经分开的数值权，不再需要对大 $d$ 作剩余符号替换。

设 $\rho\nmid3$，$l=N\rho$，$m=0,1,2$ 为其在 $u$ 的指数。绝对收敛 Euler 积的局部因子是
$$
 \begin{aligned}
   l^{-m/3}-l^{-4/3-((m+2)\bmod3)/3}
   &=
   \begin{cases}
     1-l^{-2},&m=0,\\
     l^{-m/3}(1-l^{-1}),&m=1,2 .
   \end{cases}
 \end{aligned}
$$
$\eta$ 的权不变。提取 $\mathcal D$ 后，每个非零指数多出 $(1+1/l)^{-1}$，恰好得到正文的 $d_*(u)$。由此证明任意输入在 (I) 上、角度权在较宽区间上的平方自由式 (1)。
