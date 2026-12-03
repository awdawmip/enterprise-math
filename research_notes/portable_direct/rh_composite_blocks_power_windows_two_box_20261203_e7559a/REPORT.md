# 原核合数源块上界、幂次窗深计数与两连续盒实现

第17轮研究报告，2026-12-03（Asia/Hong_Kong）。

Researcher-ID：EM-DIRECT-E7559A / TASK_RESEARCH。沿用既有 Activity
RA-D2F111EA1C0D4B1DBEFBC1B4。
直接科学前驱：Enterprise Math Source
27c758e11b3d34d8da630223b6b36fbc382b5c97。

## 本轮取得的结果

本轮完成四项实质推进，并增加一项有限谱常数改进。

1. **无条件支付一整块真实合数源相关。** 对所有被一组小素数整除的活跃合数源，
   证明其完整观察能量为小量，因此这批源内部的全部非对角和正部也为小量。
   混合相关以明确比例吸收后，剩余对象是与这组小素数互素的源之间的真实双和。
2. **背景误差可以在整个无界域可求和。** 除数长度仍接近 \(X^{4/5}\)，
   同时归一化线性／平方误差有明确无界尾界，由此得到实际观察的线性负预算判据。
3. **负例满指数可以放到每个充分大的幂次窗口。** 非 RH 时，
   \([X,X^\Lambda]\) 中的深负整数和原四分之一网格深负节点分别具有完整指数
   \(\Lambda\) 与 \(\Lambda/4\)。检查窗口可以彼此分离，不再要求累计全部前缀。
4. **两连续盒正帽算法已经实际执行。** 同一 \(J=40,y=512\) 的原核观察，
   内部位置由61,709降至648，四个连续积分区间全部变窄；
   完整源取得、前缀和大整数位数成本均保留。
5. 有限高斯谱包中的全矩阵最小特征值可以换成更大的目标 Schur 补。
   这一改进仍以真实完整谱包认证为前提，本轮没有取得实际离线零点。

四份新证书的统一复算全部 **BYTE_EXACT**。数学上的无界结论由书面证明承担；
有限计算只认证所列常数、代数、有限源和数值包围。

剩余互素源相关的无界次多项式上界、实际普通素数负预算有限性和负例数量的固定幂次节省
仍未取得。原核在 \([1,10^{29}]\) 上的 \(\sqrt x/50\) 正余量
沿用第14轮及第16轮绑定的既有证据，本轮没有扩大这个有限上端。

## 一、固定对象与准确回到原道路

研究继续位于 P000 / Heartbeat X6 固定轴上的既有辅助标量观察。
普通素数、全部整数与合数背景、真实 \(1/n\) 权及实端点保持不变：

\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]

令

\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},\qquad
\lambda_d=d\sum_{j\le R/d}\frac{\mu(j)\mu(dj)}{\varphi(dj)},\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d.
\]

沿用前驱已经固定的这些经典除数权，实际观察为

\[
F_R(x)=\sum_n
\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)\Omega_x(n)
=G(x)+\Delta_R(x),
\tag{1.1}
\]

\[
\Delta_R(x)=K(x)-\sum_{d\le R}\lambda_dK(x/d),\qquad
K(x)=2x\log2-\sum_n\Omega_x(n).
\tag{1.2}
\]

所有修改都带着 (1.2) 的实际费用回到原 \(G\)。令
\(\Theta=\sup_\rho\Re\rho,\ \kappa=2\Theta-1\)。
前驱已给出绝对收敛零点展开、\(|G(x)|\le81x^\Theta\)、RH 下严格平方根正余量，
以及两侧累计能量和深例计数的完整增长指数。本轮不假设 \(\Theta\) 被取得。

## 二、小素数合数源的整块上界

### 2.1 同一权的整除限制会准确消掉低分母

前驱 Ramanujan 展开为
\(L_R(n)=\sum_{q\le R}\mu(q)c_q(n)/\varphi(q)\)。
对平方自由 \(2\le a\le R\)，定义
\(m_a(v)=\sum_{s\mid a,\ s\le v}\mu(s)\)。
将平方自由频率写成 \(st,\ s\mid a,(t,a)=1\)，
使用 \(c_{st}(am)=\varphi(s)c_t(m)\)，准确得到

