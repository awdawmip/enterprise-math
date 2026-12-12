# 同余格、额外素因子和下界

沿用[正文](README.md)和[素数权](upper.md)的记号。为同时处理两侧，写
\[
      f(r,s)=r^2+2\epsilon rs-s^2,\qquad I=|f|,
      \qquad \epsilon=1\ (I=P),\quad\epsilon=-1\ (I=Q).
\]
本节构造的核都满足 \(X/2<r\le X\)。取 \(X\) 足够大，两个保留核自动不在构造内。

## 1. 固定素数集合和局部根

令 \(M\) 为 \(t\) 个互异 \(\mathcal P\) 素数的乘积。对每个 \(p\mid M\) 同余方程 \(c^2+2\epsilon c-1=0\bmod p\) 有两个不同的根，因 \(2\) 是模 \(p\) 平方。逐个任选一根，由中国剩余定理得到 \(c\bmod M\)。取格
\[
             \Lambda=\{(r,s)\in\mathbf Z^2:r\equiv c s\bmod M\}.
\]
格行列式为 \(M\)，每个格点都有 \(M\mid f\)。对非零格点 \(f\ne0\)，且
\[
             M\le |f(r,s)|\le 2(r^2+s^2).
\]
所以最短非零向量 \(v\) 长度至少 \(\sqrt{M/2}\)，由 Minkowski 定理至多 \(2\sqrt M\)。它在格中本原，可补成整基。给第二个基向量加上 \(v\) 的适当整倍数，使其沿 \(v\) 的投影长度至多 \(|v|/2\)，垂直分量长 \(M/|v|\)。于是有一组基 \(v,w\) 均不长于 \(2\sqrt M\)。这使下列估计对**每个**根选择都成立。

设
\[
 L=\left\lfloor\frac{X}{64\sqrt M}\right\rfloor,\quad N=2L+1,
 \quad L\longrightarrow\infty,\quad
 t=o(N),\qquad \sum_{p\mid M}1/p\le1/5.                         \tag{7}
\]
在格基坐标中将 \((3X/4,X/4)\) 四舍五入到整数，再让两个整数坐标各加 \([-L,L]\) 中的整数，得到 \(N^2\) 个点。欧氏偏移至多 \(4\sqrt M(L+1)\le X/8\)，故 \(r>s>0,\ X/2<r<X\)。又基逆矩阵各项至多 \(2/\sqrt M\)，两个整系数 \(a,b\) 均为 \(O(N)\)。

异奇偶的点有 \(N^2/2+O(N)\) 个，因基行列式奇。对 \(p\mid M\)，若 \(p\mid s\) 则也整除 \(r\)，要排掉这样的点。\(s\) 在 \(a,b\) 中的线性式模 \(p\) 非零，因为格含 \((c,1)\)。故最多排掉
\[
           \sum_{p\mid M} N(N/p+1)\le N^2/5+tN.
\]
对奇 \(p\nmid M\)，同时整除 \(r,s\) 等价于同时整除 \(a,b\)。这些点共至多
\[
   \sum_{3\le p\ll N}(N/p+1)^2
       \le (\pi^2/8-1)N^2+O(N\log N),
\]
这里用全体大于 1 的奇数的倒平方和作上界。因 \(1/2-1/5-(\pi^2/8-1)>0\)，余下的允许核仍有 \(\gg N^2\gg X^2/M\) 个。

在这些核上，\(M\) 与 \(Jrs(r-s)(r+s)\) 互素。确实 \(p\mid M\) 时 \(s\ne0\bmod p\) 且 \(r/s\) 不是 \(0,\pm1\)。两个二次型之差为 \(4rs\)，故另一个二次型不被 \(p\) 整除。

## 2. 额外素因子

记
\[
 G=PQrs(r-s)(r+s),\qquad
 w_M(G)=\#\{p:p\mid G,\ p\nmid M\}.
\]
对 \(p\nmid M\)，模 \(p\) 的系数对到 \((r,s)\) 可逆，\(p\mid G\) 的剩余类对至多 \(8p\) 个。四个线性因子各至多 \(p\) 个，两个关于 \(r\) 的首一二次式各至多 \(2p\) 个。因此在上面的整盒内 \(p\le N\) 的这类点至多 \(8p(N/p+1)^2\le32N^2/p\)。在留下的正比例核上，这些小素因子的平均贡献为 \(O(\log\log X)\)。而 \(1\le G\ll X^8\)，大于 \(N\) 的素因子逐点至多 \(O(\log X/\log N)\)。故至少一半留下的核满足
\[
 w_M(G)\ll\log\log X+\frac{\log X}{\log N}=:E .
\]
可取绝对常数。特别 \(m_J+d\le w_M(G)\)，这里 \(J,D\) 互素。\(t\le m_I\le t+w_M(G)\)。于是由 (1)
\[
            t-O(E)\ \le\ \rho_I\ \le\ \ell\ \le\ t+O(E).        \tag{8}
\]

## 3. 最大值下界

