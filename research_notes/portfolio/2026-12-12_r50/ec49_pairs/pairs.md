# 同锚两枚素数的联合计数

用[正文](README.md)的参数范围和[局部纤维](local.md)记号。令
$$
 D(y)=
 \begin{cases}
 \displaystyle\int_{x-\ell}^{x+\ell-y}
        \frac{du}{\log u\log(u+y)},&0\le y\le2\ell,\\
 0,&y>2\ell.
 \end{cases}
$$
这是非负递减函数，$D(0)\ll\ell/L^2$ 且 $\int_0^\infty D(y)dy=\Pi^2/2$。

## 1. 差值倍数和局部解

若同一锚覆盖了 $p<q$，则有唯一 $1\le k<K$ 使 $q-p=kb$。反过来，若 $p,q\in I$ 为素数且 $b=(q-p)/k$ 是 $(B,2B]$ 内的整数，则有唯一候选锚。确实，
$$
 h=[-1/b]_p=[-k/q]_p,\quad a=(bh+1)/p,\quad
 h'=(aq-1)/b=h+ka .
$$
两端 $0<h<p,\ 0<h'<q$ 自动满足。不同 $k$ 可给不同锚，必须分别计数。取
$$
 w=[-k/(Hq)]_p.
$$
由于 $p$ 大于 $H$ 和 $k$，故 $w$ 非零。$h=[Hw]_p$ 给出关键换元
$$
               h/p\equiv-\lfloor H w/p\rfloor\bmod H .                 \tag{10}
$$
左边是模 $H$ 的商。右边取整前的除法是实数除法。这把需要保留的 $h\bmod H$ 严格化为 $w/p$ 的一个半开小区间条件。

以下在模 $H$ 上定义一个局部平均。独立均匀取 $u\in U_H,\ v,h\in\mathbb Z/H$，令
$$
 \alpha=(vh+1)/u,\qquad u'=u+kv,\qquad h'=h+k\alpha .
$$
写 $I_S(u,h)=[u\in U_H][h/u\in S_H]$，规定 $u$ 非单位时直接取零。设
$$
 A_k(z)=\frac H{\varphi(H)}
     \mathbb E_{u,v,h}
       \big[F_{\alpha,v}(z) I_S(u,h)I_S(u',h')\big],
 \qquad
 G(k)=\prod_{\substack{p\mid k\\p\nmid H}}(1-1/p)^{-1}.
$$
$A_k$ 只依赖 $k\bmod H$，在 $[1,2]$ 上一致有界。我们先证明对任意 $A>0$，
$$
 \boxed{\displaystyle
 R_{2,F}:=\sum F\binom N2=
     B\int_1^2\sum_{k\ge1}D(kBz)\,G(k)A_k(z)\,dz
          +O_A(\Pi^2L^{-A}).}                                       \tag{11}
$$
实际只有 $k<K$ 会贡献。

## 2. 双线性分数和究竟用在何处

固定 $k\le L^C$ 以及两个模 $Hk$ 的单位类 $u_1,u_2$，要求 $u_2\equiv u_1\bmod k$。在 $p,q$ 各属其类时，
$$
     u=u_1\bmod H,\qquad v=(u_2-u_1)/k\bmod H
$$
均固定。再固定 $h\bmod H$ 和 $z=(q-p)/(kB)$ 所在的任意子区间 $J\subset(1,2]$。由 (10) 只需在 $w/p$ 上加一个长度 $1/H$ 的区间限制。满足这些条件的素数对计数为
$$
           \frac1{H\varphi(Hk)^2}
               \int_J D(kBz)\, kB\,dz+O_D(\ell^2 L^{-D}),             \tag{12}
$$
对每个固定 $D>0$ 一致成立。此处下标 $D$ 是误差要求的指数。

**证明。** 取 $E>D+3$。把两个素数各自所在的 $I$ 平分为 $M_0=\lceil L^E\rceil$ 段。碰到 $q-p$ 两条界线的至多 $O(M_0)$ 个方格直接计其中的整数，总代价 $O(\ell^2/M_0)$，积分也如此。因此可只看完全落在所需带内的方格。此时 $q>p$，自动有 $(Hq,p)=1$。

对 $w/p$ 的指定区间在圆上加厚或内缩 $\Delta=L^{-E}$，分别与阶数 $J_0=\lceil L^{4E}\rceil$ 的 Fejér 核卷积。该核非负，积分为一，距原点 $\Delta$ 以外的质量 $\ll1/(J_0\Delta)$，由核的正弦公式即得。加厚后的卷积加上这部分质量是逐点上界，内缩后的卷积减去它是下界。两式常数项都为 $1/H+O(L^{-E})$，非零 Fourier 系数模均至多 1，且只需 $|j|\le J_0$。