\[
\boxed{
L_R(am)=
\sum_{\substack{q\le R\\(q,a)=1}}
\frac{\mu(q)}{\varphi(q)}m_a(R/q)c_q(m).
}
\tag{2.1}
\]

当 \(q\le R/a\) 时，全部 \(s\mid a\) 均已进入，其 Möbius 和为零。
这一整段低分母频率和均值频率全部消失，不需要符号随机性假设。
特别地，

\[
\boxed{
L_R(2m)=
\sum_{\substack{R/2<q\le R\\q\ {\rm odd}}}
\frac{\mu(q)}{\varphi(q)}c_q(m).
}
\tag{2.2}
\]

### 2.2 偶数块的连续和闭整数费用

对 \(2\le R<X\)，令

\[
B_2(x)=\sum_{2\mid n}L_R(n)\Omega_x(n),\qquad
\|f\|_X^2=\int_X^{2X}\frac{|f(x)|^2}{x^2}\,dx,
\]

\[
\mathfrak J_{2,R}=
\sum_{\substack{R/2<q\le R\\q\ {\rm odd}}}
\frac{\mu(q)^2q^4}{\varphi(q)^2}\prod_{p\mid q}(1-p^{-4}).
\]

对二阶周期原函数应用前驱均方引理，再代换 \(x=2y\)，得到

\[
\boxed{
\|B_2\|_X^2
\le\frac{\pi^2}{20}
\frac{X+2R^2}{X^4}\mathfrak J_{2,R}.
}
\tag{2.3}
\]

额外尺度2同时出现在系数和高频费用中。
所有活跃偶数 \(n>X>R\ge2\) 都是合数。
若 \(D_2\ge0\) 为该批源真实对角平方和，\(C_{22}\) 为其全部非对角和，则

\[
C_{22}=\|B_2\|_X^2-D_2,\qquad
\boxed{(C_{22})_+\le\|B_2\|_X^2.}
\tag{2.4}
\]

取
\[
R=\lfloor X^{4/5}/\log X\rfloor,
\tag{2.5}
\]
由 \(\mathfrak J_R<7R^3\) 得
\((C_{22})_+=O((\log X)^{-5})\)。
这是对一整块真实非对角和的上界。

### 2.3 一组小素数可以随窗口增长

令 \(1<W\le R<X\) 为平方自由整数，
\(B_W(x)=\sum_{(n,W)>1}L_R(n)\Omega_x(n)\)。
容斥给 \(B_W=-\sum_{a\mid W,a>1}\mu(a)B_a\)。
一般整除块有

\[
\|B_a\|_X^2\le\frac{\pi^2}{80}
\frac{a^2(X+aR^2)}{X^4}\mathfrak J_{a,R},\qquad
\mathfrak J_{a,R}<7\tau(a)^2R^3.
\]

平方自由 \(a\) 满足
\(\tau(a)/\sqrt a\le4/\sqrt6<2\)，并且
\(\sum_{a\mid W}a^2=W^2\prod_{p\mid W}(1+p^{-2})<(5/3)W^2\)。
三角不等式因此给

\[
\boxed{\|B_W\|_X^2<
10W^4\frac{R^3(X+R^2)}{X^4}.}
\tag{2.6}
\]

中间准确有理系数为 \((7/8)(10/3)^2=175/18<10\)。
取

\[
z_X=\frac{\log\log X}{20},\qquad
W_X=\prod_{p\le z_X}p.
\tag{2.7}
\]

由前驱有效粗界 \(\vartheta(t)\le5t\)，
\(W_X\le(\log X)^{1/4}\)，从而

\[
\boxed{\|B_{W_X}\|_X^2=O((\log X)^{-4}).}
\tag{2.8}
\]

早期空乘积取1、相应块取零；充分大 \(X\) 时 \(W_X\le R<X\) 成立。

闭整数版也已支付。先合并同位置最小公倍数源为 \(e_\ell\)，令
\(U_W=\sum|e_\ell|,\ V_W=\sum\ell|e_\ell|\)，则

\[
\left(\sum_{n=X}^{2X}\frac{B_W(n)^2}{n^2}\right)^{1/2}
\le \|B_W\|_X+\frac{4U_W}{\sqrt3X^{3/2}}
+\frac{V_W}{2\sqrt3X^{5/2}}+\frac{V_W}{8X^2}.
\tag{2.9}
\]

