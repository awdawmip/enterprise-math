# 增长模数下、首次 Fermat 偏移不同的完整同迹

**定理。** 取 $X=2^k$ 和 $M_k=225^{\lfloor\log X/(20\log225)\rfloor}$。对每个 $k\ge157$（从首个 $M_k>1$ 的尺度起），存在两份半素数 $N_0,N_1\in[1.5X^2,1.53X^2]$，都是 $2k+1$ 比特，均为不同奇素数 $p<q\le2p$ 之积。它们在模 $M_k$ 下的完整平方剩余标记逐位相同，而首次 Fermat 偏移满足
$$
T(N_0)=0,\qquad T(N_1)\ge \frac{\sqrt{N_1}}{64\cdot12800^2}.
$$
结论无条件成立。更一般地，对任意固定 $0<\theta<1/4$ 以及所有充分大的 $X=2^k$，上述结论对每个奇数 $3\le M\le X^\theta$ 同时有效，见证可以随 $M$ 改变。关键是由该尺度的全部素数选择一个足够密的剩余类。证明无需某个预先指定的类在增长模数下满足素数定理。[本轮正式问题](https://github.com/awdawmip/enterprise-math/blob/8998dabb60dd242e653e0fc3575b1c55647e1fc7/research_controls/mother_problem_allocation_map.json) · [前轮固定模数定理](https://github.com/awdawmip/enterprise-math/blob/8998dabb60dd242e653e0fc3575b1c55647e1fc7/research_notes/portfolio/2026-12-05_r44/factor/observability.md)

## 观测量和两个端点

设 $c_N=\lceil\sqrt N\rceil$，公开观测为全部 $t\in\mathbb Z$ 上的标记
$$
f_N(t)=\mathbf1_{\{(c_N+t)^2-N\bmod M\ \text{是平方剩余，含零}\}}.
$$
只要两份 $N$ 及其 $c_N$ 分别同余，就有同一整周期以及所有相同区间上的相同计数。对不同奇素数 $p,q$，$a^2-N=b^2$ 的正因子对只有 $(p,q)$ 和 $(1,N)$。前一对均值更小，故真实首次偏移为 $T(N)=(p+q)/2-c_N$。这个区分界适用于完整模迹、共同位长及所述宽因子比区间。读取完整整数 $N$ 的算法还可使用不同的观测。

令 $\alpha=49/40$、$\beta=123/100$、$Q=2M$，统一在 $I=(\alpha X,\beta X]$ 取素数。任意两者之积都在目标大小区间，因子比小于 2。设 $P=\pi(\beta X)-\pi(\alpha X)$，在 $Q<X/12800$ 时，所有这些素数和 $Q$ 互素。有一个类 $r\bmod Q$ 至少含 $D=\lceil P/\varphi(Q)\rceil$ 个。

**近端。** 把 $I$ 内的整数按每箱 $\lfloor\sqrt X\rfloor$ 个分箱。如 $D$ 大于箱数，某箱含两个同类素数，差不超过 $\sqrt X$。其均值 $A=(p+q)/2\equiv r\bmod M$，而
$$
0<A-\sqrt{pq}=\frac{(q-p)^2}{2(\sqrt p+\sqrt q)^2}<1.
$$
故 $c_{N_0}=A$，偏移为零，$N_0\equiv r^2\bmod M$。

**分开的远端素数箱。** 将同一 $I$ 等分为 64 个左开右闭区间，箱长 $Y=X/12800$。Brun–Titchmarsh 不等式给出每箱同一类素数的统一上界
$$
U=\frac{2Y}{\varphi(Q)\log(Y/Q)}\qquad (Y>Q).
$$
取最密箱，至少有 $D/64$ 个。去掉该箱和相邻两箱后，有一个剩余箱至少含 $(D-3U)/64$ 个。把它们按位置排列，实际素数数目记为 $A_1,A_2$。它们的乘积至少为 $D(D-3U)/64^2$，只在 $D>3U$ 时使用。两箱的素数相距至少 $Y$。后文将挑选 $p,q$ 使 $\lceil\sqrt{pq}\rceil\equiv r\bmod M$。其积也为 $r^2\bmod M$，因此整迹匹配。此时
$$
T(N_1)\ge\frac{Y^2}{8\beta X}-1.
$$
若 $X\ge32\cdot12800^2$，就有定理中的正下界，且两个半素数确实不同。所用筛界为 Montgomery–Vaughan《The large sieve》定理 2，式 (1.10)。[作者扫描本，第 121 页](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)

## 增长频率的估计

写 $B=A_1A_2$、$L_0=1+\log X$、$e(u)=\exp(2\pi i u)$。两箱的系数为各自 $r\bmod Q$ 素数的指示函数。令 $S_h=\sum_{p,q} e(h\sqrt{pq}/M)$ 为**实际素数对**之和。对每个整数 $h\ge1$，有
$$
|S_h|\le \sqrt{B X\,\lceil h/M\rceil\,\bigl(2+20L_0/h\bigr)}. \tag{1}
$$

证明时把第二箱切成至多 $J=\lceil h/M\rceil$ 个小片，使每片宽度不超过 $X/J$。对固定片，记其素数数目为 $B_j$。先对 $p$ 用 Cauchy–Schwarz，首因子恰为 $A_1$。再将剩下的非负平方和扩到第一箱内的所有整数 $p$。展开有 $B_j$ 个对角项，每个不超过 $2X$。设同片内不同素数 $q,q'$ 的差绝对值为 $d$。整数 $p$ 的相位为 $\phi(p)=h(\sqrt q-\sqrt{q'})\sqrt p/M$。其单位增量绝对值单调，且
$$
\frac{h d}{10 M X}\le
\left|\phi(p+1)-\phi(p)\right|=
\frac{h d}{M(\sqrt q+\sqrt{q'})(\sqrt{p+1}+\sqrt p)}
\le\frac14 .
$$
对负号取共轭。对于 $\lambda\le\Delta_p\le1/4$，以 $[e(\phi(p+1))-e(\phi(p))]/[e(\Delta_p)-1]$ 分部求和。系数为 $-1/2-(i/2)\cot(\pi\Delta_p)$，两端及总变差之和小于 $2/\lambda$，故非对角整数和至多 $20MX/(h d)$。点 $q'$ 都处于 $q\bmod 2M$，每个距离 $2Mn$ 最多有两个点，所以 $\sum_{q'\ne q}d^{-1}\le L_0/M$。该片的平方界于是为 $A_1B_jX(2+20L_0/h)$。先对各片取绝对值，再用 $\sum_j\sqrt{B_j}\le\sqrt{J A_2}$，即得 (1)。这个步骤保留了素数权与模数增长的依赖。

以 $\gamma=(r-1/2)/M$ 为圆周中心，取半宽 $\delta=1/(2M)$、峰高 1 的三角函数帽 $\psi(x)=\max(1-\|x-\gamma\|/\delta,0)$。其均值为 $\delta$，非零频率系数的绝对值为
$$
a_h=\delta\left(\frac{\sin(\pi h\delta)}{\pi h\delta}\right)^2
\le\min\!\left(\delta,\frac1{\pi^2\delta h^2}\right).
$$
函数正值恰落在目标开区间 $((r-1)/M,r/M)$ 模 1 内，对应 $\lceil\sqrt{pq}\rceil\equiv r\bmod M$。明确取 $H=32M^2$。双侧尾系数和不超过 $4M/(\pi^2H)\le1/(32M)$。在 $1\le h\le M$ 用 $2a_h\le1/M$ 与 (1)，除去 $\sqrt{BX}$ 后误差不超过 $\sqrt2+2\sqrt{20L_0/M}$。对 $M<h\le H$ 用 $2a_h\le M/h^2$、$\lceil h/M\rceil\le2h/M$，该段不超过 $4+\sqrt{40L_0/M}$。因为帽函数不超过相应开区间的指示函数，满足目标同余的实际素数对数至少为
$$
\boxed{\quad
\frac{15 B}{32M}
-100\sqrt{BX}\bigl(1+\sqrt{L_0/M}\bigr).
\quad} \tag{2}
$$
这里保留了宽松的数字常数，便于整数验算。

## 有限尺度的充分判据

可用实际两个远箱的认证计数直接代入式 (2)。也可只给整个公开区间素数计数的一个已证下界 $P_0\le P$，使用以下纯整数版本。对规定的 $M=225^a$、$a\ge1$，$\varphi(2M)=8M/15$。

1. 要求 $X\ge32\cdot12800^2$，$b=\lfloor\log_2(X/(25600M))\rfloor\ge1$。设 $D=\lceil P_0/\varphi(2M)\rceil$，$U_*=\lfloor 3X/(12800\varphi(2M)b)\rfloor$。由于 $\log2>2/3$，$U_*$ 是每箱的有效整数上界。
2. 要求 $D$ 大于把 $I$ 的整数按每箱 $\lfloor\sqrt X\rfloor$ 个切分的箱数。令 $a=\lceil D/64\rceil$，$b'=\lceil(D-3U_*)/64\rceil$，要求 $b'>0$。
3. 若 $a b'>131072 M(M+k+1)X$，则 (2) 为正。理由是 $\log X\le k$，且 $(1+\sqrt u)^2\le2(1+u)$。该条件给 $\sqrt B>256 M\sqrt X(1+\sqrt{L_0/M})$。256 足以吸收 (2) 中常数。

由普通素数定理，$P\sim X/(200\log X)$。取 $P_0=P$，当 $M\le X^\theta$、固定 $\theta<1/4$ 时，$D\gg X/(\varphi(2M)\log X)$，统一超过近端箱数。又有 $\log(Y/Q)\ge(1-\theta)\log X-O(1)$，因 $3U/D$ 的上极限不超过 $6/[64(1-\theta)]<1/2$，两远箱均至少有常数倍的 $X/(M\log X)$ 个素数。整数放宽 $U_*$ 只把该上极限改为 $9\log2/[64(1-\theta)]<1/2$。于是 $B\gg X^2/(M^2\log^2X)$。(2) 的误差相对主项为
$$
O\!\left(\frac{M^2\log X}{\sqrt X}
\left(1+\sqrt{\frac{1+\log X}{M}}\right)\right)=o(1)
$$
对整个所述模数范围一致成立。例如用 $M^2+M^{3/2}\sqrt{1+\log X}$ 展开括号即可看出一致性。这证明了开头的无条件定理。$1/4$ 是本估计给出的指数范围，最优临界指数尚未由此确定。[纯整数有限判据与阈值计算](criterion.py)

### 规定序列的显式起点

Dusart 定理 5.2 给出 $|\vartheta(t)-t|\le0.2t/\log^2t$，当 $t\ge3\,594\,641$ 时有效。写 $l=\log X\ge20$，代入两端再除以 $\log(\beta X)< l+1$，有
$$
P\ge\frac{X}{l+1}\left(\frac1{200}-\frac{491}{1000l^2}\right)>\frac{X}{500l}.
$$
因此可实际使用 $P_0=\lfloor X/(500k)\rfloor$。当 $k\ge157$，有 $D\ge X/(501k\varphi(2M))>\sqrt X$，后一个不等式由 $M\le X^{1/20}$ 及 $2^{9k/20}>501k$ 得到。近端箱数少于 $\sqrt X$。并且 $b\ge19k/20-16\ge0.84k$，从而 $3U_*/D\le4509k/(12800b)<1/2$，$a b'\ge D^2/8192$。为通过第 3 项，足以有
$$
X>8192\cdot131072\cdot(501k)^2 M^3(M+k+1).
$$
利用 $M^3(M+k+1)\le(k+2)X^{1/5}$，更强的充分条件是 $2^{4k/5}>2^{48} k^2(k+2)$。在 $k=157$ 有 $k^2(k+2)<2^{k/4}$，其后多项式的逐项增幅小于 $2^{1/4}$，而 $4k/5>48+k/4$。这给出了规定序列**每个** $k\ge157$ 的结论。$2^{156}<225^{20}<2^{157}$，正好覆盖它的全部非平凡模数。其他任意 $M\le X^\theta$ 的统一结论仍按前段的“充分大”量词表述。[Dusart 原文定理 5.2 及常数表](https://arxiv.org/pdf/1002.0442#page=4)

## 一个真正进入第二级的证书

$k=320$ 时，$225^{40}\le2^{320}<225^{60}$，所以实际 $M_k=225^2=50\,625$，$H=82\,012\,500\,000$。给出的两份输入均为 641 比特，处于指定大小与因子比区间。它们的 $N\bmod M$ 和 $\lceil\sqrt N\rceil\bmod M$ 均为 1。公开程序只读两个完整 $N$，把 50,625 个标记**逐位**比较。最短周期在两边均为 50,625，恰有 1,176 个命中。一个字节表示一个标记时，两边的 SHA-256 都为 abc0f5e809c90c207e70cef9bc4c91ab1a0fa2410a1180ad638fa0ceb9400b35。[公开整迹程序](witness.py)

独立程序读取另列的因素证书，对四个大素数分别验 Pocklington 条件，再用实际因子对均值证明首次偏移。近端偏移为 0。远端偏移为 53944627298081085644990770784815769848224216281763757847087887212844779212351517231765624721875，至少是 $\lceil\sqrt{N_1}\rceil/64$。它也用 CRT 与二次差分重算两条完整公开迹。这一有限见证用较分离的素数区间直接满足母问题，独立于 64 箱分析中的未知类选择。[完整数值及素性证书](witness.json) · [独立验证器](verify_witness.py)

在本目录可运行三条标准库命令。有限判据程序求满足其整数不等式所需的最小 $P_0$，并用 Dusart 的已证下界自动核验当前尺度。也可另供已证的区间计数。具体的 $k=320$ 碰撞已由上述整数证书直接验明。

    python3 -B witness.py
    python3 -B verify_witness.py
    python3 -B criterion.py

## 自然分层的已证下界与后继

固定同一个大小区间、因子比范围及 $M_k$，令 $\mathcal N_0(k)$ 包含**所有**满足 $T=0$ 的合规半素数，$\mathcal N_1(k)$ 包含**所有**满足 $T\ge X/(32\cdot12800^2)$ 的合规半素数，各自按整数均匀抽样。该远端阈值由上面的分箱下界保证可达到。令 $\mu_i$ 为完整模迹在两种抽样下的分布，研究
$$
\mathcal O_k=\sum_{\tau}\min\{\mu_0(\tau),\mu_1(\tau)\}.
$$
等先验、只能读取该迹时的最小分类错误率等于 $\mathcal O_k/2$。在上述自然抽样范围，补充计数给出每个正式 $k\ge157$ 的无条件下界 $\mathcal O_k\ge1/(10^{13}M_k\varphi(2M_k))$。它取至少 $\varphi(2M_k)/12$ 个稠密类的不同见证，并对所有合规半素数归一化。下一单元追求自然重叠的更紧上下界或精确有理值，分别核验近层、远层分母及迹的总质量。小尺度 $M=1$ 的流程校准不作增长尺度测量。极值定理、自然分布的多项式下界、实际预测或搜索收益是不同的结论。[自然层计数与完整证明](overlap.md) · [待独立核验的常数强化候选](constant_overlap_candidate.md) · [原父目标及判定范围](https://github.com/awdawmip/enterprise-math/blob/8998dabb60dd242e653e0fc3575b1c55647e1fc7/research_objective_records/OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE/OG-15318E228599F6A76626.json)
