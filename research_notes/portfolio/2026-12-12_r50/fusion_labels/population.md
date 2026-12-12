# 从全部融合根抽样与从本原系数对抽样

沿用[主文](README.md)中 $\mathcal R_H,\mathcal M_{N,C},\mathcal P_{a,b}$。设 $X\to\infty$，取 $a>b>0,\ (a,b)=1,\ H=(a^2+b^2)(a^2-ab+b^2)\le X$。不假设两通道为素数。除 $\log_2$ 外，一律用自然对数。

**两种总体。**

1. 按所有 $H\le X$ 的全部 $(H,r),\ r\in\mathcal R_H$ 等权，指定相位的比例相当于显式正常数乘 $1/(\sqrt X\log X)$。
2. 按上述全部无序本原系数对等权，记 $L=\log\log X$，$U=\log_2|\mathcal M_{N,C}|,\ V=\log_2|\mathcal R_H|$。则
$$
 \left(\frac{U-2L}{\sqrt L},\frac{V-3L}{\sqrt L}\right)
 \ \Longrightarrow\
 \mathcal N\left(0,\begin{pmatrix}2&3\\3&5\end{pmatrix}\right).
 \tag{8}
$$
所以即便已知正确通道，典型系数对的指定相位只占有向相位的 $(\log X)^{-2\log2+o(1)}$，若忽略通道则只占完整根的 $(\log X)^{-3\log2+o(1)}$。这两处 $o(1)$ 均依概率趋于零。不同系数对若有相同的 $H$，第二种总体仍逐对计数。

## 1　全根计数的两项式

令 $r_4(n),r_3(n)$ 分别为 $f=x^2+1,\ g=x^2+x+1$ 的模 $n$ 根数，$r(n)=|\mathcal R_n|$。在模 1 时三者均取 1。三者均积性，素数幂处
$$
 \begin{array}{c|cc}
 p^\nu & r_4 & r_3\\\hline
 2^\nu & \mathbf 1_{\nu=1}&0\\
 3^\nu & 0&\mathbf 1_{\nu=1}\\
 p^\nu,\ p>3&2\mathbf 1_{p\equiv1\bmod4}&2\mathbf 1_{p\equiv1\bmod3}
 \end{array}
$$
其中 $\nu\ge1$。在 $p>3$ 处用有限域乘法群中的四次、三次本原单位根，再由根为单根逐层唯一提升。2 和 3 处直接模 4、9 排除继续提升。$f,g$ 对每个整数取值互素，因此 $r(p^\nu)=r_4(p^\nu)+r_3(p^\nu)$。

令 $\chi_j$ 为模 $j=4,3$ 的非主实特征，$A_j=L(1,\chi_j)/\zeta(2)$，其中 $L(s,\chi_j)$ 是 Dirichlet 函数。由表逐项相乘，
$$
 \sum_{n\ge1}r_j(n)n^{-s}=\frac{\zeta(s)L(s,\chi_j)}{\zeta(2s)}
 \quad(\Re s>1).
$$
由 $\chi_j$ 有界部分和，双曲线分拆给出
$$
 \sum_{uv\le Y}\chi_j(v)=Y L(1,\chi_j)+O(\sqrt Y).
$$
确实，$v\le\sqrt Y$ 的取整误差和 $L$ 级数尾项乘 $Y$ 都为 $O(\sqrt Y)$，其余对每个 $u\le\sqrt Y$ 用部分和界。再按 $\mu(d)$ 在 $Y/d^2$ 处求和，
$$
 S_j(Y)=\sum_{n\le Y}r_j(n)=A_jY+O(\sqrt Y\log(2Y)).
$$
故由分部求和，存在有限常数
$$
 B_j=\lim_{Y\to\infty}\left(\sum_{n\le Y}\frac{r_j(n)}n-A_j\log Y\right),
$$
取到 $Y$ 的误差为 $O(Y^{-1/2}\log(2Y))$。再作一次双曲线分拆，
$$
 \sum_{uv\le X}r_4(u)r_3(v)
 =A X\log X +B X+O(X^{3/4}\log(2X)),
 \quad A=A_4A_3=\sqrt3/\pi^2,\quad B=A_3B_4+A_4B_3-A.
