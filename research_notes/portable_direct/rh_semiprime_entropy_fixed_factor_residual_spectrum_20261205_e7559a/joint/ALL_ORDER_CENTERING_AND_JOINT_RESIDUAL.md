# 原素数组的全对数阶展开与保留符号的联合残差

作者分支：joint_residual。日期：2026-12-05。
冻结科学输入：第20轮 Source 97615c4bf1bcb59e2fd971c5eac726e1f0537b0c。
沿用原固定核和实际 R、W 家族，研究既有 Heartbeat X6 固定轴上的辅助标量观察。
普通素数、保留合数、真实端点及每个源的系数保留。
本文的有限阶中心化是准确加减同一个已声明函数，不删去任何真实源。

## 1. 对象及结果

令 b=log2、r=2/3、L=log X，固定
\[
R=\lfloor X^{2/3}\rfloor,\qquad
W=\prod_{p\le L/60}p\le X^{1/12}.
\]
每个窗口内 R、W 固定。使用第20轮准确分组
\[
P(x)=\sum_p(h_R-\log p)\Omega_x(p),\qquad
A(x)=\sum_{\substack{n\ {\rm composite}\\(n,W)=1}}L_R(n)\Omega_x(n),
\quad F=P+A.
\tag{1.1}
\]
沿用同一个正外窗 chi=psi(t)-psi(2t)，其支撑为[1/2,2]，
\(\int\chi(t)dt=3/4\)，并且 chi(t)>=1/2 在[1,3/2]上成立。
记
\[
\langle U,V\rangle_X=\int_{X/2}^{2X}\chi(x/X)U(x)V(x)x^{-2}dx,
\qquad E_X(U)=\langle U,U\rangle_X.
\tag{1.2}
\]
本文证明以下实际结果。

1. 原普通素数组有对任意固定阶一致的完整倒数对数展开；系数由原核的
   明确对数矩给出，实际普通素数误差由一个已核作者定理支付。
2. 同一完整 PP、PC、CC 分组在所有固定倒数对数阶分别保持+1、-2、+1
   的共同展开，实际 F 的能量有显式的经典 PNT 误差上界。
3. 每个固定有限阶中心化以后，素数组与合数组各自仍有严格正的
   \(J_N X/\log^{2N+2}X\) 能量；两者混合项有相反的两倍主项。
   因此将这些余量先分开取非负预算，仍不足以取得次多项式总预算。
4. 精确投影把真正尚需控制的联合残差分成幅值误差与正交误差两项；
   两项都保留，且给出已证的无条件上界及 RH 所需尺度。

## 2. 全实源区间上的一个明确算术误差

本节唯一新外部输入来自 Johnston--Yang 作者论文
*Some explicit estimates for the error term in the prime number theorem*,
arXiv:2204.01980v2，Corollary1.2及Table1第一行。其结论为
\[
|\vartheta(y)-y|
\le9.40y(\log y)^{1.515}
e^{-0.8274\sqrt{\log y}}\qquad(y\ge2).
\tag{2.1}
\]
原文的第一行是 A=9.39，推论取 A1=A+0.01；阈值为log y>=log2。
本文使用此已发表输入，不对 PNT 常数作新的最优性声明。

当 X>=4，定义
\[
\epsilon_X=9.40\{\log(8X)\}^{1.515}
e^{-0.8274\sqrt{\log(X/2)}}.
\tag{2.2}
\]
则对整个真实活跃源区间 \(X/2\le y\le8X\)，
\(|\vartheta(y)-y|\le y\epsilon_X\)。这是分别取两个正因子的
安全端点，不依赖误差函数的单调性。

写
\[
\omega(v)=\Omega_1(v),\qquad
P_1(x)=\sum_p\Omega_x(p)\log p,\quad P_0(x)=\sum_p\Omega_x(p).
\]
准确积分和原核导数给
\[
\int_x^{4x}\Omega_x(y)dy=2bx,\qquad
\int_x^{4x}y|\partial_y\Omega_x(y)|dy=6bx.
\tag{2.3}
\]
核在x、4x处为0且在2x处连续，因此对 Stieltjes 积分分部积分有
\[
\left|\frac{P_1(x)}x-2b\right|\le6b\epsilon_X.
\tag{2.4}
\]
同样，对 \(\Omega_x(y)/\log y\) 使用乘积导数，令
\(\ell_X=\log(X/2)>0\)，得到均匀于 \(x\in[X/2,2X]\) 的
\[
\left|\frac{P_0(x)}x-
\int_1^4\frac{\omega(v)}{\log x+\log v}dv\right|
\le\epsilon_X\left(\frac{6b}{\ell_X}+
\frac{2b}{\ell_X^2}\right).
\tag{2.5}
\]
于是实际普通素数组满足一个保留准确 h_R 的有限参数式：
\[
\mathcal B_X(t)=h_R\int_1^4
\frac{\omega(v)}{L+\log t+\log v}dv-2b,
\tag{2.6}
\]
\[
\boxed{\left|\frac{P(Xt)}{Xt}-\mathcal B_X(t)\right|
\le\Xi_X:=\epsilon_X\left[
6b+h_R\left(\frac{6b}{\ell_X}+\frac{2b}{\ell_X^2}\right)\right].}
\tag{2.7}
\]
定义 \(c_S=\gamma_E+\sum_p\log p/[p(p-1)]\)。第20轮自包含一致证明给
\(h_R=\log R+c_S+O(R^{-1/4})\)，故 \(h_R=O(L)\) 且
\(\Xi_X=O(\epsilon_X)\)。