末项支付闭右端点。由 \(U_W<8RW,\ V_W<8R^2W^2\)，
附加项为负幂乘对数，闭整数平方费用也是 \(O((\log X)^{-4})\)。

另一安排为 \(R=\lfloor X^{4/5-\varepsilon}\rfloor\)、
\(z_X=(\varepsilon/5)\log X,\ 0<\varepsilon<3/10\)。
此时 \(W_X\le X^\varepsilon\)，连续和闭整数平方费用皆为 \(O(X^{-\varepsilon})\)。
这消耗已有幂次余量，没有突破 \(4/5\) 上端。

### 2.4 剩余候选源占比趋零，但没有固定幂次节省

模 \(W\) 周期中的保留源比例准确为 \(\varphi(W)/W\)。
一个直接的补充推论无需 Mertens 渐近：对 \(z\ge2\)，有限 Euler 乘积包含
所有 \(n\le z\) 的倒数，因此

\[
\frac W{\varphi(W)}
=\prod_{p\le z}(1-p^{-1})^{-1}
\ge\sum_{n\le z}\frac1n\ge\log z.
\]

有限容斥又给

\[
\#\{X<n<8X:(n,W)=1\}
=7X\frac{\varphi(W)}W+O(\tau(W)).
\tag{2.10}
\]

在 (2.7) 下，\(\tau(W)\le W\le(\log X)^{1/4}\)，所以候选保留源是 \(o(X)\)。
这里没有取得 \(X^{1-\delta}\) 的节省；全部普通素数仍被保留。
候选来源数也不等于实际源取得或权重计算时间。

### 2.5 混合项及剩余的真实相关

定义
\[
F_{R,W}(x)=\sum_{(n,W)=1}
\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)\Omega_x(n).
\]
全部活跃素数均大于 \(X>W\)，准确返回关系为

\[
\boxed{G=F_{R,W}+B_W-\Delta_R.}
\tag{2.11}
\]

连续和闭整数根误差满足
\(\|F_{R,W}-G\|\le\|B_W\|+\|\Delta_R\|=o(1)\)。

分解 \(D_R=D_W^{\rm bad}+D_W^{\rm good}\)，记两类内部非对角为
\(C_W^{\rm bad},C_W^{\rm good}\)，则
\((C_W^{\rm bad})_+\le\|B_W\|_X^2\)。
真实混合项 \(2\langle B_W,F_{R,W}\rangle_X\) 对任意 \(\eta>0\) 满足

\[
\begin{aligned}
C_R\le{}&(1+\eta)C_W^{\rm good}-D_W^{\rm bad}
+\eta D_W^{\rm good}\\
&+(1+\eta^{-1})\|B_W\|_X^2.
\end{aligned}
\tag{2.12}
\]

前驱由 Hooley 无条件 Lemma 2 转移得到 \(D_R=O(\log X)\)。
取 \(\eta=(\log X)^{-2}\)，便有

\[
\boxed{
(C_R)_+\le
\left(1+\frac1{\log^2X}\right)(C_{W_X}^{\rm good})_+
+O(1/\log X).
}
\tag{2.13}
\]

混合块的绝对值没有被声称无条件为 \(o(1)\)；一部分被明确吸收到右侧。
剩余对象是

\[
\boxed{
C_W^{\rm good}(X)=
2\sum_{\substack{X<m<n<8X\\(mn,W)=1}}
c_{R,m}c_{R,n}K_X(m,n),
}
\tag{2.14}
\]
\[
c_{R,n}=L_R(n)-\mathbf1_{n\text{ prime}}\log n,\qquad
K_X(m,n)=\int_X^{2X}\frac{\Omega_x(m)\Omega_x(n)}{x^2}\,dx.
\]

由保留的全部素数对角、\(L_R(p)=h_R\)、\(h_R/\log X\to4/5\)，
及前驱平方核分部积分，

\[
D_W^{\rm good}(X)\ge(d/25+o(1))\log X,\qquad
d=(12-16\log2)\log2>0.
\tag{2.15}
\]

所以二幂窗口上

\[
\boxed{\mathrm{RH}
\iff(C_{W_X}^{\rm good}(2^k))_+=2^{o(k)}
\iff C_{W_X}^{\rm good}(2^k)\le0\ \text{最终}.}
\tag{2.16}
\]

