# 固定素因子层的真实截断抵消与四素数常数项

日期：2026-12-05（Asia/Hong_Kong）。第21轮作者分支 almost_prime_structure。
沿用 root 的 EM-DIRECT-E7559A / TASK_RESEARCH 与既有 Activity。
冻结科学前驱：Source 97615c4bf1bcb59e2fd971c5eac726e1f0537b0c。
研究保持原核、全部真实整数/合数源、普通素数、倒数权和真实端点，
在既有 P000 / Heartbeat X6 固定轴辅助标量观察内推导。

## 1. 固定对象与结论

沿用
\[
h_t=\sum_{q\le t}\frac{\mu(q)^2}{\varphi(q)},\qquad
\lambda_d=\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}\frac{\mu(k)^2}{\varphi(k)},
\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d,
\tag{1.1}
\]
其中 \(h_t=0\) 对 \(0\le t<1\)。仍取
\[
R=\lfloor X^{2/3}\rfloor,\qquad
W=\prod_{p\le(\log X)/60}p.
\tag{1.2}
\]
一个窗口内 R、W 固定。对于任一预先固定的整数 \(j\ge2\)，选择固定实数
\[
1<a_j<b_j,\qquad 2<a_j^j<b_j^j<3,
\]
并定义真正的无序、互异素因子集合
\[
\mathcal S_{j,X}
=\{p_1\cdots p_j:\ p_1<\cdots<p_j,\quad
a_jX^{1/j}<p_i\le b_jX^{1/j},\quad p_i\ {\rm prime}\}.
\tag{1.3}
\]
所有这些源属于 \((2X,3X)\)，且最终与 (1.2) 的实际 W 互素。
后一结论使用 W 的每个素因子不超过 \((\log X)/60\)；对一般
\(W\le X^w\) 的旧条件，只有另加 \(w<1/j\) 才能用相同推论。

令
\[
m=m_j=\left\lceil\frac{2j}{3}\right\rceil-1,\qquad
\delta_j=\frac23-\frac mj>0,
\]
\[
A_j=(-1)^m\binom{j-1}{m},\qquad
B_j=(-1)^m\binom{j-2}{m-1}
=\frac{m}{j-1}A_j,
\tag{1.4}
\]
\[
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{1.5}
\]
则均匀于所有 \(n\in\mathcal S_{j,X}\)，有
\[
\boxed{
L_R(n)=A_j(\log R+c_S)-B_j\log n
+O_{j,a_j,b_j}(X^{-\delta_j/4}+X^{-1/j}\log X).
}
\tag{1.6}
\]
这是包括真实内层互素条件在内的统一式。

写 \(u=n/X\)，并令 \(q_j=(2/3)A_j-B_j\)，则
\[
\boxed{
L_R(n)=q_j\log X+A_jc_S-B_j\log u
+O_{j,a_j,b_j}(X^{-\delta_j/4}+X^{-1/j}\log X).
}
\tag{1.7}
\]
把 \(\log R-(2/3)\log X=O(X^{-2/3})\) 吸收到较大的所列误差中。
三类准确系数为
\[
\begin{array}{c|c|c}
j&m&q_j\\ \hline
3s\ (s\ge1)&2s-1&
-\displaystyle\frac{\binom{3s-1}{2s-1}}{3(3s-1)}\\[2mm]
3s+1\ (s\ge1)&2s&0\\[1mm]
3s+2\ (s\ge0)&2s+1&
\displaystyle\frac{\binom{3s+1}{2s+1}}{3(3s+1)}.
\end{array}
\tag{1.8}
\]
因此 \(j\equiv0\pmod3\) 的权最终为负，\(j\equiv2\pmod3\)
的权最终为正。首项消失的 \(j\equiv1\pmod3\) 家族保留准确常数项
\[
\boxed{
L_R(n)=\binom{3s}{2s}
\left(c_S-\frac23\log(n/X)\right)+o(1)>0
\quad(j=3s+1).
}
\tag{1.9}
\]
式(1.9) 的严格正性在整个给定因子盒上一致，证明见第4节。

