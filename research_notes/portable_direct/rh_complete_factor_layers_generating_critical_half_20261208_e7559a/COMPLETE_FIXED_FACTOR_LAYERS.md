# 全部固定素因子层：真实互素源、单纯形主项与边界支付

日期：2026-12-08。作者：root / EM-DIRECT-E7559A，TASK_RESEARCH。
科学前驱为 e9bc54b41c00bf6def246ab8fcdaa30d30e6338d；本轮使用恢复包中的
既有定义与证明，不重新运行前驱计算。本文是作者数学证明，不是形式化检查器结果。

## 1. 适用范围与新结论

固定 \(0<r<1\)、整数 \(j\ge2\)，令
\[
L=\log X,\quad R=\lfloor X^r\rfloor,\quad z=L/60,
\quad W=\prod_{p\le z}p.
\tag{1.1}
\]
始终保留真实源系数
\[
h_y=\sum_{m\le y}\frac{\mu(m)^2}{\varphi(m)},\qquad
h_y^{(d)}=\sum_{\substack{m\le y\\(m,d)=1}}
\frac{\mu(m)^2}{\varphi(m)},\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}
\mu(d)\frac d{\varphi(d)}h_{R/d}^{(d)}.
\tag{1.2}
\]
小于1的截断和定义为0。\(\nu(n)\) 计素因子的重数。
设 \(f\) 支撑于预先固定的 \([a,b]\subset(0,\infty)\)，
\(\|f\|_\infty+\operatorname{Var}(f)\le M\)。定义
\[
V_j(r;\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}
\left(r-\sum_{i\in S}\alpha_i\right)_+,
\tag{1.3}
\]
及
\[
c_j(r)=\frac1{j!}\int_{\substack{\alpha_i>0\\\sum_i\alpha_i=1}}
\frac{V_j(r;\alpha)}{\alpha_1\cdots\alpha_j}
\,d\alpha_1\cdots d\alpha_{j-1}.
\tag{1.4}
\]
这里使用坐标单纯形测度，而不是额外乘 \(\sqrt j\) 的欧氏超面积。

**定理1.1。** 积分(1.4)绝对收敛。对每个预先固定的 \(j,r,a,b,M\)，
\[
\boxed{
\sum_{\substack{\nu(n)=j\\(n,W)=1}}L_R(n)f(n/X)
=Xc_j(r)\int_a^b f(u)\,du+o_{j,r,a,b,M}(X).}
\tag{1.5}
\]
误差均匀于上述有界变差权族。它覆盖全部因子比例，包含具有重因子的整数。
量词是先固定 \(j\)，再令 \(X\to\infty\)。本定理没有给出随 \(X\)
增长的 \(j\) 的一致误差。

前驱只有完整 \(j=2\) 层及任意固定 \(j\) 的平衡盒。
本定理新增的是每个固定 \(j\) 的**整个**粗素因子层。

## 2. 真实内层互素条件的支付

前驱已证明
\[
h_y=\log y+c_S+O(y^{-1/4})\quad(y\ge1),\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{2.1}
\]
仅为本节的粗误差也可直接使用
\[
0\le h_y-h_y^{(d)}
\le\sum_{p\mid d}\frac1{p-1}h_{y/p}
\ll\log(2y)\sum_{p\mid d}\frac1p.
\tag{2.2}
\]
若 \(d\) 至多含 \(j\) 个素因子，且每个 \(p\mid d\) 大于 \(z\)，
则 \(d/\varphi(d)=1+O_j(\sum_{p\mid d}p^{-1})\)。因 \(L/z=60\)，
对 \(1\le y\le R\) 逐项得到
\[
\frac d{\varphi(d)}h_y^{(d)}
=\log y+c_S+O_j(y^{-1/4}+1).
\tag{2.3}
\]
这已经足以得到下面的 \(O_j(1)\) 逐源误差。
本轮 critical 分支进一步证明了更精确的局部反演
\[
\frac d{\varphi(d)}h_y^{(d)}
=\log y+c_S+\sum_{p\mid d}\frac{\log p}{p}
+O_j(y^{-1/4}),
\tag{2.4}
\]
其证明及适用的大粗素数条件见该分支。定理1.1并不依赖(2.4)的改进。

