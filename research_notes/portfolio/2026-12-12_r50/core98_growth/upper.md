# 素数权的极限与单侧计数上界

记 \(\mathcal P=\{p:p\equiv1\bmod8\}\)，使用[正文](README.md)的 \(k,\tau,b,\theta,H\)。下面从 Euler 乘积直接给出所需的加权素数极限，无需任何素数定理的有效误差项。

## 1. 固定模 8 的素数权

令 \(u_p=\log p/\log k\)，\(d\mu_k=\sum_{p\in\mathcal P}p^{-1}\delta_{u_p}\)。对 \(0<a<c<\infty\) 和连续函数 \(f\)，有
\[
 \int_{[a,c]} f(u)\,d\mu_k \ \longrightarrow\
                   \frac14\int_a^c f(u)\frac{du}u.                \tag{4}
\]
固定 \(\lambda>0\) 时也有
\[
 \int_{[1,\infty)} e^{-\lambda u}\,d\mu_k\longrightarrow
                       \tfrac14 H(\lambda).                    \tag{5}
\]

**证明。** 先看 \(s>0\) 时 \(\sum_{p\in\mathcal P} p^{-1-s}\)。按模 8 四个字符展开，各自素数和与 \(\log L(1+s,\chi)\) 只差一个在 \(s=0\) 绝对收敛的高次幂和。主字符的 \(L\) 函数为 \((1-2^{-1-s})\zeta(1+s)\)。另三个字符在 \(1,3,5,7\bmod8\) 依次取值
\[
          (+,-,+,-),\quad (+,+,-,-),\quad (+,-,-,+).
\]
其 \(L\) 级数按 8 分组后在 \(s\downarrow0\) 一致收敛，因为每组和为 \(O((1+j)^{-2})\)，\(j\) 是组号。极限均正，前两列符号的组和显然正，最后一个用
\(1/x-1/(x+2)>1/(x+4)-1/(x+6)\)。故
\[
       \sum_{p\in\mathcal P}p^{-1-s}=\tfrac14\log(1/s)+C+o(1).
\]
对任意固定 \(h>0\)，把有限测度
\((e^{-hu}-e^{-2hu})\,d\mu_k\) 按 \(x=e^{-hu}\) 推到 \([0,1]\)。其 \(n\) 阶矩是上式在 \(s=(n+1)h/\log k,(n+2)h/\log k\) 的差，极限
\[
                 \tfrac14\log\frac{n+2}{n+1}
 =\tfrac14\int_0^\infty e^{-nhu}(e^{-hu}-e^{-2hu})\frac{du}u .
\]
最后的积分可对 \((n+1)h\) 至 \((n+2)h\) 之间的指数参数直接积分。总质量有界，多项式一致稠密，故这些测度弱收敛到将 \(d\mu_k\) 换为 \(du/(4u)\) 后所得的测度。极限没有端点或内部原子。在紧内区间可除回权，得 (4)。取 \(h=\lambda/2\)，在 \(u\ge1\) 上 \(e^{-\lambda u}/(e^{-hu}-e^{-2hu})\) 有界并在无穷端趋零，得 (5)。

按 (4)，\(p_j=j^{1+o(1)}\)。事实上对固定 \(\epsilon>0\)，在 \([j^{1+\epsilon/2},j^{1+\epsilon}]\) 内，倒数和趋向正数，每项至多 \(j^{-1-\epsilon/2}\)，故素数个数最终超过 \(j\)。下界 \(p_j\ge j\) 已够。于是前 \(m\) 项乘积对数为 \((1+o(1))m\log m\)，给出正文 \(B(X)\) 的渐近式。

还用到两个初等估计。区间 \((n,2n]\) 的素数乘积整除 \(\binom{2n}{n}\le4^n\)，故按二进区间求和得 \(\pi(x)\ll x/\log x\)。由
\[
 \sum_{p\le x}1/p\le e\log\zeta(1+1/\log x)\ll\log\log x
\]
可控制所有小素因子的平均数。这里和后文只在 \(x\) 足够大时使用这些界。

## 2. 固定参数值的表示次数

对 \(I=P\) 取 \(x=r+s,\ y=s\)，对 \(I=Q\) 取 \(x=r-s,\ y=s\)。若 \(I=n\)，则
\[
                  x^2-2y^2=\pm n,\qquad (x,y)=1 .
\]
\(n\) 是奇数，\(y\) 与 \(n\) 互素，故 \(x/y\bmod n\) 只可能是 2 的至多 \(2^{\omega(n)}\) 个平方根之一。这里 \(\omega\) 计不同素因子。对 \(n=1\) 取唯一的剩余类。

同一符号和剩余类下，两个表示给出的正实数 \(x+y\sqrt2\) 的比是 \(\mathbf Z[\sqrt2]\) 的范数一单位。因为有理化后的分子系数
\(x_1x_2-2y_1y_2,\ y_1x_2-x_1y_2\) 均被 \(n\) 整除。此比若大于 1，它的共轭为正且小于 1，故它写成 \(a+b\sqrt2\) 有 \(a,b>0\)，\(a^2-2b^2=1\) 强制 \(a\ge3,\ b\ge2\)。所以相邻的不同表示至少相差固定倍率 \(3+2\sqrt2\)。又 \(1\le x+y\sqrt2\le4X\)，对应于每一符号和剩余类的核只有 \(O(\log X)\) 个。总计
\[
        \#\{(r,s):r\le X,\ I=n\}\ll (1+\log X)\,2^{\omega(n)}.    \tag{6}
\]

## 3. 计数上界

记 \(\omega_{\mathcal P}(n)=\#\{p\in\mathcal P:p\mid n\}\)。因 \(\rho_I\le\omega_{\mathcal P}(I)\)，且 \(I\le Y=2X^2\)，取 \(\sigma=1+\theta/\log k,\ z=2k/H(\theta)>1\)。式 (6) 给出
\[
 N_I\ll(1+\log X)Y^\sigma z^{-k}
       \prod_p\left(1+\frac{2z^{\mathbf1_{p\in\mathcal P}}}{p^\sigma-1}\right).
\]
非 \(\mathcal P\) 的素数贡献的对数至多 \(2\log\zeta(\sigma)=o(k)\)。\(\mathcal P\) 中不超过 \(k/(\log k)^2\) 的每项贡献 \(O(\log k)\)，总计 \(o(k)\)。其余不超过 \(k\) 的每项贡献 \(O(\log\log k)\)，由上面的 \(\pi(k)\) 界仍共 \(o(k)\)。更大素数的对数和至多
\[
  2z\sum_{\substack{p>k\\p\in\mathcal P}}p^{-\sigma}
       +O(z\sum_{n>k} n^{-2})=k+o(k)
\]
由 (5) 即得。再用 \(\sigma\log Y=2\log X+(\theta b+o(1))k\)，得到 (3) 右侧的上界。定理二的上界由 \(\prod_{j\le m_I}p_j\le I\le2X^2\) 立即得到。
