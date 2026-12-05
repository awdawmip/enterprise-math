# 增长模数 225 的幂上，自然 Fermat 两层的完整 QR 迹有常数阶重叠

设整数 $k\ge157$，$X=2^k$，$e=\lfloor\log X/(20\log225)\rfloor$，$M=225^e$。取所有满足 $p<q\le2p$、$N=pq\in[1.5X^2,1.53X^2]$ 的不同奇素数对。令 $c=\lceil\sqrt N\rceil$、$T=(p+q)/2-c$。近层取 $T=0$，远层取 $T\ge X/(32\cdot12800^2)$。每层对合格整数均匀抽样。一次公开观测为
$$
f_N(t)={\bf1}\{(c+t)^2-N\text{ 是模 }M\text{ 的平方剩余，包括零}\},\quad 0\le t<M.
$$
记两层迹分布为 $\mu_i$，重叠量为 $O_k=\sum_\tau\min(\mu_0(\tau),\mu_1(\tau))$。

**定理。** 对上述每一个 $k$，
$$
\frac1{362797056000000000000000000000}
\ \le O_k\le\ 1-\frac1{679477248000000}.
$$
因此正式序列的重叠量为 $\Theta(1)$，等先验、仅观测完整迹时的最优分类错误率为 $O_k/2$。前轮下界 $10^{-13}/(M\varphi(2M))$ 仍可逐点取最大。结论描述指定观测和两个自然层，不涉及获得完整 $N$ 的分类器或计算分解复杂度。[本单元登记](https://github.com/awdawmip/enterprise-math/blob/6cc135d93573ce96debd5680ddb02f964ff3ebec/research_controls/mother_problem_allocation_map.json) · [候选试证](https://github.com/awdawmip/enterprise-math/blob/6cc135d93573ce96debd5680ddb02f964ff3ebec/research_notes/portfolio/2026-12-05_r45/factor/constant_overlap_candidate.md)

## 两个指定稠密余类对每个公开原点都供应远点

记 $Q=2M$、$\phi=\varphi(Q)=8M/15$、$L=\log X$、$S=X^{3/2}/L^2$。区间 $I=(49X/40,123X/100]$ 含 $P\ge X/(500L)$ 个素数。分成 64 个等宽箱，箱宽 $Y=X/12800$，任一箱中任一简化类至多含 $U=X/(5440\phi L)$ 个素数。这两界分别来自 Dusart 的显式切比雪夫函数界和 Montgomery–Vaughan 的区间 Brun–Titchmarsh 不等式。下文用同一区间筛界 $2y/[\varphi(d)\log(y/d)]$，条件 $y>d$。正式序列 $e\ge1$、$M\le X^{1/20}$，所以 $\log(Y/Q)\ge0.85 L$。称类 $a\bmod Q$ 稠密，若其全段素数数目 $D_a\ge P/(2\phi)$。稠密类共有至少 $P/2$ 个素数，每类至多 $64U=X/(85\phi L)$，故至少有 $\phi/12$ 个稠密类。任一稠密类均满足 $D_a\ge X/(1000\phi L)$。模 $Q$ 的简化类与模 $M$ 的简化类一一对应。[R45 的带阈值素数计数](https://github.com/awdawmip/enterprise-math/blob/6cc135d93573ce96debd5680ddb02f964ff3ebec/research_notes/portfolio/2026-12-05_r45/factor/overlap.md) · [Dusart，定理 5.2](https://arxiv.org/pdf/1002.0442#page=4) · [Montgomery–Vaughan，定理 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)

固定一个无序稠密类对 $\{a,b\}$，允许相等，预先排序。取 $a$ 中最密的箱，在 $b$ 中去掉此箱和两个邻箱，剩余至少 $D_b-3U\ge D_b/3$ 个素数，取剩余最密箱。两箱的素数数目之积为 $B\ge D_a D_b/(64\cdot192)$，箱之间的素数差至少为 $Y$。每个乘积均在规定的大小区间，并满足 $q\le 2p$。两因子排序后，由
$$
T\ge \frac{(q-p)^2}{2(\sqrt p+\sqrt q)^2}-1
\ge \frac{X}{8\cdot1.23\cdot12800^2}-1\ge\frac{X}{32\cdot12800^2}
$$
可知各对均属远层。每对箱分开，即使 $a=b$，也只计每个无序素数对一次。

对任意 $v\bmod M$，这些素数对中至少 $B/(4M)$ 个的 $c\equiv v\pmod M$。核对此推广时，前轮式 (1) 的稀疏二重和只在第二个箱的两素数差中使用同属一个类 $b\bmod Q$，第一个箱的权只通过规模和整数平方和上界出现。其余类可独立取 $a$。把帽函数的中心移至 $(v-1/2)/M$，傅里叶系数的绝对值不变，正支集恰给出 $c\equiv v$ 的开区间。非平凡素数乘积均非平方。式 (2) 于是给出
$$
\frac{15B}{32M}-100\sqrt{BX}\bigl(1+\sqrt{(1+L)/M}\bigr).
$$
前文的 $B$ 下界与前轮同量同常数。因 $2^{4k/5}>2^{54}k^2(k+2)$，即有 $\sqrt B>512 M\sqrt X(1+\sqrt{(1+L)/M})$，上式至少为 $B/(4M)$。所需指数不等式在 $k=157$ 成立，之后左边增长率较快。[R45 二重和式 (1)、(2)](https://github.com/awdawmip/enterprise-math/blob/6cc135d93573ce96debd5680ddb02f964ff3ebec/research_notes/portfolio/2026-12-05_r45/factor/README.md) · [常数及阈值细算](https://github.com/awdawmip/enterprise-math/blob/6cc135d93573ce96debd5680ddb02f964ff3ebec/research_notes/portfolio/2026-12-05_r45/factor/overlap.md)

令 $Z_0,Z_1$ 为近、远全体的大小。全部合规素数均小于 $2X$，由区间筛界 $\pi(2X)\le4X/L$。当 $T=0$，有 $(q-p)^2<2(\sqrt p+\sqrt q)^2\le16X$，再对 $p<q\le p+4\sqrt X$ 计数。因此
$$
Z_0\le64 S,\qquad Z_1\le16X^2/L^2.
$$
用细观测 $(u,v)=(N\bmod M,c\bmod M)$ 表示完整迹之前的信息，记其两层质量为 $m_i(u,v)$。无序稠密类对由唯一分解产生互不相交的整数。设 $t_u$ 为乘积为 $u\bmod M$ 的无序稠密类对数，每个指定的 $v$ 都有
$$
m_1(u,v)\ge \frac{t_u}{786432\cdot10^6 M\phi^2}.
$$
特别地称 $t_u\ge\phi/20000$ 为充足，此时 $m_1(u,v)\ge c_f/\phi^2$，其中 $c_f=8/(15\cdot20000\cdot786432\cdot10^6)=1/29491200000000000$。

## 足够多的近点具有受控的同余多重性

把 $I$ 内的整数从左到右按每箱至多 $\lfloor\sqrt X\rfloor$ 个分箱。箱数 $J\le\sqrt X/100$，因为至多 $X/200+1$ 个整数、箱长至少 $0.99\sqrt X$，且 $k\ge157$。稠密类全体在各箱内有 $n_j$ 个素数，合计 $H\ge X/(1000L)\ge 2J$。所以
$$
\sum_j {n_j\choose2}\ge \tfrac12(H^2/J-H)\ge H^2/(4J)\ge S/40000.
$$
选这些无序素数对。它们的差小于 $\sqrt X$，故均值等于 $c$，因而 $T=0$ 且 $v=(a+b)/2\bmod M$。

每个指定无序类对在所选近点中贡献至多 $S/(8\phi^2)$。较小因子在 $I$ 内的指定类至多有 $X/(85\phi L)$ 种。较大因子位于长 $\sqrt X$ 的短窗且同属另一个指定类，筛界给出至多 $2\sqrt X/(0.44\phi L)$ 种，因为 $\log(\sqrt X/Q)\ge0.45L-\log2\ge0.44L$。计入两种次序后用 $4/(85\cdot0.44)<1/8$。

先除去 $t_u<\phi/20000$ 的近点。这些 $u$ 至多 $\phi$ 个，故总共损失至多 $S/160000$。再取 $J_3=10,J_5=7$，对每个 $\ell=3,5$，当 $e\ge J_\ell$ 时去掉 $\ell^{J_\ell}\mid p-q$ 的近点。当 $e<J_\ell$ 时保留该素数的所有近点。前一种情况下 $\ell^{J_\ell}\mid M$，简化类到模 $\ell^{J_\ell}$ 简化类的约化满射等纤维。因此满足该整除关系的有序单位类对恰有 $\phi^2/\varphi(\ell^{J_\ell})$ 个，这也界住无序类对数。第二次去除合计损失至多
$$
\frac{S}{8}\left(\frac1{2\cdot3^9}+\frac1{4\cdot5^6}\right)<\frac S{160000}.
$$
剩余近点至少 $S/80000$。令 $g(u,v)$ 为每格的剩余整数个数。

有剩余近点的格满足
$$
(a-b)^2\equiv4(v^2-u)\pmod M .
$$
在 $\ell^{2e}$ 上，右端为零时有 $\ell^e$ 个根。若有根且右端赋值 $2s<2e$，写根为 $\ell^s w$，单位方程在模 $\ell^{2e-2s}$ 下至多有两个根，再提升有至多 $2\ell^s$ 种。特别是对 $\ell\ge3$，任何右端的根数均至多 $\ell^e$。若 $e<J_\ell$，该界至多为 $\ell^{J_\ell-1}$。若 $e\ge J_\ell$，一个保留的近点已保证 $s<J_\ell$，故该格的根数至多 $2\ell^{J_\ell-1}$。由中国剩余定理，根数的乘积至多
$$
E=4\cdot3^9\cdot5^6=1230187500.
$$
给定和 $2v$ 与差，由 2 可逆可恢复有序 $a,b$。因此这个根数界也约束无序余类对数，并给出 $g(u,v)\le ES/(8\phi^2)$。上述分情形令同一常数从首次非平凡尺度 $k=157$ 即可用。

## 对全分母及实际迹求和

逐格有 $m_0\ge g/(64S)$。若 $g>0$，则 $u$ 充足，$m_1\ge c_f/\phi^2\ge 8c_fg/(ES)$。所以
$$
\sum_{u,v}\min(m_0,m_1)\ge\frac1{80000}\min\left(\frac1{64},\frac{8c_f}{E}\right)
=\frac1{362797056000000000000000000000}.
$$
一个完整迹可合并多个细格，因 $\min(\sum a_i,\sum b_i)\ge\sum\min(a_i,b_i)$，重叠只能增加。

另一个方向用原点标记。在近层，$c^2-N=((q-p)/2)^2$，故 $f_N(0)=1$。对每个稠密类对有 $u=ab\not\equiv0\pmod3$。若 $u=1\bmod3$ 取 $v=0\bmod3$，若 $u=2\bmod3$ 取 $v=1\bmod3$，都使 $v^2-u=2\bmod3$。因为 $3\mid M$，每对类至少有 $M/3$ 个互异原点给 $f_N(0)=0$。无序稠密类对至少有 $\phi^2/288$ 个。对这些互不相交的见证用上面的逐类对远层归一质量得
$$
\Pr_1[f_N(0)=0]\ge\frac1{864\cdot786432\cdot10^6}.
$$
这给出所述上界。等先验最优错误概率公式由对每条迹选择后验较大的层逐项求和得到。

## 有限校准与后继

[公开端](public_trace.py) 只接收 $N,M$。对预选的 $k=9,10,12$ 和固定 $M=225$，先为整个大小区间的所有奇数计算迹，再与独立产生的层标签相接。校验器以素数对枚举与独立区段最小因子筛两次计算全部自然层，以从零起逐次检查平方的 Fermat 搜索核验首次偏移，另逐位重算每个合格整数的完整迹。每层总质量精确为 1。每个小输入的正式增长模数均为 1，另有同输入的 $M=1$ 精确行；固定 225 的结果是校准数据。两个模数均使用同一分层阈值。这三档中阈值小于 1，因此远层恰为全部 $T\ge1$。[全部计数、精确重叠及原点标记比较](calibration.csv)

在本目录运行以下两条标准库命令。第一条复算精确常数、门槛归纳比和局部平方根公式。第二条重算校准表并逐字比对。

```sh
python3 -B verify.py
python3 -B calibrate.py
```

后继可比较完整迹相对于原点一位的额外区分力。设 $B_k=\Pr_1[f_N(0)=1]$，则 $B_k$ 恰是只观测原点时两层的重叠。对同一增长序列和自然全分母研究 $B_k-O_k$，先证明充分大 $k$ 上是否具有统一正下界、是否沿子列趋零，或给出更紧可认证的边界。固定小模的表已给出该差的精确基线，能够核验计算规则。本定理确定 $O_k$ 的阶，尚未确定 $B_k-O_k$ 的渐近行为或两层的极限分布。