对平方自由的 \(n=p_1\cdots p_j\in[aX,bX]\)，令
\(Y=\log n\)、\(\alpha_i=\log p_i/Y\)、\(r_n=\log R/Y\)。
将(2.3)代入真实除数和，至多有 \(2^j\) 项；对 \(d\le R\)，
\((R/d)^{-1/4}\le1\)。常数 \(c_S\) 的截断交错和也有固定上界。
因此
\[
\boxed{L_R(n)=YV_j(r_n;\alpha)+O_j(1).}
\tag{2.5}
\]
这一式没有删除互素条件，也没有把同一源拆成独立随机项。
等号截断 \(d=R\) 的实际值包含在 \(O_j(1)\) 内，主项的正部在该处准确为0。

对所有 \(\nu(n)=j\) 的粗整数（允许重因子），同样的有限除数和给
\[
|L_R(n)|\ll_j L.
\tag{2.6}
\]

## 3. 最小因子相消、反射与可积性

将(1.3)按某一指标 \(i\) 是否属于 \(S\) 配对。
函数 \(u\mapsto u_+\) 的 Lipschitz 常数为1，每一对的绝对值不超过
\(\alpha_i\)。于是
\[
|V_j(r;\alpha)|\le2^{j-1}\min_i\alpha_i.
\tag{3.1}
\]
此外 \(V_j\) 对 \(r\) 是分段线性连续函数，Lipschitz 常数可取 \(2^j\)。
对 \(j\ge2\)，任意仿射函数的 \(j\) 重差分为0；
使用 \(u_+=u+(-u)_+\) 再以补集替换 \(S\)，得准确反射式
\[
\boxed{V_j(r;\alpha)=(-1)^jV_j(1-r;\alpha).}
\tag{3.2}
\]
特别地，所有奇数 \(j\ge3\) 满足 \(V_j(1/2;\alpha)=0\)。

证明可积性时，先将单纯形分成最小坐标 \(m\) 及最大坐标的位置。
最大坐标至少为 \(1/j\)，可用它消去求和约束，其倒数至多为 \(j\)。
由(3.1)，最小坐标的分母被抵消；其余 \(j-2\) 个坐标各在 \([m,1]\)。
因此对于 \(0<\delta<1/(2j)\)，
\[
\int_{\min\alpha_i\le\delta}
\frac{|V_j(r;\alpha)|}{\prod_i\alpha_i}\,d\alpha
\ll_j\int_0^\delta(1+|\log m|)^{j-2}\,dm
\ll_j\delta(1+|\log\delta|)^{j-2}.
\tag{3.3}
\]
余下的紧内部没有奇性。这证明(1.4)绝对收敛，并提供移除边界的定量费用。

## 4. 逐源误差与重因子总和

常规素数上界 \(\pi(y)\ll y/\log y\)、\(\vartheta(y)\ll y\)
可由前驱的显式普通素数定理推出；本轮另核对了 Johnston--Yang 原文。
固定 \(j\) 时，至少一个因子大于等于 \((aX)^{1/j}\)。先选它作为最后
一个素数，其余 \(j-1\) 个的积为 \(m\)；候选的总数至多
\(O_j(X/(mL))\)。将其余素数的倒数和扩大到 \(p\le bX\)，得到
\[
\#\{n\in[aX,bX]:\nu(n)=j\}
\ll_j\frac XL(1+\log L)^{j-1}.
\tag{4.1}
\]
不要求使用这个粗上界的最佳 \(\log\log X\) 次数。
因此(2.5)的 \(O_j(1)\) 逐源误差总计为 \(o_j(X)\)。