原完整整数背景满足 \(|Z(x)-2bx|\le2\)。再使用第20轮已付的
\(|F(x)-G(x)|<5R^2W^2/x\)，得到整个扩展观察窗上的明确界
\[
\boxed{\left|\frac{F(Xt)}{Xt}\right|\le\eta_X,
\quad\eta_X:=6b\epsilon_X+4/X+20X^{-1/2}.}
\tag{2.8}
\]
该式适用于全部参数关系与 F 的完整分组成立的 X；例如X>=16并保留
上述 W<=X^(1/12) 已足够保证活跃素数大于R、W。
因此无需丢弃任何异源符号就有
\[
\boxed{E_X(F)\le\frac34X\eta_X^2.}
\tag{2.9}
\]
特别地 \(\eta_X=O(L^{1.515}e^{-0.8274\sqrt L})\)，
对每个固定整数 m>0 都有 \(\eta_X=O_m(L^{-m})\)。
(2.9)是所引用经典 PNT 误差在当前真实源及原核中的完整支付，
仍为 \(X^{1-o(1)}\) 上界，而非目标 \(X^{o(1)}\)。

## 3. 原核对数矩和全部固定阶系数

定义
\[
\mu_j(s)=\int_1^4\omega(v)(s+\log v)^j dv.
\tag{3.1}
\]
它是s的j次多项式，最高项系数 \(\mu_0=2b\)。
全部固定矩由同一个准确生成函数给出：
\[
\boxed{M(z)=\int_1^4\omega(v)v^z dv
=\frac{2(2^z-1)(2^{z+1}-1)}{z(z+1)}.}
\tag{3.2}
\]
z=0,-1处取可去奇点的延拓。积分原来的两个核段即证(3.2)。
例如
\[
\mu_0=2b,\quad
\mu_1(0)=5b^2-2b,\quad
\mu_2(0)=\frac{26}3b^3-10b^2+4b.
\tag{3.3}
\]

令
\[
p_0=(r-1)\mu_0=-\frac23b,
\qquad
p_j(t)=(-1)^{j-1}\{c_S\mu_{j-1}(\log t)-r\mu_j(\log t)\}
\quad(j\ge1).
\tag{3.4}
\]
特别地
\[
p_1(t)=2b\left[c_S-\frac23\left\{\log t+\frac52b-1\right\}\right].
\tag{3.5}
\]
每个 p_j 都是log t的j次非零多项式，最高项为
\((-1)^jr\mu_0(\log t)^j\)。

**定理3.1。** 对每个预先固定的整数 N>=0，一致于 \(1/2\le t\le2\)，
\[
\boxed{\frac{P(Xt)}{Xt}
=\sum_{j=0}^N\frac{p_j(t)}{L^j}+O_N(L^{-N-1}).}
\tag{3.6}
\]
为了后续平方，特别使用展开到N+1阶的形式。

证明：令 u=log t+log v，于是|u|<=3b=:M0。
先用准确代数
\[
\frac{rL+c_S}{L+u}-1
=(r-1)+\frac{c_S-ru}{L+u}.
\]
对末项使用有限几何恒等式，其N项截断余项准确为
\[
\frac{(-1)^N(c_S-ru)u^N}{L^N(L+u)}.
\tag{3.7}
\]
当L>M0时，积分后的绝对尾不超过
\[
T_{N,X}:=\frac{\mu_0(|c_S|+rM0)M0^N}{L^N(L-M0)}.
\tag{3.8}
\]
令 \(\delta_{h,X}=|h_R-rL-c_S|=O(X^{-1/6})\)。与(2.7)合并有
\[
\boxed{\left|\frac{P(Xt)}{Xt}-\sum_{j=0}^N\frac{p_j(t)}{L^j}\right|
\le T_{N,X}+\Xi_X+\frac{\mu_0\delta_{h,X}}{L-b}.}
\tag{3.9}
\]
最后两项对每个固定N均为更高阶小量，遂得(3.6)。证毕。