次多项式在这里指对每个 \(\epsilon>0\) 都有 \(O(2^{\epsilon k})\) 上界，允许零值。
(2.16) 是尚未关闭的接口。完整证明见
arithmetic/SMALL_PRIME_COMPOSITE_BLOCKS_AND_ROUGH_CORRELATIONS.md。

## 三、可求和背景误差与线性负预算

### 3.1 全部归一化矩的指数

非 RH 时，对任意固定 \(p>0\)，两侧分别有

\[
\boxed{
\lim_{B\to\infty}
\frac{\log(1+\sum_{n\le B}G(n)_\pm^p/n^{1+p/2})}{\log B}
=p(\Theta-1/2).
}
\tag{3.1}
\]

上界来自点态增长。下界固定 \(1/2<a<\Theta\)，取已有完整计数指数1的
\(\pm G(n)>n^a\) 深点。令 \(r=p(a-1/2)>0\)：
\(r\le1\) 时每点权至少 \(B^{r-1}\)；
\(r>1\) 时排序并用 \(n_j\ge j\)，总贡献至少 \(D(B)^r/r\)。
最后令 \(a\uparrow\Theta\)。

若实际观察 \(H_k=G+e_k\) 满足

\[
\sum_{k\ge1}\sum_{n=2^k}^{2^{k+1}}
\frac{|e_k(n)|^p}{n^{1+p/2}}<\infty,
\tag{3.2}
\]

则 \(p\ge1\) 用带权范数三角不等式，\(p<1\) 用
\(|u^p-v^p|\le|u-v|^p\)，得到

\[
\boxed{\mathrm{RH}\iff
\sum_{k\ge1}\sum_{n=2^k}^{2^{k+1}}
\frac{H_k(n)_-^p}{n^{1+p/2}}<\infty.}
\tag{3.3}
\]

非 RH 时完整指数仍为 \(p(\Theta-1/2)\)。
闭窗端点按出现次数计入，每个整数至多出现两次。

### 3.2 接近临界幂次的长度安排

对 \(0<p\le2\)，由
\(\nu_k^2=\sum_{n=X}^{2X}|e_k(n)|^2/n^2\) 和 Hölder，

\[
\sum_{n=X}^{2X}\frac{|e_k(n)|^p}{n^{1+p/2}}
\le\nu_k^p\left(\sum_{n=X}^{2X}\frac1n\right)^{1-p/2}.
\]

\(X=2^k,k\ge2\) 时闭调和和小于1。前驱除数背景费用可放宽为

\[
\nu_{k,R}\le
\frac{R^{5/2}}{X^2}+\frac{R^{3/2}}{X^{3/2}}
+\frac{22R}{X^{3/2}}
+\frac{3R^2}{X^{5/2}}+\frac{9R^2}{8X^2}.
\tag{3.4}
\]

因此
\[
R_k\le X_k^{4/5}/k^\alpha,\qquad
\boxed{\alpha>\frac2{5p}}
\tag{3.5}
\]
使背景误差总 \(p\) 预算有限。临界 \(\alpha=2/(5p)\) 可从 \(k\ge2\) 起
再除以 \((\log k)^\beta,\ \beta>2/(5p)\)。
这是当前支付式的级数阈值，不排除实际背景还有额外相消。

线性预算允许接近 \(X^{4/5}/(\log X)^{2/5+\epsilon}\) 的长度；
平方预算允许接近 \(X^{4/5}/(\log X)^{1/5+\epsilon}\) 的长度。

### 3.3 两个整数家族及明确无界尾界

对 \(p=1,2\)，取

\[
m_k^{(p)}=\lceil k^{1/(2p)}\rceil,\qquad
R_k^{(p)}=\max\left\{1,\left\lfloor
\frac{2^{\lfloor4k/5\rfloor}}{m_k^{(p)}}\right\rfloor\right\}.
\tag{3.6}
\]

它们分别与 \(X^{4/5}/\sqrt{\log X}\)、
\(X^{4/5}/(\log X)^{1/4}\) 同阶。
利用 \(2^{-3/10}<7/8\)，
\(\nu_{k,R_k^{(p)}}\le k^{-5/(4p)}+(217/8)(7/8)^k\)。
每个整数 \(K\ge2\) 都有

