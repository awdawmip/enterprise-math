# 统一除数离散度与已移除合数块的负相关：作者定向核查

核查者：sampling 分支；核查对象为同轮 diagonal 主稿第3节，
以及该一致余项和已付联合轮能量共同推出的连续核相关结论。
本记录是作者团队定向交叉核对，不是正式独立 Review。
没有运行旧主程序、新筛或新的真实 G 查询。
第4–7节 Hooley 移线的完整审核由父级另行负责；
本记录在相关推论中准确列明对平滑对角公式的依赖。

## 1. 统一卷积余项逐项复核

令 \(f_W(n)=\mathbf1_{(n,W)=1}\mu(n)^2/\varphi(n)\)。
在 \(p\nmid W\) 上，分解 \(f_W=(1/n)*g_W\) 的局部因子是

\[
1+\frac{z}{p(p-1)}-\frac{z^2}{p(p-1)};
\]

在 \(p\mid W\) 上则是 \(1-z/p\)。因此
\[
\sum_d|g_W(d)|d^{1/4}\le
C_0\prod_{p\mid W}(1+p^{-3/4})=C_0\mathfrak s(W),
\]
其中未标记素数的无限乘积 \(C_0\) 绝对收敛。

把局部因子在 Dirichlet 参数0处求值和求导，得到
\[
\sum_dg_W(d)=P,\qquad
\sum_dg_W(d)\log d=-P(c_S-\gamma_E+m_W).
\]
此处标记素数的导数变化准确为 \(\log p/p\)，符号与主稿一致。

利用
\[
A_W(y)=\sum_{d\le y}g_W(d)H_{\lfloor y/d\rfloor},
\quad
H_{\lfloor v\rfloor}=\log v+\gamma_E+O(1/v),
\]
有限段误差有
\[
y^{-1}\sum_{d\le y}|g_W(d)|d
\le y^{-1/4}\sum_d|g_W(d)|d^{1/4}.
\]
补齐无限主项的尾部为
\(\sum_{d>y}g_W(d)\{\log(y/d)+\gamma_E\}\)；
对 \(u=d/y\ge1\) 使用 \(\log u\le(4/e)u^{1/4}\)，同样取得
\(O(\mathfrak s(W)y^{-1/4})\)。
所以主稿(3.4)确实对所有 \(y\ge1\) 和所有平方自由 \(W\) 一致，
没有固定 \(W\) 的隐藏常数。

## 2. 对 \(b_W\) 的一致传递

在 \(1\le W\le R\) 时，展开
\[
\mathcal M_W(R)=P\sum_{t,u\mid W}
\frac{A_W(R/\max(t,u))}{\varphi(t)\varphi(u)}
\]
后所有内层参数都至少1。误差总量准确受
\[
CP\mathfrak s(W)R^{-1/4}
\sum_{t,u\mid W}\frac{\max(t,u)^{1/4}}{\varphi(t)\varphi(u)}
\le C\frac{\mathfrak s(W)}P(W/R)^{1/4}
\]
控制。\(h_R\) 本身的 \(O(R^{-1/4})\) 误差已被右边覆盖。

概率 \(\Pr(T=t)=P/\varphi(t)\) 在除数上总和1，
且每个 \(p\mid W\) 独立以概率 \(1/p\) 出现。
因此 \(\mathbb E\log T=m_W\)，主项化简为
\[
b_\infty(W)=\mathbb E\log\max(T,U)-m_W
=\frac12\mathbb E|\log T-\log U|.
\]
结论
\[
b_W(R)=b_\infty(W)+
O\!\left(\frac{\mathfrak s(W)}P(W/R)^{1/4}\right)
\]
方向、归一化与 \(1/P\) 因子全部正确。

对本轮指定的 \(W\le X^{1/16}, R\asymp X^{3/4}\)，
使用主稿的粗界 \(\mathfrak s(W)/P\le W^2\) 已足够得到
\(O(X^{-3/64})\)。这里 \(\lfloor X^{3/4}\rfloor\asymp X^{3/4}\)
只引入一个固定常数。

## 3. 可直接采用的更强轮因子界

令 \(L=\max\{2,\log W\}\)。因
\(-\log(1-1/p)\le2/p\)，按 \(p\le L\) 与 \(p>L\) 分开，有

\[
\log(1/P)
\le 2\sum_{p\mid W}\frac1p
\le 2\log L+\frac{2\log W}{L\log2}
\le2\log L+\frac2{\log2}.
\tag{A}
\]

其中小素因子部分仅用 \(\sum_{n=2}^{\lfloor L\rfloor}1/n\le\log L\)，
大素因子部分仅用 \(\omega(W)\log2\le\log W\)。
和主稿(9.1)结合，准确得到

\[
\boxed{\frac{\mathfrak s(W)}P
\le e^{2/\log2}L^2\exp\!\left(\frac{11}{2}L^{1/4}\right)
=W^{o(1)}.}
\tag{B}
\]

因此固定 \(0\le w<r\)，若 \(W\le X^w,R\asymp X^r\)，有
\[
b_W(R)-b_\infty(W)
=O\!\left(X^{-(r-w)/4+o(1)}\right).
\tag{C}
\]
当 \(w=0\) 时 \(W=1\)，两者准确为零。
对本轮具体幂次，(C)给 \(X^{-11/64+o(1)}\) 的更强支付。
这只是已有一致余项的初等改进，没有新增素数乘积渐近输入。

