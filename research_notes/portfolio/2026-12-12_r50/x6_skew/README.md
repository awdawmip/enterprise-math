# 字母数严重失衡时的有序子序列计数

母题 3，`EM-FREE-7D3C9A-ISSUE1255-VIETE-X6-ROTATION`。2026-12-13，EM-DVR-3EFD0A 知情作者推导，PORTABLE，待独立复核。承接 [C6 定阶计数及其来源](../x6_capacity/README.md)、[正向拼接计数](../x6_capacity/positive.md)、[普通有序子序列](../x6_capacity/decks.md)和[幂次余项](../x6_capacity/remainder.md)。这里处理已有子序列计数的组成问题，不扩展原生选支或原任务权限。

固定 $q\ge2,k\ge2$。长 $k$ 的有序子序列读数在给定字母次数 $\mathbf m$ 时的不同值数记为 $D_{q,k}(\mathbf m)$，总长度至少为 $k$。令
$$
 \mu=\min_i m_i\ge1,\quad M=\max_i m_i,\qquad
 h=\frac1q\sum_{j=1}^k\sum_{r\mid j}\mu_{\rm M}(r)q^{j/r},\qquad
 c=|K_\square|h^q,
$$
$\mu_{\rm M}$ 为 Möbius 函数，$K_\square$ 及其归一化见前稿。则有
$$
 \boxed{
    1-O_{q,k}\!\left(\mu^{-1/k}+\frac{\log(2+M)}{\mu}\right)
     \ \le\ \frac{D_{q,k}(\mathbf m)}{c\prod_i m_i^{h-1}}\
     \le\ 1+O_{q,k}(\mu^{-1}) . }                                      \tag{1}
$$
故只要 $\log(2+M)=o(\mu)$，固定组成的首项就仍成立。比如 $m_1=\lceil(\log M)^2\rceil$、其余各为 $M$，按总长度给出的绝对余项不能保证相对误差趋零，(1) 可以。二元三阶的 $c=(97-108\log 2)/13824$，经[八阶反足选支提升](../x6_capacity/sparse.md)直接给出同一固定 C6 子族在两种选择出现次数失衡时的状态数。这里不声称对 $\mu$ 有界时也有统一等价式。

## 1　按每种字母自己的数量缩放

沿用有理非交换词代数的普通长度 $k$ 截断，与 $g_i=\exp X_i$ 生成的正字幺半群 $S$ 及群 $\Gamma$。由 $x_i\mapsto\exp X_i-1$ 的三角代换，正字值与读数的等值关系相同。$G$ 为截断自由李代数的指数群，$\ell$ 取第一层各字母数，$\Gamma_0=\Gamma\cap\ker\ell$。$\Delta_{\mathbf r}$ 表示 $X_i\mapsto r_iX_i$，各 $r_i>0$。多重次数 $\alpha$ 上放大倍数为 $\mathbf r^\alpha=\prod_i r_i^{\alpha_i}$。

$F(\mathbf m)$ 表示用各字母非负实控制 $\exp(t X_i)$、每个字母总量恰为 $m_i$ 的闭可达集。按前稿切片体积 $\nu$ 归一化，核中的基本胞腔为 $B_0$，其平移给出每个指定整数组成切片的体积一铺砌。由前稿的多齐次缩放，
$$
         F(\mathbf m)=\Delta_{\mathbf m} F(\mathbf1),\qquad
         \nu F(\mathbf m)=c\prod_i m_i^{h-1}.
$$

固定一个切片内点 $b\in F(\mathbf1)$。有常数整数 $H$，使对所有 $v\in B_0$，$\Delta_{H\mathbf1}^{-1}(v)b$ 及 $b\Delta_{H\mathbf1}^{-1}(v^{-1})$ 均在 $F(\mathbf1)$，因为 $B_0$ 有界且这些误差在核内。故
$$
 \nu F(\mathbf m-H\mathbf1)\le
       \#(\Gamma\cap F(\mathbf m))\le\nu F(\mathbf m+H\mathbf1).          \tag{2}