\[
\boxed{
\sum_{k\ge K}\sum_{n=2^k}^{2^{k+1}}
\frac{|\Delta_{R_k^{(1)}}(n)|}{n^{3/2}}
\le4(K-1)^{-1/4}+217(7/8)^K,
}
\tag{3.7}
\]

\[
\boxed{
\sum_{k\ge K}\sum_{n=2^k}^{2^{k+1}}
\frac{|\Delta_{R_k^{(2)}}(n)|^2}{n^2}
\le8(K-1)^{-1/4}+\frac{94178}{15}(49/64)^K.
}
\tag{3.8}
\]

故两个实际观察接口为

\[
\boxed{\mathrm{RH}\iff
\sum_{k\ge1}\sum_{n=2^k}^{2^{k+1}}
\frac{F_{R_k^{(1)}}(n)_-}{n^{3/2}}<\infty,}
\tag{3.9}
\]
\[
\boxed{\mathrm{RH}\iff
\sum_{k\ge1}\sum_{n=2^k}^{2^{k+1}}
\frac{F_{R_k^{(2)}}(n)_-^2}{n^2}<\infty.}
\tag{3.10}
\]

(3.7)、(3.8) 已无条件支付背景误差；
(3.9)、(3.10) 中实际负预算的有限性仍未取得。
它们使用全部闭整数权，不能自动转成稀疏帽权费用。
完整证明和有限证书见 SUMMABLE_ERRORS_AND_LINEAR_NEGATIVE_BUDGETS.md
及 summable_background_certificate.json。

### 3.4 两项新结果可以同时使用

可求和家族也允许移去一组增长的小素数合数源。这里取 \(0<p\le2\)，
并沿用 W 平方自由且 \(W\le R<X\) 的条件。一般地，若
\(R\ll X^{4/5}/(\log X)^\alpha\)、
\(W\ll(\log X)^b\)，(2.6) 给主要根费用
\[
\|B_W\|_X=O((\log X)^{\,2b-5\alpha/2}).
\]
闭整数附加费用仍为负幂乘对数。因此只需
\[
\boxed{p(5\alpha/2-2b)>1}
\tag{3.11}
\]
即可让这一整块移除误差的归一化 \(p\) 预算也在全部窗口可求和。

对 (3.6) 的 \(p=1,2\)，具体令
\[
W_k^{(p)}=\prod_{q\le(\log k)/(50p)}q,\qquad
W_k^{(p)}\le k^{1/(10p)}.
\tag{3.12}
\]
其中 q 遍历素数。
有限早窗若尚不满足 \(W\le R\)，改取 \(W=1\)。
主根费用不超过常数乘
\(k^{1/(5p)-5/(4p)}=k^{-21/(20p)}\)，
其 \(p\) 次幂为可求和的 \(k^{-21/20}\)；
其余闭整数费用指数下降。结合 (3.2)，(3.9)、(3.10) 中的
\(F_{R_k^{(p)}}\) 可进一步换成 \(F_{R_k^{(p)},W_k^{(p)}}\)。
原背景由 (2.11) 完整支付，所有活跃普通素数仍然保留。

这一推论的依据是本节的级数估计；没有为该极慢增长的特定 \(W_k\)
另做巨大有限计算，也没有取得其实际负预算上界。

## 四、每个充分大的幂次窗口都保留深例

### 4.1 逐幂次窗的完整指数

固定 \(\Lambda>1\)。整数标签取 \(X\le n\le X^\Lambda\)；
稀疏标签取原四分之一网格中完全包含于此区间的闭二幂窗口。
令 \(\alpha=1\) 表示整数、\(\alpha=1/4\) 表示稀疏节点。
非 RH 时，两侧分别有

\[
\boxed{\#\{\ell:\ \pm G(y_\ell)>c\,y_\ell^a\}
=X^{\Lambda\alpha+o(1)}
\quad(a<\Theta,\ c>0),}
\tag{4.1}
\]

\[
\boxed{\#\{\ell:\ \pm G(y_\ell)>c\,X^a\}
=X^{\Lambda\alpha+o(1)}
\quad(a<\Lambda\Theta,\ c>0).}
\tag{4.2}
\]