具有重因子的粗整数必被某个 \(p^2\)、\(p>z\) 整除。
由素数上界及分部求和，\(\sum_{p>z}p^{-2}\ll1/(z\log z)\)。
故即使扩大到全部整数，(2.6)也给
\[
\sum_{\substack{aX\le n\le bX\\\nu(n)=j,(n,W)=1\\n\text{非平方自由}}}
|L_R(n)|
\ll_j XL\sum_{p>z}\frac1{p^2}
\ll_j\frac X{\log z}=o_j(X).
\tag{4.2}
\]
这项只为线性尺度服务；不得拿它当作 \(o(X/L)\) 的证明。

## 5. 实际小素因子边界的统一费用

仅积分可积不够；还必须控制真实素数和的边界。
对平方自由源，按最小素数 \(p\) 及最大素数 \(q\) 排序。
由(2.5)、(3.1)，\(|YV_j|\ll_j\log p\)。
固定其余因子后，末尾最大素数计数仍有第4节的 \(O_j(X/(mL))\) 上界。
其余 \(j-2\) 个素因子均不小于 \(p\)，使用
\[
\sum_{p\le\ell\le bX}\frac1\ell
\ll1+\log\frac{\log(bX)}{\log p}
\tag{5.1}
\]
得到最小 \(\alpha_i\le\delta\) 的主项绝对总量至多
\[
\frac{C_jX}{L}
\sum_{z<p\le(bX)^\delta}\frac{\log p}{p}
\left(1+\log\frac{\log(bX)}{\log p}\right)^{j-2}.
\tag{5.2}
\]
在 \(v=\log p\) 坐标，\(\sum_{p\le e^v}\log p/p\ll v\)。
对(5.2)的递减权作分部求和；下端可产生的边界费用为
\(O_j(X(\log L)^{j-1}/L)\)，而积分至多为
\[
C_jX\int_0^{2\delta}(1+|\log u|)^{j-2}\,du.
\]
因此实际边界有
\[
\boxed{
\sum_{\substack{n\in[aX,bX],\ \nu(n)=j,\ n\text{平方自由}\\
(n,W)=1,\ \min_i\log p_i/\log n\le\delta}}
|YV_j(r_n;\alpha)|
\ll_j X\delta(1+|\log\delta|)^{j-2}+o_j(X).}
\tag{5.3}
\]
这里先固定 \(\delta>0\) 再取 \(X\to\infty\)。
\(O_j(1)\) 逐源差额另由(4.1)统一支付。
没有对 \(p\asymp\log X\) 的小素数误用大幂区间上的一致素数定理。

## 6. 固定内部的普通素数积分

现在限制 \(\min_i\alpha_i>\delta\)。所有因子至少为 \(cX^\delta\)。
对有序素数组，先固定 \(p_1,\dots,p_{j-1}\)，记它们的积为 \(m\)，
再对最后一个素数 \(q\) 作部分求和。令 \(u=mq/X\)，则素数密度为
\[
\frac{X\,du}{m\log(Xu/m)}.
\tag{6.1}
\]
置 \(\beta_i=\log p_i/L\ (i<j)\)、\(\beta_j=1-\sum_{i<j}\beta_i\)。
在固定内部，\(\log(Xu/m)=L\beta_j+O(1)\)、
\(r_n=r+O(1/L)\)。正部函数为 Lipschitz，故(2.5)的主项等于
\(LV_j(r;\beta)+O_{j,a,b}(1)\)。将它和(6.1)相乘，得到
\(X V_j(r;\beta)/(m\beta_j)\,du\) 的主项。

最后 \(j-1\) 个素数变量的倒数和，在每个固定指数区间
\([X^c,X^d]\)、\(0<c<d\) 上，由普通素数定理的部分求和收敛到
\(\int_c^d d\beta/\beta\)。其张量积于是给
\[
X\int f(u)\,du
\int_{\min\beta_i>\delta}\frac{V_j(r;\beta)}{\prod_i\beta_i}\,d\beta
+o_{j,\delta}(X)
\tag{6.2}
\]
的有序素数组和。可以先将固定内部按矩形分割，用连续函数上下逼近；
单纯形面、截断面和 \(f\) 的跳点均为零测边界。
权的有界变差范数有统一上界，最后变量的部分求和误差及矩形逼近误差
对整个 \(f\) 族均匀。冻结的显式素数定理在 \(q\ge cX^\delta\) 上的
误差小于任意固定对数幂，足以吸收外面至多 \(O_j((\log L)^{j-1})\)
的素数倒数总和。