$$
左端出现负数时取零。上界把每个格点的右侧胞腔共同右乘 $\Delta_{H\mathbf1}b$。下界把左侧集合右乘同一元素，若 $x\Delta_{H\mathbf1}b=\gamma v$，则 $\gamma=x\Delta_{H\mathbf1}(b\Delta_{H\mathbf1}^{-1}(v^{-1}))\in F(\mathbf m)$。这正是[前稿第 3 节](../x6_capacity/remainder.md)的胞腔论证。此处所有正字都恰在相应 $F$ 中，(2) 已给出 (1) 的上界。

## 2　共同右乘词的大小

**引理。** 给定固定紧集 $B\subset G$。若 $r_i\ge1$ 且 $r_i\ge \log_2(\max_j r_j)$ 对全部 $i$ 成立，则有同一个正字 $W$，第 $i$ 种字母至多用 $C r_i$ 次，使
$$
               \gamma W\in S\qquad
         \text{对每个 }\gamma\in\Gamma_0\cap\Delta_{\mathbf r} B .       \tag{3}
$$
$C$ 只依赖 $B,q,k$。$W$ 依赖尺度，但不依赖余项 $\gamma$。

**证明。** 在普通长度 $j=2,\ldots,k$ 层，记 $\Lambda_j$ 为低层消失的 $\log\Gamma$ 的该层投影格子。由[正字计数定理第 2 节](../x6_capacity/positive.md)，它是满格。可以选出多齐次嵌套括号 $L_\lambda$ 作为该层的实基，它们全部属于 $\Lambda_j$，因为可提升为嵌套群交换子。整张成在 $\Lambda_j$ 中指数有限，取有限陪集代表集 $T_j$。

对选中的各 $L_\lambda$ 和每个陪集代表，固定一对正字 $U,V$，使 $UV^{-1}$ 在低于 $j$ 的层都消失，而对数第 $j$ 层为所选向量。这由格子定义和 $\Gamma=SS^{-1}$ 成立。后一个等式仅用正字增长为多项式即可，证明见[前稿第 4 节](../x6_capacity/positive.md)。$U,V$ 组成相同。交换顺序就给出负向量。把 $V$ 作为固定词中的一个片段，可选择保持它或换成 $U$。整个词的新值乘旧值的逆，其首次可能变化也在第 $j$ 层，变化量恰为所选向量，因为共同后缀消去，共同前缀共轭不改变该层。若同时改多个片段，该层变化相加。

现在考虑多重次数 $\alpha$ 的 $L_\lambda$。令 $d_i=\lceil\log_2 r_i\rceil,\ d_*=\max d_i$。对每个 $0\le t\le d_*$，把上述片段对中的第 $i$ 种字母均重复 $2^{(d_i-t)_+}$ 次。这正是整数代换 $\Delta$，故所给第 $j$ 层变化为
$$
                   P_t L_\lambda,\qquad
        P_t=2^{\sum_i\alpha_i(d_i-t)_+}.
$$
$P_0\ge\mathbf r^\alpha,\ P_{d_*}=1$，且相邻比值 $P_t/P_{t+1}$ 为至多 $2^j$ 的正整数。对任一固定 $C_1$，可用每种尺度和正负号各至多 $\lceil C_1\rceil+2^j$ 个片段，表示任意 $|z|\le C_1\mathbf r^\alpha$ 的整数倍 $z L_\lambda$。按绝对值从最高挡开始整除取余即可。每个基向量在所有尺度上总共所需的第 $i$ 种字母数至多常数倍的
$$
                 \sum_{t=0}^{d_*}2^{(d_i-t)_+}
                     \le 4r_i+d_*+1=O(r_i).                           \tag{4}
$$