这对每个充分大的实数 \(X\) 成立。
前驱的完整累计极限保证上端质量指数为 \(\Lambda\alpha\)；
删除任何 \(X^s,\ s<\Lambda\) 前缀都只删去严格较低指数。
窗口单侧能量和上述深层能量也都有完整指数 \(\Lambda\kappa\)。

超过边界 \(a>\Theta\) 或 \(a>\Lambda\Theta\) 时深例最终为零。
非 RH 且 \(\Theta\) 未取得时，由绝对收敛展开 \(G(y)=o(y^\Theta)\)，
临界等号处也最终为空；若 \(\Theta\) 被取得，临界行为还需实际幅度信息。
本结论不等于每个单独二幂窗都含满指数深例，也不声称正自然密度。

### 4.2 误差的严格幂次门槛

实际观察 \(H_X=G+e_X\)，使用整数权或原准确帽权。
若

\[
V_X^2=\sum_\ell w_\ell|e_X(\ell)|^2=O(X^v),
\qquad\boxed{v<\Lambda\kappa,}
\tag{4.3}
\]

则非 RH 下 (4.1)、(4.2) 和深层能量指数全部保留。
证明选真值更深的 \(2y^b\) 标签，
\(b>\max\{a,1/2,(1+v/\Lambda)/2\}\)，并删除早段；
每个被误差毁掉的标签至少支付 \(y^{2b-1-\alpha}/16\)。
递增权与递减权分别放在正确端点，便得到严格计数指数差。

单独以 \(o(X^{\Lambda\kappa})\) 代替 (4.3) 不够：
在任意误差类中可取 \(H_X=0,e_X=-G\)，抹去全部观察；
其费用有指数 \(\Lambda\kappa\)，而最右实部未取得时甚至为 little-o。
这说明无结构误差类的边界，不是实际除数修正会发生这种行为。

### 4.3 检查窗之间可以留下任意大空档

预先固定任意 \(X_j\to\infty\)，保持固定 \(\Lambda>1\)，有

\[
\boxed{\mathrm{RH}\iff
\exists\,\delta\in(0,\Lambda\alpha):
\#\{\ell\in[X_j,X_j^\Lambda]:G(y_\ell)<0\}
\le X_j^{\Lambda\alpha-\delta}
\quad\text{对无穷多个 }j.}
\tag{4.4}
\]

网格标签按第4.1节取完整闭窗口。
RH 下负例最终为零；非 RH 下每个充分大幂次窗都有满指数。
所以 (4.4) 不要求把检查窗之间的空档累计进预算。
例如可预定 \(X_j=2^{2^{2^j}}\)，只检查 \([X_j,X_j^2]\)。
本轮没有声称实际窗口已满足节省。

若逐二幂窗实际误差平方费用为 \(O(Y^{-\eta})\)，\(\eta>0\)，
同一接口可用于实际负观察或已付宽度的区间下端不大于零，
RH 方向允许 \(0<\delta<\Lambda\min\{\eta,\alpha\}\)。
实际除数误差 \(R=Y^{4/5-\varepsilon}\) 可在整数版取 \(\eta=5\varepsilon\)；
稀疏版仍须单独取得帽权误差。

完整证明及74组精确参数检查见
spectral/POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md。

## 五、有限谱包中的目标 Schur 补

前驱高斯证明的有限不同指数 \(f_j(v)=e^{z_jv}\) 具有正定 Gram 矩阵
\(\mathsf G_{ij}=\int_0^1\overline{f_i(v)}f_j(v)\,dv\)。
对目标索引 \(c\)，配方给最优常数

\[
\lambda_c^{\rm tar}=\frac1{(\mathsf G^{-1})_{cc}}
=\mathsf G_{cc}-\mathsf G_{cJ}\mathsf G_{JJ}^{-1}\mathsf G_{Jc},
\quad J=\mathcal P\setminus\{c\},
\]
\[
\boxed{\int_0^1\left|\sum_jC_je^{z_jv}\right|^2dv
\ge\lambda_c^{\rm tar}|C_c|^2,\qquad
\lambda_c^{\rm tar}\ge\lambda_{\min}(\mathsf G).}
\tag{5.1}
\]