## 4. 全混合块抵消到所有固定对数阶

由F=P+A准确有
\[
E_X(A)-E_X(P)=-2\langle P,F\rangle_X+E_X(F),
\]
\[
M_{{\rm pc},X}+2E_X(P)=2\langle P,F\rangle_X.
\tag{4.1}
\]
(3.6)给 \(E_X(P)\sim qX\)，其中 \(q=b^2/3>0\)。
结合(2.8)，得到实际的
\[
E_X(A)-E_X(P)=O(X\eta_X),\qquad
M_{{\rm pc},X}+2E_X(P)=O(X\eta_X).
\tag{4.2}
\]
令
\[
e_m=\sum_{a+b=m}\int_{1/2}^2\chi(t)p_a(t)p_b(t)dt.
\]
对每个固定N，
\[
E_X(P)=X\sum_{m=0}^N e_mL^{-m}+O_N(XL^{-N-1}),
\tag{4.3}
\]
且E_X(A)、M_pc分别具有同一展开的+1、-2倍；e0=q。
源对角为O(logX)，也小于任何固定阶的XL^(-N)，故完整PP、PC、CC
非对角组亦然。于是第20轮的+1,-2,+1线性主项关系，延伸到全部固定
倒数对数阶；最终真正总能量仍是准确的(2.9)。

## 5. 固定有限阶中心化后，真实余量仍需联合抵消

对固定N>=0定义明确的共同中心
\[
H_{N,X}(x)=x\sum_{j=0}^N p_j(x/X)L^{-j},
\]
并定义准确保留的两组余量
\[
P_N=P-H_{N,X},\qquad A_N=A+H_{N,X}.
\tag{5.1}
\]
因此 \(P_N+A_N=F\)，全部实际源数据均保留。

**定理5.1。** 令
\[
J_N=\int_{1/2}^2\chi(t)p_{N+1}(t)^2dt.
\tag{5.2}
\]
则J_N>0，并有无条件的真实余量渐近
\[
\boxed{E_X(P_N)=\frac{X}{L^{2N+2}}\{J_N+O_N(L^{-1})\},}
\tag{5.3}
\]
\[
\boxed{E_X(A_N)=\frac{X}{L^{2N+2}}\{J_N+O_N(L^{-1})\},}
\tag{5.4}
\]
\[
\boxed{2\langle P_N,A_N\rangle_X
=-\frac{2X}{L^{2N+2}}\{J_N+O_N(L^{-1})\}.}
\tag{5.5}
\]

证明：由(3.6)多取一阶，P_N(Xt)/(Xt)=p_(N+1)(t)L^(-N-1)
+O_N(L^(-N-2))一致成立。(5.3)随即由变量代换x=Xt取得。
p_(N+1)为非零多项式，chi在内部严格为正，故J_N>0。
又由A_N=F-P_N与(2.8)，F的贡献可以取任意固定高对数阶，
从而给出(5.4)、(5.5)。证毕。

此正系数还具有一个独立于c_S的明确解析下界。令a=log(3/2)，m=N+1。
由于chi>=1/2在[1,3/2]，变量s=log t给
\[
\boxed{J_N\ge\frac{(r\mu_0)^2}{2}
\frac{a^{2m+1}}{(2m+1)\binom{2m}{m}^2}>0.}
\tag{5.6}
\]
证明：在[0,a]上，任一首项系数为c的m次多项式的平方积分至少为
\(c^2a^{2m+1}/[(2m+1)\binom{2m}{m}^2]\)。
这是首一化的移位Legendre多项式最小值：其低阶正交性由Rodrigues式
分部积分m次得到，范数由同一式及beta积分算得；任意其它多项式
减去该首一多项式后次数低于m，交叉项为零。
取c=(-1)^m r mu0，另用dt=e^s ds>=ds，即得(5.6)。

因此，对每个固定N，两组余量若先分别采用平方/绝对预算，就至少留下
正的X/L^(2N+2)量级。这是对该具体中心化后分组步骤的严格结论；
同一真实总和中的混合项(5.5)继续支付必要抵消。

### 5.1 几何尾允许移动阶，但实际算术误差仍单独保留

