# 可变截点下的全变差与遗漏项

设定见[正文](README.md)。以下 $X$ 充分大，$u_0\le u\le L$ 为整数，$z=X^{1/u}$。真实分布是原始核上各个窗口素数的标记，独立分布取[前篇式 (8)](../core98_normal/labels.md)的局部概率
$$
 \pi_{p,\mathcal A}=\pi_{p,\mathcal B}=2/(p+1),\qquad
 \pi_{p,\mathcal C}=4\mathbf1_{p\equiv1\bmod 8}/(p+1),\qquad
 \pi_{p,\mathcal F}=4\mathbf1_{p\equiv7\bmod 8}/(p+1).
$$
总非空概率 $\pi_p\le8/(p+1)<1/2$。标记均取在 $(17,z]$，未标记者为空。以下证明
$$
 d_{\rm TV}(\text{真实},\text{独立})\ll e^{-cu},
 \qquad
 \Pr_X(T>40u)\ll e^{-cu}.                                        \tag{5}
$$
这里的全变差比较允许记录每个素数本身。下一步替换二次剩余位时将缩减大素数的记录。

## 1　小乘积图样

对某组精确标记图样，设其非空素数集合为 $S$，乘积 $d$，标记 $\ell_p$。置 $w=\prod_{p\in S}\pi_{p,\ell_p}$。先取 $d\le X^{1/32}$。对任意与 $d$ 互素、仅由其余窗口素数组成的平方自由 $m$，同时要求 $S$ 命中指定标记和 $p\mid m$ 全部非空，其真实概率为
$$
      w\prod_{p\mid m}\pi_p + O\big((dm)^2\log X/X\big).           \tag{6}
$$
这是[前篇式 (9)](../core98_normal/labels.md)同一个余类计数。对 $m$ 的每个素因子直接合并允许的射影方向，模 $dm$ 的剩余类对总数至多 $(dm)^2$，同一 Möbius 反演适用，无须将单一标记的余项按图样数重复相加。

对 $S$ 以外的素数，须精确排除其余任何非空标记。按[分段容斥](../core98_sha/sieve.md)取
$$
     \mathcal B_j=(z^{2^{-j-1}},z^{2^{-j}}]\cap(\mathcal I\setminus S),
 \qquad k_j=2\lfloor u/512\rfloor+2j,\qquad j\ge0.
$$
只用非空段。若第 $j$ 段恰有 $\nu_j$ 个非空标记，写
$$
 I_j=\mathbf1_{\nu_j=0},\quad
 U_j=\sum_{a=0}^{k_j}(-1)^a\binom{\nu_j}a,\qquad
 T_j=\binom{\nu_j}{k_j+1}.
$$
逐段有 $0\le I_j\le U_j,\ U_j-I_j\le T_j$，因此
$$
 \prod U_j-\sum_j T_j\prod_{i\ne j}U_i
       \le\prod I_j\le\prod U_j.                                 \tag{7}
$$

展开后每个 $m$ 的系数绝对值至多一。达到 $k_j+1$ 的段若存在则唯一，确定来自哪个减项。取充分大的绝对常数 $u_0$，
$$
 m\le z^{\sum_{j\ge0}2^{-j}(k_j+1)}=z^{4\lfloor u/512\rfloor+6}\le X^{1/64}.
$$

## 2　主项与总误差

在 (6) 的主项上用独立模型。由 $\lfloor v\rfloor!$ 中各素数的重数至少为 $\lfloor v/p\rfloor$，得 $\sum_{p\le v}(\log p)/p\le2\log v$，从而 $\sum_{\sqrt v<p\le v}1/p\le4$。故任一段上 $\sum\pi_p\le32$，
$$
 \mathbf E U_j\ge\mathbf E I_j\ge e^{-64},\qquad
 \mathbf E T_j\le\frac{32^{k_j+1}}{(k_j+1)!},\qquad
 \sum_j\frac{\mathbf E T_j}{\mathbf E U_j}\ll e^{-cu}.