## 2. 内层互素条件的统一支付

前驱 arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md
第2节已经自包含证明
\[
|h_t-\log t-c_S|<5A_0t^{-1/4}\quad(t\ge1),
\]
\[
A_0=\prod_p
\left(1+\frac{p^{1/4}+p^{1/2}}{p(p-1)}\right)<\infty.
\tag{2.1}
\]
因此 \(h_t\ll1+\log_+t\) 对所有 \(t\ge0\) 成立。

若 d 是 (1.3) 中某一因子子集的乘积，记
\[
h_t^{(d)}=\sum_{\substack{k\le t\\(k,d)=1}}\frac{\mu(k)^2}{\varphi(k)}.
\]
按每个 \(p\mid d\) 支付被删项，有准确的非负上界
\[
0\le h_t-h_t^{(d)}
\le\sum_{p\mid d}\frac{h_{t/p}}{p-1}.
\tag{2.2}
\]
事实上，当 \(\mu(k)^2\ne0\) 且 \(p\mid k\) 时，\(k=p\ell\)、
\((p,\ell)=1\)，并有
\(\mu(k)^2/\varphi(k)=\mu(\ell)^2/((p-1)\varphi(\ell))\)。
去掉 \((p,\ell)=1\) 只会增加非负和；对多个 p 的并集使用上界即可。
无须对未知符号项使用概率假设。

在固定 j 的因子盒上，每个 \(p\gg X^{1/j}\)，且
\[
\frac d{\varphi(d)}=1+O_j(X^{-1/j}).
\tag{2.3}
\]
只要 \(d\le R\) 且 \(R/d\gg X^{\delta_j}\)，由 (2.1)–(2.3) 得
\[
\begin{aligned}
\lambda_d
&=\mu(d)\frac d{\varphi(d)}h_{R/d}^{(d)}\\
&=\mu(d)\{\log(R/d)+c_S\}
+O_{j,a_j,b_j}
(X^{-\delta_j/4}+X^{-1/j}\log X).
\end{aligned}
\tag{2.4}
\]
这里两类费用分别来自 h 的统一尾，以及真实互素删项和
\(d/\varphi(d)\) 前置因子。d=1 的互素费用恰为零。

对于四素数层及更高层，(2.2) 一般不为零。
因此不能沿用第20轮两、三个因子样例中
\(R/p_i<p_i\) 使内层互素自动成立的特殊步骤。

## 3. 子集截断与两项组合恒等式

设某个除数由 \(\ell\) 个素因子构成。若 \(\ell\le m_j\)，则
\[
d\le b_j^\ell X^{\ell/j}<R
\]
对充分大的 X 成立，且 \(R/d\gg X^{\delta_j}\)。
若 \(\ell\ge m_j+1\)，则 \(\ell/j\ge2/3\)。
在严格大于时幂次已经排除该除数；在等于时，因 \(a_j>1\)，有
\[
d>a_j^\ell X^{2/3}>R.
\]
故不超过 R 的真实除数，准确对应全部大小为 \(0,\ldots,m_j\) 的因子子集。
等号阈值 \(3\mid j\) 因而采用 \(m_j=2j/3-1\)。

把(2.4)按这些真实子集求和，\(\log R+c_S\) 的系数为
\[
\sum_{\ell=0}^{m}(-1)^\ell\binom j\ell
=(-1)^m\binom{j-1}{m}=A_j.
\tag{3.1}
\]
对每个固定因子 \(p_i\)，包含它的子集给
\[
\sum_{\ell=1}^{m}(-1)^\ell\binom{j-1}{\ell-1}
=(-1)^m\binom{j-2}{m-1}=B_j.
\tag{3.2}
\]
式(3.1)由 Pascal 恒等式相邻抵消得到；(3.2)把索引减1后同样得到。
所以全部因子对数以 \(-B_j\sum_i\log p_i=-B_j\log n\)
出现，即证(1.6)。求和的子集个数至多 \(2^j\)，在固定 j 下
进入所列常数；没有丢弃因子子集身份或重数。