(3.8)同时适用于随X移动的N。若L>2M0并取
\[
N_X=\left\lceil\frac{L}{2\log(L/M0)}\right\rceil,
\tag{5.7}
\]
则T_(N_X,X)=O(X^(-1/2)/L)。所以确定性有理积分形状自身的截断
平方能量为O(L^(-2))。若保持(3.4)的固定系数，(3.9)中的实际普通
素数误差Xi_X与h_R误差仍原样保留。也可把所有系数中的c_S准确换成
c_X=h_R-rL；c_X有界，同一几何尾结论成立，而h_R替换误差准确为零。
这个移动系数版本直接逼近(2.6)的完整有限源中心，仍保留实际素数误差Xi_X。
若要实际数值实现，还须支付h_R或c_S输入、常数精度、系数构造和
节点计算。本稿没有运行这种算法，也不据(5.7)单独宣称全流程复杂度改进。

## 6. 完整整数观察

对任意上述函数U，定义
\[
E_X^{\mathbb Z}(U)=\sum_{n\in\mathbb Z\cap[X/2,2X]}
\chi(n/X)\frac{U(n)^2}{n^2}.
\]
(3.6)本来就是整个实区间的一致式，故也逐点作用于每个真实整数n。
对固定N，chi(t)p_(N+1)(t)^2为固定分段C1函数；Riemann求和给
\[
\sum_n\chi(n/X)p_{N+1}(n/X)^2=XJ_N+O_N(1).
\tag{6.1}
\]
代入一致余项后，(5.3)--(5.5)全部保留为真正闭整数结论，
因为额外O_N(L^(-2N-2))比所列误差小。两端完整列入且chi在那里为零。
此方法直接计算整数余量；它不把确定性中心H_N冒称为有限整数源。

对未中心化的实际P、A、F，另复用第20轮正窗转移
\(E_X^{\mathbb Z}-E_X^c=O(\log X/X)\)，亦可将第4节所有展开
接回闭整数。若需要完全有限的F上界，(2.8)和0<=chi<=1直接给
\[
E_X^{\mathbb Z}(F)\le(3X/2+2)\eta_X^2.
\tag{6.2}
\]
其渐近主质量也可由sum chi=3X/4+O(1)得到。

## 7. 准确的幅值误差与正交误差接口

本节是对同一真实内积的准确代数整理。在连续或闭整数正窗中均成立。
令
\[
u=E(P)>0,\quad v=\langle P,F\rangle,\quad w=E(F),\quad m=v/u,
\qquad V=F-mP.
\]
则V正交于P，并准确有
\[
\boxed{E(F)=m^2E(P)+E(V),}
\tag{7.1}
\]
\[
\boxed{E(V)=E(A)-\frac{\langle P,A\rangle^2}{E(P)}\ge0.}
\tag{7.2}
\]
等价地令alpha=-<P,A>/E(P)=1-m，
\(\rho=\langle P,A\rangle/\sqrt{E(P)E(A)}\)，得到
\[
\boxed{E(F)=E(P)(1-\alpha)^2+E(A)(1-\rho^2).}
\tag{7.3}
\]
另一个对称的准确式是
\[
E(F)=(\sqrt{E(P)}-\sqrt{E(A)})^2
+2\sqrt{E(P)E(A)}(1+\rho).
\tag{7.4}
\]
两项均非负，且P、A在当前窗口最终逐点符号相反，因此rho最终为负。

由E(P),E(A)~qX和(2.9)，已无条件取得
\[
|1-\alpha|=O(\eta_X),\qquad
1-\rho^2=O(\eta_X^2),\qquad 1+\rho=O(\eta_X^2).
\tag{7.5}
\]
这些是真实普通素数与保留合数的联合量。

已有同核正窗判据将RH与E_X^Z(F)=O(1)等价。因(7.3)的两个分量
非负且u、E(A)都渐近于qX，得到准确的同窗接口
\[
\mathrm{RH}\iff
\bigl[|1-\alpha_X|=O(X^{-1/2})\ \text{且}\
1-\rho_X^2=O(X^{-1})\bigr].
\tag{7.6}
\]
仅知道相关系数趋于-1并不足以支付幅值误差；(7.3)保留两项。
这段接口没有证明(7.6)右侧的目标尺度；它说明任何后续估计须分别
或联合控制哪两个实际非负余量，当前已证尺度是(7.5)。

## 8. 输入与证据范围

主要冻结依赖：第20轮arithmetic完整混合块稿§2、§6.2，原核点态背景
费用稿§3，正窗完整整数转移稿，以及第19轮正窗相关判据。
精确路径和摘要随DEPENDENCIES.json保存；原主程序均不执行。

一次新有限生成检查原核三个对数矩、生成函数、首阶系数和投影恒等式，
只含6次符号定积分，实际结果PASS。输出为joint_residual_certificate.json。
无界结论由本文证明承担，有限检查只核验列明的代数实例。
无新G查询、素数前缀、素数对数认证或零点查询。