$$
末式用阶乘下界 $(m/e)^m$，首个截点随 $u$ 线性增大，其后每次增二。由段间独立，(7) 下界的期望至少是上界期望的 $1-O(e^{-cu})$ 倍。真空事件夹在两者之间。所以 (6) 代入 (7) 两端所得主项均为
$$
 w\prod_{p\in\mathcal I\setminus S}(1-\pi_p)\big(1+O(e^{-cu})\big).
$$

把所有 $d\le X^{1/32}$ 的图样求和，独立图样的概率和至多一。两端用 (6) 的总误差也可绝对求和，因 $4^{\omega(d)}\le d^2$，
$$
 \ll\frac{\log X}X
   \sum_{d\le X^{1/32}}4^{\omega(d)}d^2
   \sum_{m\le X^{1/64}}m^2
 \ll X^{-1+5/32+3/64}\log X\ll e^{-cu}.
$$
独立模型下设 $\Delta$ 是所有非空素数的乘积。用 $e^x-1\le(e-1)x$ 对 $0\le x\le1$ 得
$$
 \mathbf E\Delta^{1/\log z}
 \le \exp\left(\frac{8(e-1)}{\log z}
                    \sum_{p\le z}\frac{\log p}p\right)\le e^{16(e-1)}.
$$
于是 $\Pr(\Delta>X^{1/32})\ll e^{-u/32}$。由小乘积上逐图样的绝对差之和，真实模型的大乘积总质量也至多 $O(e^{-cu})$。这就得到 (5) 的全变差断言。

## 3　大因子和二次整除

对任意奇平方自由 $d$ 有
$$
 \Pr_X(d\mid PQD)\ll 8^{\omega(d)}/d\quad(d\le X),\qquad
 \Pr_X(d^2\mid PQ)\ll 4^{\omega(d)}/d^2\quad(d^2\le X).               \tag{8}
$$
前者每个素数至多八条射影方向，模 $d$ 的剩余类对至多 $8^{\omega(d)}d$。后者要求每个 $p\mid d$ 处 $s$ 为单位，$r/s$ 为两个判别式为 8 的二次式之一的根，至多四个单根，各自唯一提升至模 $p^2$。故模 $d^2$ 剩余类对至多 $4^{\omega(d)}d^2$。模 $b_0\le X$ 每类至多 $(X/b_0+1)^2$ 个点，除以 $\gg X^2$ 的样本数即得。

取充分大的 $X$，有 $PQD\le X^9$。至多六个奇素数不超过 17，至多 $9u$ 个素因子大于 $z$。若计所有满足 $p^2\mid PQ$ 的奇素数，则其中大于 $X^{1/(4u)}$ 的至多 $18u$ 个。若其余达到 $u$ 个，取出 $u$ 个相乘，其积 $d\le X^{1/4}$。由 (8) 此事件概率至多
$$
        O\left(\frac1{u!}\left(\sum_{p>2}4/p^2\right)^u\right)
                    \ll e^{-cu}.
$$
所以除去同阶概率，$T\le6+9u+18u+u\le40u$，证毕。

## 4　任意大偏差

对任意整数 $u\ge L$，仍取 $X$ 充分大。大于 $X^{1/(256u)}$ 的不同素因子至多 $2304u$ 个。若 $\omega(PQD)>2400u$，则有 $64u$ 个不同的奇素因子不超过这一门槛，乘积 $d\le X^{1/4}$。用 (8) 第一式和[素数倒数和](../core98_normal/labels.md)得
$$
 \Pr_X\{\omega(PQD)>2400u\}
 \ll\frac1{(64u)!}\left(\sum_{2<p\le X}\frac8p\right)^{64u}
 \le\left(\frac{9e L}{64u}\right)^{64u}\ll e^{-cu}.                 \tag{9}
$$
此处可直接调整隐常数。这一估计不需比较符号分布。
