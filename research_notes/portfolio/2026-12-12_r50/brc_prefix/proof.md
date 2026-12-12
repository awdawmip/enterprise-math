# 即时平方壳的唯一比例，常数 64 与必要乘子

[本轮约定](https://github.com/awdawmip/enterprise-math/blob/9f62ec47abc2d64e2dbc8511634554f473eac9ba/research_notes/portfolio/2026-12-12_r50/brc_prefix/design.md)测量固定顺序的净成本。这里给出用于解释完整命中、前缀漏失和静态覆盖的整数判据。只考虑一次向上取整的平方壳，不把后续的整条 Fermat 搜索包括进来。

## 1. 一个足够大的半素数只有一条命中比例

给定奇素数 $p<q$，$N=pq$，乘子 $1\le m\le M$。令
$$
 x_m=\lceil\sqrt{mN}\rceil .
$$
若 $x_m^2-mN=z_m^2$ 且可由 $\gcd(x_m-z_m,N)$ 得非平凡因子，称该乘子命中。参见[原平方差后端](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/src/enterprise_math/brc_square_gap_prefilter.py)和[同奇偶乘子对顺序](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/research_notes/BRC_MULTIPLIER_PRIORITY_JUMP_20260906.md)。

**定理 1。** 若
$$
 \boxed{N\ge64M^3},
$$
则所有命中对应同一组互素正整数 $a\ge b$。具体地，若有命中，写
$$
 d=\begin{cases}1&ab\text{ 奇},\\2&ab\text{ 偶},\end{cases}\qquad
 m_0=d^2 ab,\qquad
 \epsilon=d\left(\frac{ap+bq}{2}-\sqrt{abN}\right)>0.
$$
完整的命中集合恰为
$$
 \boxed{\ \{m_0 h^2:h\ge1,\ h\in\mathbb Z,\ m_0h^2\le M,\ h\epsilon<1\}\ .\ } \tag{1}
$$
常数 64 对所有 $M$ 一致地取时不能减小，即使另限 $1<q/p<2$ 也是如此。

**证明上界。** 因 $m<N$，$mN$ 不为平方。若平方壳命中，则
$$
 0<x_m-z_m\le x_m+z_m<2(\sqrt{MN}+1)<N.
$$
两个因子均小于 $N$，而乘积被 $pq$ 整除，故 $p,q$ 必须各在一边。该论证也说明只要壳差为平方，非平凡 gcd 自动成立。于是无序的这两项是 $up,vq$，其中 $uv=m$，$u,v$ 同奇偶。又 $z_m^2<2\sqrt{mN}+1<N$。若 $u<v$，同奇偶给出 $vq-up>2q>2z_m$，矛盾。

取两个不同的命中 $m_1,m_2$，设
$$
 x_i=\frac{u_i p+v_i q}{2},\qquad y_i=\frac{u_i p-v_i q}{2}.
$$
若两比例不同，则 $u_1v_2-u_2v_1$ 是非零偶数。因此
$$
 1\le\frac{|u_1v_2-u_2v_1|}{2}
   =\frac{|y_1x_2-y_2x_1|}{N}.
$$
令 $Y=\sqrt{MN}\ge8M^2$。因为至少一个 $m_i\le M-1$，有
$$
 \frac{|y_1x_2-y_2x_1|}{N}
 <\frac{(2Y+2-Y/(2M))\sqrt{2Y+1}}{N}
 \le\left(1-\frac1{4M}+\frac1Y\right)\sqrt{1+\frac1{2Y}}<1.
$$
第一个不等式用了 $\sqrt{1-1/M}\le1-1/(2M)$，第二个用了 $2\sqrt2\,Y^{3/2}\le N$。最后两因子至多为 $1-1/(8M)$ 与 $1+1/(32M^2)$。矛盾。

把公共比例约成 $a:b$。同奇偶条件等价于 $(u,v)=dh(a,b)$，某个正整数 $h$。即使某个 $h$ 不命中，只要把这对数代入，$\frac12(up+vq)$ 仍是整数，且比 $\sqrt{mN}$ 恰大 $h\epsilon$。因为实际命中排除了 $ap=bq$，所以 $\epsilon>0$。向上取整的充要条件即 $h\epsilon<1$。其无根号版本是
$$
 (dh)^2(ap-bq)^2<4dh(ap+bq)-4. \tag{2}
$$
这就证明了 (1)。

[既有模 8 代表集](https://github.com/awdawmip/enterprise-math/blob/a6ebb6a2e3f2f3355d9c6447066dc6d68cf4e251/research_notes/BRC_MOD8_IRREDUNDANT_MULTIPLIER_THEOREM_20260906.md)只保留奇数和 8 的倍数，把 (1) 与它取交即可。$h=1$ 一定被保留。故同一个半素数在这个规模上即使命中多个乘子，最早的**数值**恰是 $m_0$，其他命中都只是其平方倍数。实际试探排名可以先遇到较大的平方倍数。

### 本轮 48 位输入的独立核验

$M=1000,\ 2^{47}\le N<2^{48}$ 时 $2z_m<66000$，因为 $z_m^2<2\sqrt{mN}+1$。又 $1\le v\le\sqrt m\le31$。本轮 $p>5800000$，故在全部满足
$$
 1\le v\le31,\qquad |up-vq|<66000
$$
的整数对中，约分后至多有一个比例。任意两对的行列式乘 $p$ 后，绝对值小于 $62\cdot66000<p$。每个 $v$ 只须取最接近 $vq/p$ 的整数 $u$。用这个离线办法和 (2) 可独立预言全部 1000 个乘子的命中位。[复核程序](check.py)另用直接整数平方根逐项比对。

本轮结构输入本身就给出这样的比例，因为 $b\le5$ 且 $6\sqrt{ap}<66000$。所以命中必属于生成时指定的比例。这个标签仅供离线解释，在 [`solve`](prefix.py) 的运行入口没有 $p,q,a,b$。

## 2. 64 的锐性

取大整数 $L$，两对同奇偶整数为
$$
 (u_1,v_1)=(L+2,L),\qquad (u_2,v_2)=(L+3,L+1),\qquad M=(L+3)(L+1).
$$
它们的比例不同，行列式为 2，两乘子均在模 8 代表集中。对任意 $0<c<64$，固定 $\sqrt c<t_0<t_1<8$。在 $t_0L^3<p<t_1L^3$ 中寻找素数 $p$，另找素数
$$
 q=\left(1+\frac1L+\frac1{L+1}\right)p+e,\qquad |e|<\eta L,
$$
其中 $\eta>0$ 固定且充分小。第 3 节的短窗引理取 $X=L^3,H=X^{1/3}$，保证这样的素数对存在。此时 $1<q/p<2$，且
$$
 \frac{N}{M^3}=(p/L^3)^2+o(1)>c.
$$
两个差依次为 $p/(L+1)-Le$ 与 $-p/L-(L+1)e$。写 $t=p/L^3$，它们的绝对值除以 $L^2$ 后至多为 $t+\eta+o(1)$。另一方面，
$$
 \frac{4(u_i p+v_i q)-4}{L^4}=8t+o(1).
$$
在紧区间 $[t_0,t_1]$ 上可统一使 $(t+\eta)^2<8t$。故 (2) 对两对数均成立，两个不同的比例都命中。取 $c$ 趋于 64 即得定理 1 的锐性。

## 3. 在素数端点上平均的短窗

为自足起见说明第 2 节和[命中概率文](profiles.md)用到的解析推论。与 [R50 逐类短窗文](https://github.com/awdawmip/enterprise-math/blob/55c3975dc026d7db12276cab03dbe7deeae57db4/research_notes/portfolio/2026-12-12_r50/factor/local.md)相比，这里只需黎曼 $\zeta$ 函数，但窗长降到了 $X^{1/3}$。

**引理。** $X\to\infty,\ H=X^\gamma,\ 1/3\le\gamma\le1/2$。令 $p$ 遍历 $[\alpha X,\beta X]$ 内素数，$0<\alpha<\beta$ 固定，$y_p=r_Xp$，其中 $r_X$ 在正的固定紧区间内。记 $I_p$ 的两端为
$$
 y_p+H f(p/X),\qquad y_p+H g(p/X)
$$
且 $f\le g$ 为固定连续函数。则
$$
 \frac{1}{\#\{p\}}\sum_p
 \left|\frac{\log X}{H}\#\{q\in I_p:q\text{ 素数}\}-
                 (g(p/X)-f(p/X))\right|=o(1).
 \tag{3}
$$
开闭端点任选。特别地，若宽度有正下界，除 $o(1)$ 比例的 $p$ 以外，窗内均有素数。

**证明。** 写 $\mathcal L=\log X$，先用固定紧支光滑函数 $W$。对
$$
 \Psi(y)=\sum_n\Lambda(n)W((n-y)/H)
$$
有某个 $c_0>0$ 使
$$
 \int_{\alpha'X}^{\beta'X}|\Psi(y)-H\textstyle\int W|^2\,dy
 \ll XH^2\exp(-c_0\mathcal L^{1/4}) \tag{4}
$$
对固定正端点成立。下面列出把所引短窗文第 3 节显式公式及其式 (6) 用在本处的参数，避免把平方根窗结论直接外推。

取截断高度 $D_0=X^{7/10}$。在 $\zeta$ 上使用该节的平滑显式公式，每个非平凡零点 $\rho$ 给出
$$
 K_\rho(y)=H\int W(w)(y+Hw)^{\rho-1}\,dw.
$$
高于 $D_0$ 的尾部按二倍高度分段并分部积分 400 次，合计
$$
 \ll HD_0\mathcal L (X/(HD_0))^{400}\ll HX^{-1}.
$$
平凡零点的总项为 $O(H/X)$。对剩余零点分层，同一层若实部上界为 $\sigma_+$、零点数为 $n$，则平方积分除以 $XH^2$ 至多
$$
 O(X^{-2(1-\sigma_+)}n\mathcal L^2).
$$
这是因为用 Cauchy–Schwarz 后，平方展开的两项共享平移 $y+Hw$，积分给出高度差的衰减 $1/(1+|\Im\rho-\Im\rho'|)$，每单位高度的零点数仅 $O(\mathcal L)$。实部低于 $3/5$ 的一层用 $n\ll D_0\mathcal L$，留下 $X^{-1/10}\mathcal L^{O(1)}$。

其余层按宽度 $1/\mathcal L$ 取下端 $\sigma$。用所引短窗文第 1 节的零密度估计在固定模数主特征上的特例，
$$
 n\ll D_0^{2.401(1-\sigma)}\mathcal L^{O(1)}.
$$
这里 $2-0.7\cdot 2.401>0$，且 Vinogradov–Korobov 无零区给出非空层 $1-\sigma\gg \mathcal L^{-3/4}$。故即使再损失固定对数幂也有 (4)。

从连续端点转到素数端点需要一步。$y_p$ 之间有固定正间距。给每个 $y_p$ 取固定小长度的不交区间，$\Psi$ 在各区间上的变化为 $O(\mathcal L)$，直接微分并用 $\Lambda(n)\le\log n$ 即可。用区间平均替换点值，在包含这些区间的大区间上以 (4) 和 Cauchy–Schwarz 控制绝对误差之和。除以 $H\#\{p\}\asymp XH/\mathcal L$ 后得 $o(1)$。每窗的真素数幂次数至少为二的项至多 $O(\mathcal L)$ 个，因为相邻同次幂在这个尺度相距 $\gg\sqrt X$。它们的总权重 $O(\mathcal L^2)$ 也可忽略。素数权重 $\log q=\mathcal L+O(1)$，相对误差一致为 $O(1/\mathcal L)$。

对固定区间的指示函数取光滑上、下包围，积分差任意小，就得到常数 $f,g$ 的 (3)。一般情形把 $[\alpha,\beta]$ 有限等分，在每段内用端点函数的上下确界夹住计数，内区间为空时取零。先令 $X\to\infty$ 再缩小分段长度，由一致连续性即得 (3)。

## 4. 哪些乘子对完整扫描不可少

对 $A>1$，定义
$$
 \mathcal R_M(A)=
 \{d^2ab:d^2ab\le M,\ (a,b)=1,\ 1\le a/b\le A,\
    d=1\text{ 若 }ab\text{ 奇，否则 }d=2\}.
$$
此处集合元素是数 $d^2ab$。考虑同一个**固定**乘子子集，要对每个 $p<q\le Ap$ 的输入保留全扫的命中与否，不要求保留命中排名。没有使用输入自适应删项。

**定理 2。** 对固定 $A,M$ 和全部充分大的半素数，恰需包含 $\mathcal R_M(A)$。在 $M=1000$ 的 48 位输入上，这一结论还对每个整数 $A\ge2$ 精确成立。若不设上界，48 位及充分大尺度都恰需 625 项。

先看一般的充分大尺度。因 $p\gg_A\sqrt N$，而真命中有 $|up-vq|\ll_M N^{1/4}$，对应的有理比例与 $q/p$ 相差 $o(1)$。固定 $M$ 下只有有限种比例，故充分大时都不超过 $A$。(1) 表明只须包括各自的 $m_0$。若不设 $A$，由 $uv\le M$ 本就有 $u/v\le M$。

反过来取任一允许的比例 $a/b$。令 $p\in[X,2X]$，取固定小区间
$$
  \frac{|ap-bq|}{\sqrt{ap}}\in(c_1,c_2),\qquad
  \sqrt{4/d}<c_1<c_2<\sqrt{8/d}.
$$
只取使 $q/p$ 落在允许区域内的一侧，在 $a=b$ 时向上取，在 $a/b=A$ 时向下取。第 3 节取 $H=\sqrt X$ 说明有这样的素数对。由 (2)，$h=1$ 命中而 $h=2$ 不命中，再用唯一比例，得到 $m_0$ 是 $1,\ldots,M$ 中的**唯一**命中。故不可删去。

### 48 位有限证书

若 $2\le A\le1000$ 为整数且 $q\le Ap$，则 $p\ge\sqrt{2^{47}/1000}>66000$。若 $u/v>A$，有 $up-vq\ge p$，与第 1 节的 $66000$ 界矛盾。$A\ge1000$ 时所有可能比例均已包括。

[有限证书程序](minimal.py)对每个 $m_0$ 取使它出现的最小允许比例，构造一个 48 位乘积，比例不超过该最小值，等比 $1:1$ 时另取 $1<q/p<2$。这是整数存在性证书，与计时样本完全分开。程序用试除证明两因子为素数，再不借助 (1) 直接对 1000 项逐项检查，唯一命中恰为所需 $m_0$。因此同一份证书适用于所有整数上界。[固定输出](minimal.txt)给出完整计数及证书行的 SHA-256。

| $A$ | 必要乘子数 | L 的 20 项中有多少 | K 的 98 项中有多少 | B 的 134 项中有多少 |
|---:|---:|---:|---:|---:|
| 2 | 107 | 9 | 25 | 46 |
| 3 | 164 | 14 | 34 | 62 |
| 4 | 198 | 16 | 44 | 75 |
| 5 | 222 | 17 | 48 | 81 |
| 6 | 240 | 18 | 52 | 86 |
| 不限 | 625 | 20 | 98 | 134 |

特别地，任何固定的 98 项都不能完整覆盖所有这个位长的平衡输入 $1<q/p\le2$。若使用更短的前缀，漏失后的回退有实质作用。表中没有按事后得知的比例给实际输入改序，亦未评价因子未知时识别某个区域的成本。