把固定片段按普通长度层从低到高排列。归纳说明每层只须取由前层决定的固定 $C_1$。设已排好的前段为 $W_{<j}$，修正后的前段为 $V_{<j}$，使 $\gamma W_{<j}V_{<j}^{-1}$ 低于 $j$ 的各层均消失。开始时因 $\gamma\in\ker\ell$ 成立。先前所有片段各字母用量为 $O(r_i)$，故 $\Delta_{\mathbf r}^{-1}$ 后的两前段及其逆均在固定紧集内。确实每次字母对应时长 $1/r_i$，总时长有界，有限乘积及逆的范数一致有界。于是
$$
              \xi=(\log(\gamma W_{<j}V_{<j}^{-1}))_j\in\Lambda_j
$$
的各多齐次基坐标均为 $O(\mathbf r^\alpha)$。先减去一个固定陪集代表，再把剩余向量按整数基系数展开，仍有同样的界。用每个陪集代表一个可换片段，外加上述各尺度片段，就能恰改出 $\xi$。这一步改变修正后前段，新的余项到第 $j$ 层也消失。所有后来片段尚未改时在新旧词中都是同样后缀，故不会影响本层的常数选择。有限次归纳后，最终修正词 $V$ 满足 $\gamma W V^{-1}=1$，即 (3)。证毕。

## 3　稀少字母控制相对误差

设正整数向量 $\mathbf n$ 满足 $\mathbf m/2\le\mathbf n\le\mathbf m$。对任意 $g\in F(\mathbf n)$，存在同组成正字 $s$ 使
$$
            \|\Delta_{\mathbf n}^{-1}(s^{-1}g)-1\|=O(1/\mu).            \tag{5}
$$
先对有限控制证明。对每种字母分别把每段结束时的累计时长向下取整。段的整数增量给出这段的正字重复次数，最后总次数恰为 $n_i$。按 $\Delta_{\mathbf n}^{-1}$ 缩放后，两条控制在每段端点的各累计量误差小于 $1/n_i$，在同段上作线性插值仍然如此。两条控制的总变差各至多固定常数。用[前稿第 2 节](../x6_capacity/remainder.md)的乘积分部积分公式，左右因子一致有界且导数的积分范数有界，便得 (5)。闭包点由逼近或同组成正字只有有限多个得到。

取
$$
            r_i=\max\{m_i\mu^{-1/k},\ \log_2(2+M)\}.
$$
当 $M\ge2$ 时 $\max_i r_i\le M$，故满足引理条件。若 $g$ 还是格点，$\gamma=s^{-1}g\in\Gamma_0$。由 (5)，将其对数按 $\Delta_{\mathbf r}^{-1}$ 缩放，第 $j$ 层各项为
$O(\mu^{-1}\mu^{j/k})=O(1)$。故所有余项共用引理的一个固定紧集 $B$，且与合格的 $\mathbf n$ 无关。取引理给出的 $W$，各字母用量 $w_i\le C r_i$。

若 $\mu^{-1/k}+\log(2+M)/\mu$ 大于某固定小常数，(1) 左边可由非负性给出。否则令 $\mathbf n=\mathbf m-\mathbf w$ 即满足上述范围，且 $n_i>H$。对全部 $g\in\Gamma\cap F(\mathbf n)$ 同时右乘 $W$，有 $gW=s(\gamma W)\in S$，组成正好为 $\mathbf m$，而且整个映射单射。故由 (2) 得
$$
             D_{q,k}(\mathbf m)\ge c\prod_i(m_i-w_i-H)^{h-1}.
$$
除以 $c\prod_i m_i^{h-1}$，用 $w_i/m_i=O(\mu^{-1/k}+\log(2+M)/\mu)$ 即证。

## 4　有限核验

在本目录运行

```sh
python3 -BI -S verify.py | cmp - results.json
```

[复算程序](verify.py)用普通二元三阶的五个整数坐标构造真正共同的 $W$。它先以二进制尺度调二次层，再在共同后缀上独立调两个三次坐标。每个用作替换的短字对均由实际子序列计数重算，整个乘积再按整数拼接式核对。[结果](results.json)含各尺度、共同词组成和测试范围。有限样本不代替一般构造。下一步可问 (4) 在长短列悬殊时能否避免重复消耗短列，从而去掉 (1) 的对数条件。