$$
这里分别对 $u\le\sqrt X$ 和 $v\le\sqrt X$ 代入 $S_3(X/u)$ 与 $S_4(X/v)$，扣除 $S_3(\sqrt X)S_4(\sqrt X)$。两段误差用 $\sum_{n\le Y}r_j(n)/\sqrt n\ll\sqrt Y$。常数 $A$ 使用经典的 $L(1,\chi_4)=\pi/4,\ L(1,\chi_3)=\pi/(3\sqrt3),\ \zeta(2)=\pi^2/6$，前两式亦可对几何级数积分。

两根数卷积与 $r$ 的 Euler 因子之差只在 $p\equiv1\bmod12$ 出现。乘上
$$
 Q(s)=\prod_{p\equiv1\bmod12}
 \left(1-\frac{4p^{-2s}}{(1+p^{-s})^2}\right)
$$
即得 $\sum r(n)n^{-s}$ 的正确因子。理由是局部变量 $w=p^{-s}$ 下要把 $((1+w)/(1-w))^2$ 改成 $(1+3w)/(1-w)$。$Q(s)$ 的级数系数 $q(d)$ 在 $\Re s>1/2$ 绝对收敛，因为每个修正因子从平方项起，局部绝对和的增量为 $O_\sigma(p^{-2\sigma})$。于是
$$
 \boxed{
 \sum_{H\le X}|\mathcal R_H|
 =A Q(1) X\log X+(B Q(1)+A Q'(1))X
 +O(X^{3/4}\log(2X)).\ }
 \tag{9}
$$
即把上一条卷积求和式在 $X/d$ 处乘 $q(d)$ 求和。误差及主式延至无穷时产生的尾项由 $\sum |q(d)|(1+\log d)d^{-3/4}<\infty$ 控制，且 $Q(1)>0$。

## 2　实际指定相位有多少

令 $\Omega$ 为 $a>b>0,\ (a^2+b^2)(a^2-ab+b^2)\le1$ 的实区域。其面积为
$$
 V_0=\frac12\int_0^{\pi/4}(1-\tfrac12\sin(2\theta))^{-1/2}\,d\theta.
$$
半径尺度 $R=X^{1/4}$。因边界为有限段光滑弧，单位方格的边界带估计给出 $R\Omega$ 中的整数点数 $V_0 R^2+O(R+1)$。以 $\mu(d)$ 对坐标共同因子反演，得到本原系数对数
$$
 P(X)=\frac{V_0}{\zeta(2)}\sqrt X+O(X^{1/4}\log(2X)).
 \tag{10}
$$
每一对贡献两个不同的指定相位。若 $(H,r)$ 相同，则两个带标号通道由 gcd 唯一给出，无序系数对由对角平方根恢复，故不同系数对不会重复贡献同一个 $(H,r)$。所以第一种抽样的所求比例为
$$
 \frac{2P(X)}{\sum_{H\le X}|\mathcal R_H|}
 \sim\frac{2V_0}{\zeta(2)A Q(1)}\,\frac1{\sqrt X\log X}.
$$

## 3　四个局部计数

分别记
$$
 Z=(N_1,N_5,C_1,C_7),
$$
其中 $N_i$ 是 $N$ 中模 12 等于 $i$ 的不同素因子数，$C_i$ 同样定义。排除 2、3 后这四组已涵盖全部可能，由 §1 和两通道互素性得
$$
 U=N_1+N_5+C_1+C_7,\qquad V=2N_1+N_5+2C_1+C_7.
 \tag{11}
$$
特别是在模 12 等于 1 的素数处，放弃通道标号才会多出一个二元选择。

给定素数 $p>3$，从 $\mathbb F_p^2\setminus\{(0,0)\}$ 等权选取 $(a,b)$。若 $p\equiv1\bmod4$，$p\mid N$ 在两条穿过原点的不同直线上成立，删去原点后共 $2(p-1)$ 点。故其概率为 $2/(p+1)$。其他剩余类的概率为零。$p\mid C$ 同理，在 $p\equiv1\bmod3$ 时概率为 $2/(p+1)$。两事件互斥，即使 $p\equiv1\bmod12$ 也成立，因为两式同时为零将强制 $ab=0$，进而 $a=b=0$。

由此定义一个比较模型，在不同 $p$ 上独立，在每个 $p$ 上使用上述互斥选择。下面证明它在所需矩的尺度上可替代真实本原输入。

## 4　局部模型的误差和极限矩

设 $k$ 固定，在不超过 $k$ 个不同素数上各指定一个允许的非零事件，素数乘积为 $d$。其模 $d$ 的坐标剩余类共
$$
 m_d=\prod_{p\mid d} 2(p-1)\le 2^k d .
$$
若这些类中强制坐标共同含因子 $e$，必有 $(e,d)=1$。约去 $e$ 后，模 $d$ 条件仍是同样数目的类。对每类在 $(R/e)\Omega$ 中计数为
$$
 V_0 R^2/(ed)^2+O(R/(ed)+1).
$$
这是前述方格估计平移并重缩放的结果。按 $\mu(e)$ 求和，$e\ll R$，主项尾部也计入误差，得到真实本原点数
$$
 \frac{V_0 R^2}{\zeta(2)}
 \prod_{p\mid d}\frac{2}{p+1}
 +O_k(R\log(2R)+dR).
$$
除以 (10) 后，真实概率与比较模型相差至多 $O_k((\log(2R)+d)/R)$。

取截断 $Y=X^{1/L^{1/3}}$，只保留 $p\le Y$。一个输入漏掉的不同素数不超过 $\log X/\log Y=L^{1/3}=o(\sqrt L)$。对任意固定实向量 $\lambda$，比较 $\lambda\cdot Z$ 截断和的一至 $k$ 次矩。把同一素数的重复事件合并，互斥者直接为零。每次矩展开中有 $O_k(Y^k)$ 项，且 $d\le Y^k$。故总误差至多
$$
 O_{k,\lambda}\big(Y^k(\log(2R)+Y^k)/R\big)=X^{-1/4+o(1)} .
$$
乘固定次幂的 $\log\log X$ 仍趋于零，亦可比较中心化后的矩。

由固定模 12 的等差类 Mertens 估计
$$
 \sum_{\substack{p\le Y\\ p\equiv j\bmod12}}p^{-1}=\tfrac14\log\log Y+O(1),
 \qquad j=1,5,7,11 ,
$$
比较模型四组均值、方差各为 $L/2+O(\log L)$。不同组的协方差有界，因为单个素数上两事件互斥产生的协方差至多 $4/(p+1)^2$。因此 $\lambda\cdot Z$ 的截断中心化比较模型是独立有界变量之和，总方差为 $L\|\lambda\|^2/2+O_\lambda(\log L)$。各阶 $j\ge2$ 绝对矩的逐项和均为 $O_{j,\lambda}(L)$。

展开该中心化和的 $k$ 次矩，只出现每个下标至少两次的项。若 $k$ 偶，纯配对贡献 $(k-1)!!$ 倍总方差的 $k/2$ 次幂，允许配对下标重复带来的误差及其他分拆的总贡献均为 $O_{k,\lambda}(L^{k/2-1})$。奇数次时整个矩为 $O_{k,\lambda}(L^{(k-1)/2})$。这是按分拆块数逐块应用绝对矩和界，重复下标至少减少一块。中心化并除 $\sqrt{L/2}$ 后，得到相应正态分布全部矩。正态分布由矩唯一确定。由前述矩比较、截断尾部估计和 Cramér–Wold 判别，
$$
 \frac{Z-(L/2)(1,1,1,1)}{\sqrt{L/2}}\Longrightarrow\mathcal N(0,I_4).
$$
代入 (11) 即得 (8)。全程对本原系数对等权，未在双素数条件下主张任何极限定理。

## 5　有限对照

[结果](results.json) 的 `populations` 按模数计完整根总数 `full`、按系数对计 `cell_pairs`、指定相位数 `true_ordered`。后两列 `oriented_sum` 与 `full_sum_per_cell` 均对系数对求和。$X=300000$ 时，全部模数共 810372 个融合根，160 对合法系数给出 320 个指定相位。对这 160 对的有向根数之和是 1126，完整根数之和是 2602。这些有限值不用于推定 (8) 或 (9) 的常数。