这也解释了一般截断比例的消失机制：当一个固定 r 与当前子集大小 m
处于相同稳定截断区间时，首系数为
\[
A_{j,m}\left(r-\frac{m}{j-1}\right).
\tag{3.3}
\]
在 \(1\le m\le j-2\) 时，比例 \(r=m/(j-1)\) 确实位于
\(m<rj<m+1\) 的稳定区间，首项消失而常数项继续保留。
本文的全部算术块结论固定使用 \(r=2/3\)。

## 4. 临界类的严格正常数与四素数实例

首先给出不依赖素数对数数值查询的简单严格界：
\[
c_S>1,\qquad \log3<9/8.
\tag{4.1}
\]
从调和和与积分比较，
\(\gamma_E\ge H_6-\log7\)。
有理指数部分和
\[
\sum_{k=0}^{8}\frac{(39/20)^k}{k!}>7,
\qquad H_6=49/20
\]
给 \(\gamma_E>1/2\)。
另外 \(\log2>2/3\) 来自
\(\log2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)\)；
\(e<3\) 给 \(\log3>1\)。仅保留 (1.5) 中 p=2、3 的正项就得到
\[
c_S>\frac12+\frac12\cdot\frac23+\frac16=1.
\]
而
\(\sum_{k=0}^{4}(9/8)^k/k!>3\) 给第二个不等式。
因此对 \(2\le u\le3\)，
\[
c_S-\frac23\log u>\frac14.
\tag{4.2}
\]
这证明(1.9)的统一正性，并保留一个明确安全间隔。

特别取四个互异素因子属于
\[
\frac65X^{1/4}<p_i\le\frac54X^{1/4}.
\tag{4.3}
\]
其乘积满足
\[
\frac{1296}{625}<\frac nX\le\frac{625}{256}<\frac52<e.
\]
此时 \(m=2,\ A_4=3,\ B_4=2,\ \delta_4=1/6\)，从而
\[
\boxed{
L_R(n)=3c_S-2\log(n/X)+O(X^{-1/24}).
}
\tag{4.4}
\]
因为(4.3)中 \(\log(n/X)<1\)，主常数严格大于1。
这个完整四素数层的 \(\log X\) 首项为零；其真实源权保持正的常数量级。

## 5. 所有固定层的真实普通素数混合块

原核与第20轮正窗仍为
\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\]
\[
\chi(u)=\psi(u)-\psi(2u),\qquad
\psi(u)=
\begin{cases}
1,&u\le1,\\
1-3(u-1)^2+2(u-1)^3,&1\le u\le2,\\
0,&u\ge2.
\end{cases}
\]
记
\[
\mathcal P_X=\{p\ {\rm prime}:2X<p\le3X\},
\]
\[
K_{\chi,X}(v,w)
=\int_{X/2}^{2X}\chi(x/X)\frac{\Omega_x(v)\Omega_x(w)}{x^2}\,dx,
\]
\[
M_{j,\chi}(X)
=2\sum_{p\in\mathcal P_X}\sum_{n\in\mathcal S_{j,X}}
(h_R-\log p)L_R(n)K_{\chi,X}(p,n).
\tag{5.1}
\]
两个方向均计入。每个 n 是一个真实合数源，不把其有序分解重复计为多个源。

令
\[
\mathcal K_\chi(s,u)=XK_{\chi,X}(Xs,Xu),
\]
\[
I_j^\chi=\int_2^3\int_{[a_j,b_j]^j}
\mathcal K_\chi(s,v_1\cdots v_j)\,d\mathbf v\,ds.
\tag{5.2}
\]
前驱原核几何给
\[
\mathcal K_\chi(s,u)\ge1/72\quad(s,u\in[2,3]),
\qquad
I_j^\chi\ge(b_j-a_j)^j/72.
\tag{5.3}
\]
该函数及与因子乘积复合的函数在固定紧盒上统一有界、Lipschitz。