互异因子每个真实整数恰出现 \(j!\) 次。除以 \(j!\)，再按顺序
先令 \(X\to\infty\)、后令 \(\delta\downarrow0\)，使用(3.3)、(5.3)
及(4.2)，证明(1.5)。

## 7. 回到原固定核与真实闭整数混合项

定义实际层观察
\[
A_j(x)=\sum_{\substack{\nu(n)=j\\(n,W)=1}}L_R(n)\Omega_x(n).
\]
对 \(x=Xt\)、\(1/2\le t\le2\)，权 \(f_t(u)=\Omega_t(u)\)
具有公共紧支撑 \([1/2,8]\)、统一有界变差，且
\(\int f_t(u)du=2t\log2\)。因此
\[
\boxed{A_j(Xt)/(Xt)=2\log2\,c_j(r)+o_j(1)}
\tag{7.1}
\]
在整个闭中心窗上一致成立。
普通素数组保留准确系数 \(h_R-\log p\)，所以
\[
P(Xt)/(Xt)=2\log2\,(r-1)+o(1).
\tag{7.2}
\]
对原正外窗 \(\chi\)，\(\int\chi(t)dt=3/4\)，于是连续混合项满足
\[
\boxed{2\langle P,A_j\rangle_{\chi,X}^{c}
=6(\log2)^2(r-1)c_j(r)X+o_j(X).}
\tag{7.3}
\]

本文所需的闭整数转移不必重新借用全源二阶矩估计。
固定 \(j\) 的实际源绝对总量，由(2.6)、(4.1)给
\(A_{A_j}\ll_j X(1+\log L)^{j-1}\)；素数源绝对总量 \(A_P\ll X\)。
前驱准确 Bernoulli 转移给
\[
|\langle P,A_j\rangle^{\mathbb Z}-\langle P,A_j\rangle^c|
\le\frac{73}{4X^3}A_PA_{A_j}
\ll_j\frac{(1+\log L)^{j-1}}{X}=o(X).
\tag{7.4}
\]
故(7.3)也适用于真实闭整数配对。这也适用于 \(r=1/2\)；
并未把另一截断参数的全源范数界直接移用过来。

在原已支付的 \(r=2/3\) 家族，全保留粗合数组满足
\(A(x)/x=2\log2/3+o(1)\)。对任意预先固定 \(J\ge2\)，定义
\(A_{>J}=A-\sum_{j=2}^J A_j\)，即准确保留全部 \(\nu(n)>J\) 的源。
由上式和(7.1)，
\[
A_{>J}(Xt)/(Xt)
=2\log2\left(\frac13-\sum_{j=2}^Jc_j(2/3)\right)+o_J(1).
\tag{7.5}
\]
它是实际无限剩余层的固定 \(J\) 渐近式，不是先逐点删去高层后近似。
其闭整数混合项可用前驱全源 \(O(XL)\) 二阶矩转移，或由已支付的
全合数混合项减去有限多个(7.4)，得到同样主系数。

## 8. 结果边界

系数生成函数的整函数性、绝对求和与系数尾由 generating 分支证明。
它们与(7.5)一起允许先固定 \(J\)、取实际 \(X\) 极限、最后令 \(J\to\infty\)。
把该顺序改成 \(J=J(X)\) 需要新的统一素数层误差。
本文既不将这种统一性作为既有结论，也不推出原 \(G\) 的无界负节点数量节省。
原核、整数/合数背景、真实端点与源残差均保留；这里没有新增本原公理，
也没有把这个固定轴标量观察改称为完整原生 BRC 演算。