每个非零频率的和恰为
$$
       \sum_{p,q}e\left(-jk\,\frac{\overline{Hq}}p\right),
       \qquad e(t)=\exp(2\pi i t),
$$
横线表示模 $p$ 的逆元。方格、素数限制和两个剩余类限制均可拆入 $m=Hq,\ n=p$ 上两组独立系数。其 $\ell^2$ 范数之积至多 $O(\ell)$。用 [Pascadi 定理 1.1](sources.md)，长度上限 $\lceil 2Hx\rceil$，$0<|jk|\ll L^{4E+C}$，故和为 $O(\ell x^{11/12+o(1)})$。乘 $O(M_0^2 J_0)$ 仍小于 $\ell^2$ 的任意固定负对数幂倍。用 Bettin–Chandee 时把 $11/12$ 换成 $19/20$，下同。

所有格的常数项误差总计 $O(\ell^2 L^{-E})$。主项是在每格上独立计两边的素数。因 $Hk\le H L^C$，由[短窗素数式 (1)](../ec49_short/README.md)及分部求和，每边可换为该段的 $dt/(\varphi(Hk)\log t)$ 积分，误差 $O_{E}(\ell L^{-4E})$。乘积加总仍够用。恢复边界方格，令 $q-p=kBz$，即得 (12)。

若加入权 $F_{\alpha,v}(z)$，由有界变差仍有 (12) 的带权式。可把该函数写成两单调函数之差，再以子区间指示函数的积分表示单调函数。端点取舍均已由边界方格处理。

## 3. 确定局部因子

对 $h\bmod H$ 的允许值、单位类和 $k$ 合计 (12)。这些选择总数为 $O_H((1+L^C)^3)$，故取足够大的 $D$ 即可。固定 $u_1$，所有相容 $u_2$ 唯一写为 $u_1+kv\bmod Hk$，$v\bmod H$，其中单位条件恰为 $u+kv\in U_H$。$u_1$ 在单位群上走遍时其模 $H$ 约化均匀。因此不计 $B$ 和 $D(kBz)$ 的乘子为
$$
 \frac{k\varphi(Hk)H}{\varphi(Hk)^2}
 \mathbb E_{u,v,h}\big[F_{\alpha,v}(z)I_S(u,h)I_S(u',h')\big]
       = G(k)A_k(z).
$$
这就证明了 (11)。特别要保留 $v\bmod H$，若只固定素数模 $k$ 的相等关系而遗忘其商，局部权将无法恢复。

下面把 $k$ 在模 $H$ 上平均。固定 $u,h,v,\alpha$。由[局部纤维计数](local.md)，$k$ 走过模 $H$ 时，$(u+kv,h+k\alpha)$ 恰扫过整条行列式直线。故
$$
      \mathbb E_{k\bmod H} I_S(u',h')
         =\frac{\varphi(H)t_v}{H}\,r_v(\alpha).
$$
现在固定 $v$ 而平均 $u,h$，先按 $\alpha$ 分组，每条纤维上 $I_S(u,h)$ 平均为 $r_v(\alpha)$。这给出
$$
              \mathbb E_{k\bmod H} A_k(z)
       =\mathbb E_{v,\alpha}\big[t_v F_{\alpha,v}(z) r_v(\alpha)^2\big].
                                                                        \tag{13}
$$
此处的平方来自完整平移计数，没有作同一锚上的独立性假设。

## 4. 合并全部差值

展开 $G(k)=\sum_{d\mid k,(d,H)=1}\mu^2(d)/\varphi(d)$。因 $d$ 在模 $H$ 下可逆，任意 $U\ge1$ 有
$$
 \sum_{k\le U} G(k) A_k(z)
       =U\mathfrak S_H\,\mathbb E_{k\bmod H}A_k(z)
               +O_H(\log(2U))
$$
对 $z$ 一致。事实上每个 $d$ 上的整周期余项 $O_H(1)$，加权后只损 $\sum_{d\le U}1/\varphi(d)\ll\log(2U)$。补全主项也只损 $O(\log(2U))$，可用二进分层。

若 $K\ge1$，对 $D(kBz)$ 分部求和。将 $k$ 的和替为从 0 到无穷的积分，(11) 的附加总误差为
$$
          O_H(B D(0)\log(2+K))\ll \Pi^2\frac{\log(2+K)}K .
$$
由于 $B\int_0^\infty D(uBz)\,du=\Pi^2/(2z)$，结合 (13) 和[局部式 (9)](local.md)即得[主文 (3)](README.md)第一行。$K<1$ 时没有差值对，主文该行由 $\sum|F|\delta^2\ll1$ 直接成立。至此 (3) 在全范围得证。