第20轮第5节已从 Dusart 作者论文 Theorem5.2 的普通素数
\(\vartheta\) 界导出：对固定紧区间上的统一有界、BV 函数，归一化
素数计数测度与 Lebesgue 积分的差是 \(O(1/\log X)\)。
对 j 个自由因子与一个普通素数变量逐次使用这一式，
再删除重复因子并除以准确的无序重数 \(j!\)，得到
\[
\sum_{p\in\mathcal P_X}\sum_{n\in\mathcal S_{j,X}}
K_{\chi,X}(p,n)
=\frac{j^j}{j!}\frac{X}{\log^{j+1}X}
\left(I_j^\chi+O_j(1/\log X)\right).
\tag{5.4}
\]
因子碰撞的相对费用
\(O_j(\log X/X^{1/j})=o_j(1/\log X)\) 已包含在内。
同一推导可带任一固定 Lipschitz 因子函数 \(\ell(v_1\cdots v_j)\)。
使用的是自由素数变量的有限乘积和，没有固定差或其它素数二点约束。

普通素数系数均匀为
\[
h_R-\log p=-\frac13\log X+O(1).
\tag{5.5}
\]
当 \(j\not\equiv1\pmod3\)，把(1.7)、(5.4)、(5.5)代入(5.1)，即得
\[
\boxed{
M_{j,\chi}(X)
=-\frac{2q_jj^j}{3j!}I_j^\chi
\frac{X}{\log^{j-1}X}
+O_j(X/\log^jX).
}
\tag{5.6}
\]
所以 \(j\equiv0\pmod3\) 给真实正块，
\(j\equiv2\pmod3\) 给真实负块。

当 \(j=3s+1\)，定义
\[
\ell_j(u)=A_j\left(c_S-\frac23\log u\right),\qquad
J_j^\chi=\int_2^3\int_{[a_j,b_j]^j}
\mathcal K_\chi(s,v_1\cdots v_j)\ell_j(v_1\cdots v_j)
\,d\mathbf v\,ds.
\tag{5.7}
\]
式(4.2)、(5.3)给
\[
J_j^\chi>\frac{A_j}{288}(b_j-a_j)^j>0.
\]
保留(1.9)的常数项得到
\[
\boxed{
M_{j,\chi}(X)
=-\frac{2j^j}{3j!}J_j^\chi
\frac{X}{\log^jX}
+O_j(X/\log^{j+1}X)
\quad(j\equiv1\pmod3).
}
\tag{5.8}
\]
其量级比非临界固定层多省一个 \(\log X\)，但真实符号仍为负。
权的幂次小误差乘以 \(\log X\) 后，比(5.8)所列误差更小。

对四素数盒(4.3)，有
\[
|\mathcal S_{4,X}|\sim\frac{X}{15000\log^4X},
\qquad
J_4^\chi>\frac1{11520000}.
\]
故
\[
\boxed{
M_{4,\chi}(X)
=-\frac{64}{9}J_4^\chi\frac{X}{\log^4X}
+O(X/\log^5X),
}
\tag{5.9}
\]
\[
\boxed{
\liminf_{X\to\infty}
\frac{\log^4X}{X}(-M_{4,\chi}(X))
>\frac1{1620000}.
}
\]
特别地，对于全部充分大的 X，
\[
\boxed{
M_{4,\chi}(X)<-\frac{X}{3240000\log^4X}.
}
\tag{5.10}
\]
本轮未数值认证这些最终符号的起点。

## 6. 同一真实块的闭整数观察与固定层截断

对整数 X，令 \(U_{\mathcal P}\) 与 \(V_j\) 分别是(5.1)的两个真实源和，
把积分替换为
\[
M_{j,\chi}^{\mathbb Z}(X)
=2\sum_{x\in\mathbb Z\cap[X/2,2X]}
\chi(x/X)\frac{U_{\mathcal P}(x)V_j(x)}{x^2}.
\]
冻结第20轮完整正窗双线性定理给
\[
|M_{j,\chi}^{\mathbb Z}-M_{j,\chi}|
\le\frac{73A_{\mathcal P}A_j^{\rm abs}}{2X^3},
\tag{6.1}
\]
其中 \(A_{\mathcal P}=\sum|h_R-\log p|=O(X)\)，
\(A_j^{\rm abs}=\sum_{n\in\mathcal S_{j,X}}|L_R(n)|\)。
由源数与(1.7)–(1.9)，
\[
A_j^{\rm abs}
=
\begin{cases}
O_j(X/\log^{j-1}X),&j\not\equiv1\pmod3,\\
O_j(X/\log^jX),&j\equiv1\pmod3.
\end{cases}
\]
因此闭整数的新增费用依次为
\[
\boxed{
O_j(1/(X\log^{j-1}X)),
\qquad O_j(1/(X\log^jX)).
}
\tag{6.2}
\]
式(5.6)、(5.8)和四素数严格最终上界均保留为闭整数结论。
两端外权为零，全部真实折点仍由所引用定理支付。

