# 从族密度到最坏子区间

沿用[主文](README.md)的 $x,L,\varepsilon,e_0,\ell,Q$，令
$$
 T=x^{13/30-e_0/2}.
$$
因 $e_0\le1/60$，$T\ge x^{17/40}$ 且 $Q\le T^{1/400}$。先对每个导子 $q\le Q$ 的本原 $\chi$ 写
$$
 V_\chi=\sup_{J\subset I}
 \left|\sum_{n\in J}\Lambda(n)\chi(n)-\mathbf1_{\chi=1}|J|\right|.
$$
这里 $\chi=1$ 专指导子 1。以下 $C$ 表示可增大的绝对对数幂。

## 1. 端点一致的零点上界

对 $x/2\le u<v\le3x/2$ 且 $v-u\le2\ell$ 的任意区间，都有
$$
 V_\chi\ll
 \ell\sum_{\substack{\rho\\|\gamma|\le2T}} x^{\beta-1}
       +\frac{x}{T}L^C,\qquad \rho=\beta+i\gamma . \tag{10}
$$
求和仅取 $L(s,\chi)$ 的非平凡零点。为避免在靠近 0 的实零点处另付代价，移线前先对两个端点作差。

具体地，取 $a=1+1/L$，可选 $T_+,T_-\in[T,T+1]$ 使 $T_+$ 和 $-T_-$ 离所有零点纵坐标至少 $c/L$，其中 $c>0$ 是充分小的绝对常数。由[单位区间计数](detector.md)及该文 (2)，两个水平段上的 $L'/L$ 都是 $O(L^2)$，可依赖 $\chi$ 选高度，但不依赖端点。在 $\Re s=a$ 上应用截断 Perron 公式，积分为
$$
 \frac{1}{2\pi i}\int_{a-iT_-}^{a+iT_+}
 -\frac{L'}L(s,\chi)\frac{v^s-u^s}{s}\,ds.
$$
其与 $\sum_{u<n\le v}\Lambda(n)\chi(n)$ 相差 $O((x/T)L^C)$。事实上，两端 $w=u,v$ 的通常截断误差都由
$$
 \sum_{n\ge1}\Lambda(n)(w/n)^a
 \min\left(1,\frac1{T|\log(w/n)|}\right)
$$
的常数倍控制。$n=w$ 时取 1。由 Mellin 阶跃函数的反演及对高处尾部作一次分部积分即得该核，$|\log(w/n)|\le1/T$ 时可直接用对称积分的奇偶抵消得有界。不等长的额外水平高度差至多 1，付 $O(xL^2/T)$。$n$ 远离 $w$ 的固定比例区间时由 $\sum (\log n)n^{-a}\ll L^2$ 即可。$n\asymp w$ 时最近两个整数直接计 $O(L)$，余项按距离求调和和。改变端点约定也只付 $O(L)$。

左移至 $\Re s=-1/2$。两水平段合计 $O(xL^2/T)$。左竖线用函数方程得 $L'/L\ll\log(q(2+|\Im s|))$，积分 $O(x^{-1/2} L^2)$。核在 0 可去，可能的平凡零点留数至多为 $|\log(v/u)|$。导子 1 的极点给 $v-u$。每个非平凡零点的核为 $\int_u^v t^{\rho-1}dt$，模长至多 $4\ell x^{\beta-1}$。扩大零点范围，取最坏区间即得 (10)。

## 2. 所有导子的粗和与小导子的加强

设
$$
 Z(d)=\sum_{\chi\bmod d}^{*}
           \ \sum_{|\gamma|\le2T} x^{\beta-1}.
$$
先证
$$
 \sum_{d\le Q} Z(d)\ll_{\varepsilon} L^C . \tag{11}
$$
$\beta\le11/20$ 时用单位高度计数，贡献
$O(Q^2 T L x^{-9/20})$，其 $x$ 指数至多 $-1/60$。对其余零点按实部切成长度至多 $1/L$ 的层，在 $21/25$ 处分开。每层用左端 $\sigma$ 和[族密度 (6)](density.md)，层内权至多为 $e x^{\sigma-1}$。

在 $11/20\le\sigma\le21/25$ 的区间，取 $\eta=e_0/20$，指数不超过
$$
 \frac{e_0}8-\frac{15}{13}e_0(1-\sigma)
             +\frac{13}{30}\frac{e_0}{20}
 \le-e_0/30 .
$$
其中已经付过 $Q^2$。在 $21/25\le\sigma\le1$ 的区间，不再付特征个数，每层至多为
$$
 \ll L^C \exp\!\left(-\frac{15}{13}e_0(1-\sigma)L\right). \tag{12}
$$
共 $O(L)$ 层得 (11)。

对每个固定 $K>0$，还可得
$$
 \sum_{d\le L^K} Z(d)\ll_{\varepsilon,K}
           \exp(-c_{\varepsilon,K} L^{1/4}). \tag{13}
$$
这是唯一需要排除贴近 1 的零点之处。对 $10\le|\gamma|\le2T$ 由 [Khale 定理 1.1](https://arxiv.org/pdf/2210.06457v1)，
$$
 1-\beta\gg
 \big(\log(3d)+(\log|\gamma|)^{2/3}(\log\log|\gamma|)^{1/3}\big)^{-1}
 \gg_K L^{-3/4}.
$$
导子 1 可用 $\zeta(s)$ 的同型区域，或取模 3 的主特征。$|\gamma|<10$ 时用[经典无零区和 Siegel 定理](sources.md)，对非例外零点有 $1-\beta\gg1/\log(3d)$。若有实的例外零点，则它满足 $1-\beta\gg_{\nu}d^{-\nu}$，取 $\nu=1/(2K+2)$ 即可。故所有这些小导子均有 $1-\beta\gg_K L^{-3/4}$。这里隐常数允许无效。将 (12) 只用到仍有零点的层，吸收固定对数幂即证 (13)。

## 3. 提升到任意模数

若 $q\le Q$，$r$ 是单位类，则特征正交给出
$$
 \sup_{J\subset I}\left|
 \sum_{p\in J,\ p\equiv r\bmod q}\log p-\frac{|J|}{\varphi(q)}
 \right|
 \le \frac1{\varphi(q)}
       \sum_{d\mid q}\sum_{\chi\bmod d}^* V_\chi
       +O(\sqrt x L^2).
$$
这里先对素数作展开。每个窗内素数大于 $q$，故提升特征的值与本原特征完全相同。在各本原特征和中补回高次素数幂，按次数直接计数，平均后所需代价即上式误差。对 $r$ 取最大后，(10) 的截断误差在每个模数上只付一次。对 $q$ 求和，得到
$$
 \ll \ell\sum_{d\le Q}Z(d)\sum_{\substack{q\le Q\\d\mid q}}\frac1{\varphi(q)}
 +Q\left(\frac xT L^C+\sqrt x L^2\right). \tag{14}
$$
因 $x/T=x^{17/30+e_0/2}$ 且 $Q=x^{e_0/16}$，第二项为 $O_{\varepsilon,A}(\ell L^{-A})$。

由 $\varphi(dm)\ge\varphi(d)\varphi(m)$ 和 $\sum_{m\le Q}1/\varphi(m)\ll\log(2Q)$，内和至多为 $O(L/\varphi(d))$。后一个初等界按[此前稿第 3.1 节](../ec49/README.md)展开 $m/\varphi(m)$ 即得。该展开也给 $d/\varphi(d)\ll\log(2d)$，故内和至多为 $O(L^2/d)$。先固定 (11) 的绝对对数幂 $C$，再取 $K>A+C+4$。对 $d>L^K$ 用 (11) 并保留 $L^2/d$，其余用 (13)。代入 (14) 即证[主文式 (1)](README.md)。