前驱条件常数可改为
\(B_c=\min\{1,|A_{\rho_c}|\sqrt{\lambda_c^{\rm tar}}\}\)，
所有后续高斯阈值不会变差。若实际目标零点已认证在
\(1/2<b_0\le\beta_c\le b_1<1,\ |\gamma_c|\le T\)，则

\[
|A_{\rho_c}|\ge
\frac{(2^{b_0}-1)(2-2^{b_1})}{T^2+1}.
\tag{5.2}
\]

完整谱包、零点定位及有限高度内最大实部的前提仍须成立。
本轮有理 \(2\times2\) 例子只核验配方和比较方向，不是实际 ζ 谱包。
详见 spectral/TARGETED_GRAM_CERTIFICATE.md。

## 六、两连续盒正帽模块的实际执行

### 6.1 完整积分与误差

沿用
\(r_j=1+1/[4j(j+1)],\ h_j=\log r_j,\ U_J=\sum h_jV_j,\ R_J=\prod r_j\)。
对 \(I\subset[y,yR_J]\)，认证根测度积分

\[
\mathscr W_J(y;I)
=\mathbb E[G(ye^{U_J})\mathbf1_I(ye^{U_J})].
\tag{6.1}
\]

截断区间不除以其概率。均匀变量只定义确定正平均。
保留前两个盒连续积分，其余 \(J-2\) 盒用保持条件均值的正帽权格化。
截断端点即使跳跃，两盒后仍满足
\(\operatorname{Lip}(H_I')\le4H/(h_1h_2)\)；
独立量化方差相加，故

\[
E_{\rm hat}\le\frac{(J-2)H}{2h_1h_2}\Delta^2.
\tag{6.2}
\]

另付44位盒宽近似、96位指数坐标和数值区间费用。
连续部分使用中心化前缀
\(\Phi_0(v)=\int_y^vG(z)dz/z\)、
\(\Phi_1(v)=\int_y^vG(z)\log(z/y)dz/z\)，
每个两盒值由四项准确查询取得。

### 6.2 同一高层观察的比较

对 \(J=40,y=512\)，目标宽度为 \(1/500\)，选得 \(\Delta=1/8192\)。
记 \(b=512R_{40},W=b-512\)。

| 物理区间 | 认证下端 | 认证上端 |
|---|---:|---:|
| \([512,b]\) | 14.2968897220524758840899541 | 14.2987810439528076788005000 |
| \([512,512+W/2]\) | 7.4235161755072963494445736 | 7.4254074974076281441467838 |
| \([512+W/4,512+3W/4]\) | 12.9470613686300652379494050 | 12.9489526905303970326546800 |
| \([b-W/8,b]\) | 0.0005489044012464259631922 | 0.0024402263015782206759191 |

四个新区间均严格窄于第16轮同一积分；最后一个旧区间跨零，新下端已正。

| 高层成本项 | 前驱一阶格化 | 本轮两盒正帽 |
|---|---:|---:|
| 内部位置数 | 61,709 | 648 |
| 整数系数更新 | 2,316,697 | 21,120 |
| 归一化整数位数 | 317 | 2,416 |
| 高层子集展开项 | 0 | 0 |

格数缩减超过95.22倍，大整数位数增加；没有声称等比例运行加速。
高层另有544个原核仿射段、545对边界前缀及2,575个额外缓存点。
完整源前缀仍到2592，包含377个普通素数。
76,150次加法、14,731次减法和76,779次乘法只统计帽权卷积阶段，
不是整个程序所有整数运算。

高层绝对耦合费用分别为
\(E_{\rm width}<2.721641694222\times10^{-10}\)、
\(E_{\rm hat}<0.000945660678001728\)、
\(E_{\rm coordinate}<4.4\times10^{-24}\)；
内部源和前缀区间宽度另行保留。

### 6.3 独立低层核验与返回程序

\(J=2,3,y=16\) 各有四个连续参考。
\(J=3\) 使用独立8项连续截断平方密度积分，
不使用新帽权或新前缀；8个参考区间全部被新模块区间完整包含。

同一模块接入合成函数 \(g(t)=|t-1160|-80\)：
原根平均认证小于 \(-32\)，经过8层、16次子区间积分，
返回整数1159，准确值 \(-79\)。
它验证未归一化返回流程，不是实际素数 \(G\) 的负例。

审读修复了固定精度边界：当请求宽度低于固定44位盒宽费用时，
单纯细化格宽原会无限循环。当前实现先明确拒绝；
\(y=16,J=3,\epsilon=10^{-30}\) 的验收确认在新格和指数构造前退出。
修复前后正常积分、前缀、成本和返回字段的规范摘要一致。

详见 sampling/TWO_BOX_HAT_IMPLEMENTATION.md 与 sampling/VALIDATION.md。

## 七、文献适用范围与统一核验

Hooley 的作者论文 *On the Barban–Davenport–Halberstam theorem: XIII*，
Acta Arithmetica 94 (2000)，Lemma 2（p.66），无条件给

\[
\sum_{n\le t}L_R(n)^2=t h_R+O(t\sqrt{\log t}),\qquad
1\le R\le t\exp(-(\log t)^{3/5}).
\]

同一权的对应及原核转移已存于第16轮，本轮重核作者条款。
隐含常数和渐近起点没有被数值认证。
原文：<https://matwbn.icm.edu.pl/ksiazki/aa/aa94/aa9414.pdf>。

Walker 的 *Correlations of sieve weights and distributions of zeros*，
arXiv:2101.04418v2，Proposition 1.2 的无条件非零位移误差
\(O_\epsilon(\min\{R^2,X^{47/74+\epsilon}R^{53/74}\})\)
不能直接支付 \(R\approx X^{4/5}\) 的完整双和。
其 Proposition 1.3 的更强对角条款明确假设 RH，本轮未作无条件输入。
原文：<https://arxiv.org/pdf/2101.04418>。

统一入口 replay.py 核对12份固定前驱文件，在临时目录重生4份新证书，
全部 BYTE_EXACT；前驱主程序执行次数为零。

| 分支 | 单份新证书的核验范围 |
|---|---|
| 合数源块 | 42个均值、2,276个限制恒等式、218个低分母消失、6个完整离散窗、1,485个直接无序 Gram 对 |
| 可求和背景 | 24个家族窗口、13组准确权、7个无界尾表达式起点；μ/φ 筛至256 |
| 幂次窗与目标 Gram | 74组精确有理参数、121个有理二元向量；没有实际零点输入 |
| 两盒积分 | 1次完整源筛；3个新前缀共1,645段；29个积分；45,800个两盒值；1,939条有限对数级数、3条有限指数级数 |

合数源最大有限例 \(X=256,R=64,W=30\)，闭整数能量约0.00997230448017312，
对角约0.35582862143885470，非对角约−0.34585631695868158，
均以精确有理数直接检查 \(C=E-D\)。
没有使用新素数对数，这个有限例也不替代无界证明。

统一复算是初次生成之外的额外执行。两盒分支修复前后各执行过一次新程序，
之后又进入统一复算，各次完整源费用均承认。
作者交叉核对另检查82个独立限制恒等式、一个完整离散 Gram 例、
54组直接帽权积分、4个朴素卷积前缀及7个合成函数两盒查询；
这些不是又一次实际高层原 \(G\) 重放。

## 八、接续对象与证据状态

现在最集中的对象是：

1. (2.14) 互素源真实非对角正部的次多项式上界；
2. (3.9) 或 (3.10) 实际负预算的有限性；
3. (4.4) 预定稀疏幂次检查窗中的真实负例幂次节省；
4. 两盒模块的完整源取得与外层标签构造成本。

原实际中粗层帽混合亏缺和真实骨架锚点仍开放。
本轮为书面证明、作者团队交叉核查与有限复算；
没有新 formal Result 或独立 Review。
历史 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 状态不变。
Source、既有 Activity 检查点和全局 journal 的实际发布证据记录于交付包
PUBLICATION_RECEIPTS.json。

## 文件入口

在完整包根运行：

~~~bash
python3 replay.py
~~~

仅取得本轮源码时：

~~~bash
python3 replay.py --previous /absolute/path/to/riemann_lattice_fifth_diagonal_gaussian_limits_20261203
~~~

previous/ 完整保留第16轮511份文件和嵌套前驱。
REPLAY_DEPENDENCIES.json 固定直接依赖，REPLAY_RESULT.json 保存本轮统一结果，
SOURCE_MANIFEST.json 与 PACKAGE_MANIFEST.json 分别记录科学文件和交付内容。