本结论还定位了一个具体固定层截断的限制。任给预先固定的 J，
选择固定的 \(j>J\) 且 \(3\mid j\)；存在满足(1.3)的固定因子盒。
该层的每项普通素数混合系数最终都为正。以 \(\omega(n)\)
表示 n 的不同素因子数，则
\[
2\sum_{\substack{p\ {\rm prime},\,n\ {\rm retained\ composite}\\
                  \omega(n)>J}}
\{(h_R-\log p)L_R(n)\}_+K_{\chi,X}(p,n)
\ge M_{j,\chi}(X)\gg_j\frac{X}{\log^{j-1}X}.
\tag{6.3}
\]
所以，把不超过 J 个素因子的层先单独处理，再将其余逐项取正部，
这一剩余正预算仍不可能是 \(X^{o(1)}\)。
该命题适用于这一明确的正部步骤；保持符号的跨层联合估计仍然可研究。
本文全部 j 都预先固定，误差常数依赖 j；不据此求和到随 X 增长的层数。

## 7. 新有限样例与实际成本

事前在 TASK_RECORD.md 固定
\[
X=2048,\quad R=161=\lfloor X^{2/3}\rfloor,\quad n=5005=5\cdot7\cdot11\cdot13.
\]
精确的活跃除数是1、四个单因子与六个双因子。
直接 Ramanujan 和与另一条真实除数和一致，均为
\[
L_{161}(5005)=\frac{9353385306835357}{3942339577656480}.
\]
单因子的内层互素删项分别为
\[
\frac34,\quad\frac5{12},\quad\frac1{10},\quad0.
\]
若直接删去所有内层互素条件，真实值与错误简化值的差准确为
\[
\frac{15}{16}+\frac{35}{72}+\frac{11}{100}
=\boxed{\frac{5521}{3600}}.
\]
独立枚举全部活跃子集，\(\log R+c_S\) 的系数为3，
每个 \(\log p_i\) 的系数为−2，首项确实抵消。
这个样例检查新的互素处理义务；它不是(4.3)渐近因子盒的起点认证。

保存入口 certify_fixed_factor_cancellation.py 首次执行通过。
每次执行构造161个直接试除 Möbius 值和161个直接公因数计数 totient 值，
包括13041次 totient 公因数比较；另计算161个 Ramanujan 项、
11个活跃除数项、11个子集系数项、6次因子试除和14个有理指数项。
没有旧主程序、素数对数评估、G 查询、零点查询或数值积分。
脚本按 --output 接受结果路径，内容确定且不含时间戳。
有限证书明确标记 analytic_asymptotics_machine_proved=false；
无界结论由上述证明及作者核查承担。

## 8. 科学依赖与剩余对象

直接复用的固定前驱：

- research_round20/arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md：
  第2节统一 h 尾，第4节原核几何，第5节普通素数乘积和。
- research_round20/sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md：
  全部真实源和的闭整数双线性误差。
- Dusart 作者论文 Estimates of Some Functions Over Primes without R.H.,
  arXiv:1002.0442，Theorem5.2；这里只使用上述固定乘积和推论。

本稿得到各个固定真实合数层的权、临界抵消及实际混合块的无界渐近。
整个保留源相关的次多项式正部上界仍是待解决的联合算术估计。
这些层间结果与根分支的完整半素数组分析分别保留其真实集合和贡献。
