# 上界第三步，活动大素数上的真实筛选权重

取[分解 (1)](split.md)中
$$
d\le e^{L^{5/2}},\qquad n> e^{L^3}.
$$
只计有一个符合原半径且在所有 $p\mid n$ 上剩余非零的见证的失守起点，计数记 $C_k^+$。先给定 $p\le y$ 的所有种子，在其余好种子上取条件期望。证明这一估计对已给定的小素数选择一致。
$$
\mathbb E(C_k^+\mid\text{小素数种子})\ll X u B F(B).
\tag{1}
$$

## 一、固定小素数部分和分裂素数部分

对固定 $d,D$ 置 $T=X/(dD)$，则 $T\le n<2T$，$T>e^{L^3}/2$。记 $\Lambda=M(d)\cap J_D$。将乘数分为[约数章](divisors.md)的各组 $v/2<b\le v$。取 $R=(Xuv)^{1/6}$，由
$$
R/(dD^{1/6})=(Tuv/d^5)^{1/6}\ge T^{1/8}
\tag{2}
$$
可用该章的短球分布引理。这里 $\log d\le L^{5/2}=o(\log T)$，$u\ge k^{-H}$。

从非零短点 $z\in\Lambda,\ \|z\|<R$ 计数。用 $A_v(z)$ 表示存在本组某个 $b$ 满足 $z\in M(db)$。$b\le y$，所以这一事件在给定小素数后已经确定。对 $p>y,\ f_p>1$ 定义实际权重
$$
g_p(z)=p\,1_{\{\bar z\ne0\}}\,
\frac{\#\{\ell\in G_{p,0}:\ell(\bar z)=0\}}{|G_{p,0}|},
\qquad \bar z=z\bmod P_p .
$$
由[局部通过界](model.md)，$0\le g_p\le a$。当 $\bar z$ 在 $\mathcal O/P_p$ 上均匀时，直接逐法线计数得
$$
\bar g_p=p\frac{p^{f_p-1}-1}{p^{f_p}}=1-p^{1-f_p}.
\tag{3}
$$
此式没有要求记号 $\bar z$ 在实际短球中自动均匀。$g_p$ 的均值计算同时用了全部实际好法线和零剩余的排除。

对给定的 $n,z$，各 $p\mid n$ 都只有第一层，独立通过且剩余非零的概率正是 $\prod_{p\mid n} g_p(z)/n$，即以 $n$ 除权重乘积。因 $D$ 在剩余度一素数上，$n$ 在剩余度大于一素数上，$D$ 与 $n$ 自动互素。将这项求和到所有 $T\le n<2T$ 且 $n$ 平方自由、仅含 $p>y,\ f_p>1$ 的整数，用[乘法函数上界 (5)](model.md)得到
$$
\sum_n \frac1n\prod_{p\mid n}g_p(z)
\ll \frac1{\log T}\prod_{\substack{y<p\le2T\\ f_p>1}}(1+g_p(z)/p)
\ll \frac{\exp(S(z))}{(\log T)^{1/6}(\log y)^{5/6}},
\tag{4}
$$
其中
$$
S(z)=\sum_{\substack{y<p\le T^{1/40}\\ f_p>1}}\frac{g_p(z)-\bar g_p}{p}.
$$
第二步用 $\bar g_p\le1$、模七五个未完全分裂类的倒数和，且 $T^{1/40}<p\le 2T$ 有界倒数和。这些截断对 $T>e^{L^3}/2$ 时一致。

## 二、带权的短球约数计数

本节用 $\mathbb E_z$ 表示对上述非零短点的均匀平均。对式 (4) 的任意两个不同素数 $p,q$，$pq\le T^{1/20}$，且 $(pq,dD)=1$。对模 $pq$ 的每个剩余类用[格点式 (3)](model.md)及式 (2)，与均匀分布的相对差为 $O(T^{-3/40})$。去原点同样满足这一界，因为每个类的主项 $\asymp R^6/(dD(pq)^6)$。投影到 $P_p,P_q$ 的剩余类仍满足这项相对误差。CRT 下均匀模型的两个权重以式 (3) 为均值且独立，故
$$
\mathbb E_z S(z)^2
\ll \sum_{p>y}\frac1{p^2}
 + T^{-3/40}\left(\sum_{p\le2T}\frac1p\right)^2
\ll 1/y .
\tag{5}
$$
对角项只用了有界性。另一方面 $T\le X$ 及 $a<2$ 给出 $\exp(S(z))\ll k^2$。于是
$$
\begin{aligned}
\mathbb E_z\,1_{A_v(z)}\exp(S(z))
&\le \Pr_z(A_v(z))+O(k^2\mathbb E_z|S(z)|)\\
&\ll F(v)+k^2/\sqrt y\ll F(v).
\end{aligned}
\tag{6}
$$
这里用了 $|e^s-1|\le |s|\max(1,e^s)$ 以及[区间约数引理](divisors.md)。无需假设 $A_v(z)$ 与筛选权重独立。式 (6) 解释为何好种子比例不趋于 1 仍容许实际平均中消去条件化的对数幂。单独对每个 $z$ 把 $g_p(z)$ 全换成 $a$ 得不到此估计。

非零短点数 $\ll R^6/(dD)$。对每个 $n$ 以通过的见证数上界存在事件，再交换 $z$ 与 $n$ 的有限和。乘式 (4)、(6) 并按[约数章式 (5)](divisors.md)合并各乘数组，固定 $d,D$ 的贡献至多
$$
\ll \frac{X uB F(B)}{dD(\log T)^{1/6}(\log y)^{5/6}} .
\tag{7}
$$

## 三、完成理想层的计数

设 $Y=X/d$。要证明
$$
\sum_{\substack{D:\ p\mid D\Rightarrow p>y,\ f_p=1\\
                 Y/D>e^{L^3}/2}}
 \frac1{D(\log(Y/D))^{1/6}}
\ll (\log y)^{-1/6}.
\tag{8}
$$
求和允许一般的 $D$ 以作上界。对 $D\le\sqrt Y$，将对数分母用 $(\log Y/2)^{1/6}$ 代替。其余倒数和至多 $\prod_{y<p\le\sqrt Y, f_p=1}(1-1/p)^{-1}\ll (\log Y/\log y)^{1/6}$，得到所需估计。

对 $D>\sqrt Y$，按 $2^j\le Y/D<2^{j+1}$ 分组。由[式 (5)](model.md)用于这类 $D$ 的指示函数及模七 Mertens 估计，任意 $Z\ge\sqrt Y$ 的计数至多
$$
\ll\frac{Z}{(\log Z)^{5/6}(\log y)^{1/6}} .
$$
取 $Z=Y/2^j$，该组在式 (8) 中至多贡献 $O\big(j^{-1/6}(\log Y)^{-5/6}(\log y)^{-1/6}\big)$。对 $1\le j\ll\log Y$ 求和即证式 (8)。

最后，$\sum_{d:\,p\mid d\Rightarrow p\le y}1/d\ll\log y$。由式 (7)、(8) 两个 $\log y$ 的分母指数正好相加为 1，得到式 (1)。这里没有把合数失守事件视作独立。将条件期望转成一张永久表上的频率，另用[跨指数的共同素数计数](README.md)。