根稿区域 \(r\ge1/2,\ w\le r,\ 5r+3w<4\) 自动满足 \(w<r\)：
若 \(w=r\)，就会要求 \(8r<4\)，与 \(r\ge1/2\) 矛盾。
所以该区域内取 \(R=\lfloor X^r\rfloor\) 的实际家族均可使用(C)。
若只有 \(R\le X^r\) 而没有同阶下界，则不能擅自据此给(C)的幂次。

## 4. 已移除块的真实连续非对角相关

在窗口 \([X,2X]\) 内固定 \(R,W\)，并令
\[
B(x)=\sum_{(n,W)>1}L_R(n)\Omega_x(n).
\]
有限活跃源允许准确交换积分与和式。定义
\[
E_{\rm bad}=\int_X^{2X}B(x)^2\frac{dx}{x^2},
\]
\[
D_{\rm bad}=\sum_{(n,W)>1}L_R(n)^2
\int_X^{2X}\Omega_x(n)^2\frac{dx}{x^2},
\qquad C_{\rm bad}=E_{\rm bad}-D_{\rm bad}.
\]
这里 \(C_{\rm bad}\) 是全部不同真实源的有序双和；
同一整数中的除数贡献已经先合并成 \(L_R(n)\)。
当 \(W<X\) 时，每个活跃普通素数都与 \(W\) 互素，
所以该块的源确实全为合数。

依赖 diagonal 主稿的统一平滑公式(1.7)：
\[
D_{\rm bad}=d\,b_W(R)
+O_{r_0}\!\left(\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}\right),
\quad d=(12-16\log2)\log2>0.
\tag{D}
\]
以及共同轮能量界：
\[
E_{\rm bad}<6W^2R^3(X+WR^2)/X^4.
\tag{E}
\]

若固定幂次 \(r,w\) 满足上述允许区域，取 \(R=\lfloor X^r\rfloor,W\le X^w\)，
则(E)的两个指数 \(2w+3r-3,\ 3w+5r-4\) 都严格为负。
主稿(9.1)也使(D)的误差为 \(o(1)\)。
于是无条件、在同一连续核上有

\[
\boxed{C_{\rm bad}(X)=-d\,b_W(R)+o(1)
=-d\,b_\infty(W)+o(1).}
\tag{F}
\]

同样可用于 \(R\asymp X^{4/5}/\log X\) 和
\(W\le(\log X)^b\)、固定 \(b<5/3\)：
(E)趋零，且第2节一致余项也趋零。
所有 \(o(1)\) 都是实际安排中的绝对误差，没有除以可能增长的 \(b_W\)。

若最终 \(2\mid W\) 且 \(R\to\infty\)，由非负周期平方质量的集合包含，
\[
b_W(R)\ge b_2(R)\longrightarrow\frac{\log2}{4}.
\]
因此
\[
\boxed{C_{\rm bad}(X)\le-\frac{d\log2}{4}+o(1)<0
\quad\hbox{最终成立}.}
\tag{G}
\]
也可直接在有限随机除数表达中证明
\(b_\infty(W)\ge\log2/4\)：素数2的独立差分变量与其余均值为0的差分变量相加，
条件 Jensen 不减小绝对值的期望。

该结论取得了一个指定真实合数块内部相关的最终负性。
剩余互素源的未知相关估计保持其原有开放状态。
本记录只用连续 \(D_{\rm bad}\)；没有宣称闭整数对角主项或闭整数相关也已转移。

## 5. 最终绑定与核查结果

diagonal 主稿已吸收第3节的显式费用，并在第9.1节完整列出(F)、(G)和参数范围。
逐条复读其最终(3.5)、(9.1c)、(9.4)–(9.6)后，未发现新增缺口。
该主稿还明确排除剩余互素源、混合块和闭整数对角的未证转移。

| 文件 | SHA256 | 本记录用途 |
|---|---|---|
| diagonal/ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md | 946b73e1b00b1cea8d021a78e80f578a14f363a2af38f07c93f7a42b4aa51bfc | 本次实际数学核查的最终稿 |
| diagonal/period_statistics.py | 13459f45a3819faf278f2094f7a8634d0dd3ec8645f4fb2c569777cb02fa1468 | 对应有限证书的脚本绑定，未执行 |
| diagonal/period_statistics_certificate.json | 2375a9c843f63e6971671426ec167794bc579fcf491bc6ffd05daf08a32ee6c1 | 只读证书与主稿绑定 |
| arithmetic/JOINT_WHEEL_FREQUENCIES.md | 6a80486bf4e8e5bbff5e15a106eefeba718c107df0e32ec1dd2f6b07f4c5df51 | 连续能量支付(E)的已核依赖 |
| arithmetic/joint_wheel.py | b912ba8ef232e3598fd1e8443610bb301d9463e7279b4c5da74517cdf4b6af92 | 联合轮数值脚本绑定，未执行 |
| arithmetic/joint_wheel_certificate.json | 10df61d09e70ba000325e19630cedfcc28512120c5b68248f5bc09ca455de0a7 | 只读保存费用，未重新生成 |

本次没有重复已经由另一作者覆盖的联合轮数值核查，也没有扩张新的有限实验。
结论是上述限定解析链通过作者定向核查；不改变正式 Review/Result 的状态。