令 \(B=B(X)\) 如正文，取 \(p_1,\ldots,p_{B-\lceil\sqrt B\rceil}\) 中所有大于 \(\sqrt B\) 的素数作 \(M\)。于是 \(t=B-O(\sqrt B)\)。由 (4) 和 \(p_B=B^{1+o(1)}\)，倒数和至多 \(\tfrac14\log 2+o(1)<1/5\)。去掉末尾 \(\lceil\sqrt B\rceil\) 个素数使
\[
       M\le2X^2\exp(-c\sqrt B\log B)
\]
对某个绝对常数 \(c>0\) 成立。因此 \(\log N\gg\sqrt B\log B,\ t=o(N)\)。由 \(\log X\asymp B\log B\) 有 \(E=O(\sqrt B)\)，(8) 给出 (2)。

## 4. 维数尾的根选择与重复计数

固定 \(k\log k/\log X\to\tau\in(0,2)\)。取
\[
           t=k+\lceil(\log k)^2\rceil .
\]
对固定 \(1<a<c<\infty\)，从 \(p\in\mathcal P,\ a\le u_p=\log p/\log k\le c\) 中选 \(t\) 个不同素数。暂限 \(M\le X^{2-\delta}\)，\(\delta>0\) 固定。此时 (7) 一致成立，因为 \(t/k^a=o(1)\) 且 \(N\gg X^{\delta/2}\)。式 (8) 的误差为 \(O_\delta(\log\log X)=O_\delta(\log k)\)，故每个 \(M\) 的每一种根选择均产生 \(\gg X^2/M\) 个 \(\rho_I\ge k\) 的核，其中
\[
        \rho_I\le\ell\le k+O_\delta((\log k)^2),\qquad
        m_I\le t+O_\delta(\log k).
\]
每个核对于固定 \(M\) 只出现一次，因为 \(s\) 与 \(M\) 互素，根选择由 \(r/s\bmod M\) 唯一决定。跨不同 \(M\) 的重复数至多
\[
 \binom{t+O_\delta(\log k)}t=\exp(o(k)).
\]
所以对任何满足这些条件的模数集合 \(\mathcal M\)，即使只计 \(X/2<r\le X\) 也有
\[
          N_I\ \ge\ X^2\, 2^t \exp(-o(k))\!
                         \sum_{M\in\mathcal M}\frac1M .          \tag{9}
\]
此处核数还满足上面的 \(\ell\) 限制。保留 \(2^t\) 种根选择与控制重复计数同样重要。

## 5. 加权挑选素数

取 \(\lambda>\theta\)，再取 \(a>1\) 充分近 1、\(c\) 充分大，使
\[
 H_*=\int_a^c e^{-\lambda u}\frac{du}u,\qquad
 m_*=\frac{\int_a^c e^{-\lambda u}du}{H_*}<b.
\]
这是可能的，因为不截断时对应的均值已经小于 \(b\)。取足够小的常数 \(\varepsilon>0\) 使 \(m_*+\varepsilon<b\)。令 \(\mathcal M\) 为上述素数区间中所有恰含 \(t\) 个不同素因子的平方自由积，要求
\[
       (m_*-\varepsilon)t\log k\le\log M\le
                  (m_*+\varepsilon)t\log k.
\]
则 \(M\le X^{2-\delta}\)，其中 \(\delta>0\) 只依赖固定选择。这就能应用 (9)。

给区间中每个素数权 \(w_p=p^{-1}e^{-\lambda u_p}\)，权和为 \(S\)。由式 (4) 有 \(S\to H_*/4\)，按 \(w_p/S\) 分布的变量 \(u_p\) 均值趋于 \(m_*\)。独立抽取 \(t\) 次。每次已有 \(i\) 个不同素数时，下次重复的概率至多 \(i k^{-a}/S\)。故全体互异的概率至少
\[
              \prod_{i=0}^{t-1}(1-i k^{-a}/S)
                      \ge\exp(-O(t^2 k^{-a}))=\exp(-o(k)).
\]
样本均值超出 \(m_*\pm\varepsilon\) 的概率则为 \(\exp(-\Omega_\varepsilon(t))\) 量级的上界。确切地，单次变量减去其期望后记为 \(Z\)，其有界性使 \(\mathbf E e^{hZ}\le e^{C h^2}\) 对 \(|h|\le1\) 成立，取固定足够小的正负 \(h\) 用指数 Markov 界即可。因此两项要求同时满足的概率仍至少 \(\exp(-o(k))\)。将有序样本合并到无序乘积得
\[
    \sum_{M\in\mathcal M}\frac1M
      \ \ge\ \frac{S^t}{t!}
          \exp\left(\lambda(m_*-\varepsilon)t-o(k)\right).
\]
代入 (9)，用 \(\log(t!)=k\log k-k+o(k)\)，得到
\[
 \liminf\frac{\log N_I-2\log X+k\log k}{k}
   \ge 1+\log(H_*/2)+\lambda(m_*-\varepsilon).
\]
先令 \(\varepsilon\downarrow0\)，再令 \(a\downarrow1,\ c\uparrow\infty\)，最后令 \(\lambda\downarrow\theta\)，即达式 (3)。这些参数在 \(X\to\infty\) 时始终固定，无需在趋近边界时统一格计数误差。

证明对两侧分别成立。两侧并集的计数介于较大者与其两倍之间，故 \(\max(\rho_P,\rho_Q)\) 的展开也相同。由于每次固定参数的下界中 \(\ell\le k+\lceil(\log k)^2\rceil+O_\delta(\log k)\)，把 \(\ell\le k+2(\log k)^2\) 一并加入计数条件，所得对数仍有同一展开。
