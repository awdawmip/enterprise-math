# Route A　素数幂维数的实际 AP 临界余子式与端点最近根

母题 `OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M`，2026-12-13，知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究，未独立审查、未准入。研究冻结的有理 AP 形变，未执行另一路受控的 `m7` 紧区间原迹作业，未改动原生任务或归属。

**主结论。** 对任意素数 $p$、整数 $a\ge1$，取 $m=p^a$，$n=m-1$。在实际 AP 端点 $t=1$，原有符号 Laplace 树余子式 $\tau_m$ 满足

$$
\boxed{\displaystyle
\nu=a(4n^2-1)-\frac{2n}{p-1},\qquad
v_p(\tau_m(1))=\nu,\qquad p^{-\nu}\tau_m(1)\equiv1\pmod p .}
\tag{1}
$$

故每个素数幂维数都有 $\det(I_{m-1}-Q_m)\ne0$。这里使用**全部 $m$ 个 Cauchy 层**，维数无上限。$p=2$ 也成立，但证明中有一个例外列，略掉它会得出错误的模二退化。

还有一个精确的局部结果。在 $\overline{\mathbf Q}_p$ 内，

$$
\max_{\tau_m(t)=0}v_p(1-t)=2a+\frac1{p-1},
\qquad
\#\{\text{达到最大值的根，按重数计}\}=n\varphi(m).
\tag{2}
$$

本结论没有判定非素数幂维数在 $t=1$ 的情形，也未从 $p$ 进距离推出实区间 $0<t<1$ 的无再交叉或正号。

## 1　冻结对象和实际端点

沿用[母题第二代的已接收化约](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/driver_reviews/PERFECT_PRIME_BETA_BERNSTEIN_REFREEZE_DRIVER_REVIEW_20260830.md) `RR-86E59AB8D7FBF3917D94`、[Christoffel 形变任务书](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_tasks/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_20260830.md)、[形变原稿 §§1–3](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_returns/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_RETURN_20260830.md) 和[树余子式规范](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_returns/PERFECT_PRIME_AP_BINOMIAL_CAUCHY_LAYER_COFACTOR_POSITIVITY_RETURN_20260901.md)。前沿的[实区间与原次数正系数障碍](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_notes/portable_direct/20261118_fair_queue_6b0fba/twentyfirst/physical_flow.md)、[零端的大素数赋值](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredfifteenth/christoffel.md)及[无穷远的根和筛](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_notes/portable_direct/20261118_fair_queue_6b0fba/hundredtwentyninth/vieta.md)各保留原范围。本文在 $p\mid m$ 时考察 $t=1$。

令 $0\le i,j,s\le n$，$w_i=(-1)^i\binom ni$，$W=\operatorname{diag}(w)$。全形变为

$$
H_t(i,j)=\int_0^1 u^{i+mj}(1-tu^{m^2})^n\,du
 =\sum_{s=0}^{n}\frac{w_s t^s}{i+1+mj+m^2s}.
$$

边权为 $w_iw_jH_t(i,j)$。以 $E=\operatorname{diag}(H_tw)$，$D=\operatorname{diag}(H_t^T w)$，置

$$L_t=\begin{pmatrix}WE&-WH_tW\\-WH_t^TW&WD\end{pmatrix}.$$

$\tau_m(t)$ 按原定义删去最后一个右顶点求主余子式。因行列和全零，所有主余子式在删去单一点时相同。若秩小于 $2m-1$ 则均零，否则伴随矩阵是全一矩阵的倍数。故证明可改删左端最后一点，复算仍用原删除位置。

当 $0\le t\le1$ 时，$E,D$ 对角元为积分中分别再乘 $(1-u^m)^n$ 或 $(1-u)^n$ 的相应矩，严格正。对 $WE$ 取 Schur 补得 $WD(I-K)$，其中 $K=D^{-1}H_t^T W E^{-1}H_t W$。$K$ 固定全一向量，左不动行 $\mathbf1^TWD$ 在该向量上的值为 $w^TH_tw>0$，这是同时乘上述两个因子的积分。于是 $\tau_m(t)\ne0$ 等价于 $I-K$ 只有常数核，且左不动行的核给出不变补空间，排除了特征值一的非平凡 Jordan 链。在 $t=1$，这正给出冻结的商行列式非零，依原化约推出临界余子式非零。$t=0$ 仍按原 Cauchy 插值恒等式有 $K=I$，$\tau_m(0)=0$。以下利用的是实际端点及其邻域。

## 2　要证的整多项式同余

固定 $m=p^a$。在 $K_p=\mathbf Q_p(\pi)$ 中取 $\pi^{p-1}=-p$，赋值归一为 $v(p)=1$。在其整数环内以横线表示模极大理想的约化。定义

$$
R_a(Y)=\sum_{r=0}^{a-1}Y^{p^r-1}-Y^{p^a-1}\in\mathbf F_p[Y].
$$

将证系数逐个满足

$$
\boxed{\displaystyle
p^{-\nu}\tau_m(1-m^2\pi Y)\ \text{整},\qquad
\overline{p^{-\nu}\tau_m(1-m^2\pi Y)}=R_a(Y)^{\varphi(m)}.}
\tag{3}
$$

式 (1) 将直接由常数项给出。证明中使用系数趋零的受限幂级数。写 $O_{>h}$ 表示每个系数的赋值都严格大于 $h$，$O_{\ge h}$ 类似。变量可以是 $Y$ 及另一不定元 $J$。整数环中的受限幂级数可代入整数 $J=j$，正赋值误差可用几何级数求逆。以下所有无限展开都含趋于零的因子，系数估计在代入前进行。

### 2.1　精确分层及右侧对角

令 $C=n!m^{2n}$，$B=\binom{2n}{n}$，$x=i+1$，$X=x+mJ$，$\epsilon=\pi Y$，$t=1-m^2\epsilon$。定义 $G_x(j)=H_t(x-1,j)/C$。展开 $1-tu^{m^2}=(1-u^{m^2})+m^2\epsilon u^{m^2}$ 并对每项取 beta 积分，得到有理函数恒等式

$$
G_x(J)=\sum_{\ell=0}^n\frac{\epsilon^\ell}{\ell!}
            \prod_{s=\ell}^{n}(x+mJ+m^2s)^{-1}
       =\frac{\Psi(X)}{\prod_{s=0}^n(X+m^2s)},
\quad
\Psi(X)=\sum_{\ell=0}^n\frac{\epsilon^\ell}{\ell!}\prod_{s=0}^{\ell-1}(X+m^2s).
\tag{4}
$$

空积为一。若 $s_p(\ell)$ 为 $p$ 进数位和，则 $v(\pi^\ell/\ell!)=s_p(\ell)/(p-1)>0$ 对 $\ell>0$ 成立。

对 $1\le x<m$，写 $y_x=m/x$，$g_x(J)=x^mG_x(J)$。因 $v(y_x)\ge1$，有

$$
g_x(J)=\Psi(x)+O_{>a},\qquad \Psi(x)=1+O_{>0}.
\tag{5}
$$

事实上，$\Psi(x+mJ)-\Psi(x)$ 每项多一个 $m$。分母归一后 $\prod_s(1+y_x(J+ms))$ 与 $(1+y_xJ)^m$ 相差 $O_{>a}$，而 $\binom mr y_x^r$ 在 $r\ge1$ 的赋值至少为 $a-v_p(r)+r\ge a+1$。取逆保持同一估计。

设 $P(J)=\prod_{s=0}^n(1+J+ms)$，$D'_j=\sum_{x=1}^m w_{x-1}G_x(j)$。将特殊行 $x=m$ 提出，可写成

$$
D'_j=\frac{w_n}{m^mP(j)}\,\delta(j),\qquad
\delta(J)=\Psi(m(1+J))+
 \sum_{x<m}\frac{w_{x-1}}{w_n}\left(\frac m x\right)^m P(J)g_x(J)
 =1+O_{>a}.
\tag{6}
$$

首项的非常数部分含 $m\pi$ 或更高赋值，求和部分则至少有 $m>a$ 的赋值。这里和下文 $x<m$ 表示 $1\le x\le m-1$。特殊行唯一，依赖于 $m$ 本身是一个素数幂。

### 2.2　左侧对角的首项

令
$$
A_x=\sum_{j=0}^n w_jG_x(j),\qquad
S_x=n! B m^n x^{-(2m-1)},\qquad r_x=A_x/S_x\quad(x<m).
$$

用 $H_u(\ell,\dots,n)$ 表示变量 $\ell,\dots,n$ 的完全齐次对称多项式，$\left\{\begin{smallmatrix}b\\n\end{smallmatrix}\right\}$ 为第二类 Stirling 数。此处 $H_u$ 只有一个数列参数，与矩阵 $H_t(i,j)$ 区分。由 (4) 得

$$
r_x=\sum_{\ell=0}^n\frac{(x\epsilon)^\ell}{\ell!}
   \sum_{u,t'\ge0}(-y_x)^{u+t'}m^u H_u(\ell,\dots,n)
   \frac{\binom{2n-\ell+u+t'}{n+t'}}{B}
   \left\{\begin{matrix}n+t'\\ n\end{matrix}\right\}.
\tag{7}
$$

逐项验证如下。先展开

$$
\prod_{s=\ell}^n(1+y_x(J+ms))^{-1}
=\sum_{u\ge0}(-my_x)^u H_u(\ell,\dots,n)(1+y_xJ)^{-(m-\ell+u)}.
$$

再按 $J$ 展开。由于 $\sum_jw_jj^k=(-1)^nn!\left\{\begin{smallmatrix}k\\ n\end{smallmatrix}\right\}$，只剩 $k=n+t'$。约去 $x^{-m}n!y_x^nB=S_x$ 得 (7)。每个正指标带来的 $y_x$ 都有正赋值，交换求和合法。

因 $n=p^a-1$，有 $v(B)=a$，可由 $B=m\binom{2m-1}{m-1}/(2m-1)$ 及 Lucas 定理看出。分情况检查 (7) 中的非首项。

* $u\ge1$ 时，$m^u y_x^u$ 已经超过分母 $B$ 的损失。
* $\ell\ge1,t'\ge1$ 时，令 $c=v_p(x)$。赋值至少为 $\ell c+s_p(\ell)/(p-1)+t'(a-c)-a>0$。
* $\ell=u=0,t'\ge2$ 时，$t'>a$ 可直接排除。若 $2\le t'\le a$，恒等式 $\binom{m-1+r}{r}=(m/r)\binom{m+r-1}{r-1}$ 取 $r=m+t'-1$，把该项赋值下界提高到 $t'-v_p(t'-1)>0$。
* $\ell=u=0,t'=1$ 时，该项恰为 $-y_x(2m-1)(m-1)/2$。它只有在 $p=2,\ x=m/2$ 时赋值为零，此时约化为一。

余下 $u=t'=0$。第 $\ell$ 项中除去 $(x\epsilon)^\ell/\ell!$ 的比为
$$
\frac{\binom{2n-\ell}n}{B}
=\prod_{j=1}^{\ell}\frac{m-j}{2m-(j+1)}.
$$
乘上 $\ell+1$ 后是单位，约化为 $1$，唯一变号例外为 $\ell=n$，此时约化为 $-1$。理由是逐项分别除以 $-j$ 和 $-(j+1)$，分子、分母都约化为一，直到最后可能出现 $j+1=m$，对应分母除以 $-m$ 等于负一。故第 $\ell$ 项整体赋值为
$$
\ell v_p(x)+\frac{\ell}{p-1}-v_p((\ell+1)!)
=\ell v_p(x)+\frac{s_p(\ell+1)-1}{p-1}.
$$
它非负。除常数外，仅 $p\nmid x$ 且 $\ell=p^r-1$ 可以留下。此时 $x^\ell\equiv1\bmod p$。把 $(p^r)!$ 中 $p$ 的幂抽掉，余下单位模 $p$ 为 $(-1)^r$，因每次按 $p$ 个一组并用 Wilson 定理恰多一重负号，$p=2$ 时两符号相同。$\pi^{p^r-1}=(-p)^{(p^r-1)/(p-1)}$ 的单位也约化为 $(-1)^r$。因此得

$$
\overline{r_x}=d_x+\mathbf1_{\{p=2,\ x=m/2\}},\qquad
d_x=\begin{cases} R_a(Y),& p\nmid x,\\ 1,&p\mid x.\end{cases}
\tag{8}
$$

特别是模二例外行不能直接用作单位主元。

### 2.3　受限级数的有限差分与 Schur 补

删左端特殊行列 $x=m$，在余子式中先提取 $C^{2m-1}$。对右侧完整对角块 $\operatorname{diag}(w_jD'_j)$ 取 Schur 补，再把每个左侧行除以 $w_{x-1}S_x$。以对角矩阵 $\operatorname{diag}(x^{m-1})$ 作相似变换，即左乘其逆、右乘它。所得矩阵为

$$
M=\operatorname{diag}(r_x)-T,\qquad
T_{xz}=\frac{w_{z-1}}{w_n}\frac{m}{Bz}
  \cdot\frac1{n!}\sum_{j=0}^{n}w_jP(j)\frac{g_x(j)g_z(j)}{\delta(j)}
\quad(1\le x,z<m).
\tag{9}
$$

这一步把右侧全部 $m$ 点留在求和中。若在求和前删去某个右点，就不能直接使用下面的 $n$ 阶差分整性。

对系数为 $O_{>a}$ 的任一受限级数 $F(J)$，有
$$
\frac1{n!}\sum_{j=0}^n w_j F(j)=O_{>a}.
$$
这是把 (7) 使用的 Stirling 恒等式逐次用于 $J$ 的各幂。若先逐点估值再除以 $n!$，将丢掉此处所需的精度。由 (5)、(6)，式 (9) 右边的差分部分等于

$$
\Psi(x)\Psi(z)\frac1{n!}\sum_jw_j P(j)+O_{>a}.
$$

$P$ 是首一的 $m$ 次多项式，故只需其两项最高次系数，
$$
\frac1{n!}\sum_jw_jP(j)
=w_n\left(\binom m2+\sum_{s=0}^n(1+ms)\right)
=w_n\,\frac{m(m^2+1)}2.
$$

$w_i$ 在模 $p$ 下都为一，可由 $(1-X)^{p^a-1}\equiv1+X+\cdots+X^{p^a-1}$ 看出。结合 $v(B)=a$ 和 $\overline{\Psi(x)}=1$，得到 $T_{xz}$ 的赋值恰为 $a-v_p(2)-v_p(z)$，这里取关于 $Y$ 的系数最小赋值。故所有项都整，奇素数时全部约化为零。$p=2$ 时仅 $z=m/2$ 一列留下，整列约化为一。

结合 (8)，$\overline M$ 在模二情形仅一列可能有非对角项，该列的对角也已减去一，正好抵消 (8) 的额外一。沿其余对角列展开，两个情形统一得到

$$\overline{\det M}=\prod_{x=1}^{m-1}d_x=R_a(Y)^{\varphi(m)}.\tag{10}$$

### 2.4　标量归一化

收回 Schur 补前后抽出的因子，有
$$
\tau_m(1-m^2\pi Y)=U\left(\prod_{j=0}^n\delta(j)\right)\det M,
\quad
U=C^{2m-1}\prod_{x=1}^{m-1}(w_{x-1}S_x)
              \prod_{j=0}^n\frac{w_jw_n}{m^mP(j)}.
$$

利用 $\prod_jP(j)=(m^2)!$ 及 $\prod_{x<m} x=n!$，得
$$
U=\left(\prod_{x=1}^{m-1}w_{x-1}\right)
   \left(\prod_{j=0}^n w_j w_n\right)
   \frac{m^{\,2n(2m-1)+n^2-m^2}\,(n! B)^n}{(m^2)!}.
$$
设 $f=v_p(n!)=n/(p-1)-a$，$g=v_p((m^2)!)=(m^2-1)/(p-1)$，故
$$
v_p(U)=nf+(4m^2-7m+2)a-g=\nu .
$$
$n!$ 的单位与 $m!$ 相同，约化为 $(-1)^a$，$(m^2)!$ 的单位约化为一，$B/p^a$ 约化为负一。奇素数时 $n$ 偶，模二时符号相同，故 $U/p^\nu$ 约化为一。式 (6)、(10) 遂给出 (3)。

## 3　最近根及局部域限制

式 (3) 的常数项为一，约化次数恰为 $n\varphi(m)$。Newton 多边形的首条水平边即有此长度，之后若有边，其斜率为正。等价地，全部根都满足 $v(Y)\le0$，且恰有 $n\varphi(m)$ 个满足 $v(Y)=0$ 的根，按重数计。换回 $t=1-m^2\pi Y$ 即为 (2)。因此

$$
v_p(1-t)>2a+1/(p-1)\quad\Longrightarrow\quad \tau_m(t)\ne0.
$$

还可区分最近根的剩余类。$YR_a(Y)=Y+Y^p+\cdots+Y^{p^{a-1}}-Y^{p^a}$ 的形式导数为一，故 $R_a$ 在剩余域代数闭包中有恰好 $n$ 个不同的非零根。每一类恰承载 $\varphi(m)$ 个最近根，按重数计。可在分裂域中把归一多项式写成其常数项乘 $\prod(1-Y/\alpha)$，其中 $v(\alpha)<0$ 的因子约化为一，剩余因子直接给出这些重数。

奇素数时，最近根所生成的 $\mathbf Q_p$ 有限扩张的分歧指数须被 $p-1$ 整除，因为 $v_p(1-t)$ 的分母恰为 $p-1$。特别地，最近壳上没有 $\mathbf Q_p$ 有理点作为根。$p=2$ 时，$\pi=-2$，剩余类由 $\mathbf F_{2^{a+1}}$ 中迹为零的全部非零元素给出。这是因为 $YR_a$ 为迹多项式，且其平方加自身为 $Y^{2^{a+1}}+Y$。若 $a$ 为偶数，$1$ 的迹非零，故最近壳也无 $\mathbf Q_2$ 有理根。没有据此断言更远的根都不在本地基域。

## 4　从原矩阵直接复算

[verify.py](verify.py) 只用 Python 标准库，保留整数除法与断言。两类复算都删原规定的最后一个右点，与证明中的 Schur 补方向相反。

1. 在 $m=2,3,4,5,7,8,9$，直接从 $H_t$ 的原始交错和计算。每行乘以相关全部分母的最小公倍数，包含通向已删点的对角贡献。置 $h=1-t$，原行列式的次数上界为 $n(2m-1)$。在 $h=0,1,\dots,n(2m-1)$ 作带换行的整数 Bareiss 消元和 Newton 插值，另核对 $h=-1$。设所得整数多项式为 $\sum c_i h^i$，则每个非零项都须满足
   $$(p-1)\big(v_p(c_i)-v_p(c_0)+2ai\big)+i\ge0.$$
   等号时 $p-1$ 整除 $i$，用 $c_i/c_0$ 的单位乘 $(-1)^{i/(p-1)}$ 读出剩余系数。逐项比对 (3) 的有限域多项式，不用实数近似。首边长度依次为 $1,4,6,16,36,28,48$。
2. 上述七例及 $m=11,13,16,25,27,32$ 另以 $t=1$ 的分母乘积式构造模素数幂矩阵。每行先除以该行各入射边的最小 $p$ 幂因子，设其指数为 $b_i$。工作精度取 $K=\nu-\sum b_i+1$，按模 $p^K$ 消元。每次取当前列最小赋值 $e$，从列抽出 $p^e$，随即将精度减少 $e$，其余步骤只逆单位。若整列均为零或精度用尽则失败。最后确实得到非零首位，逐例验算总赋值与首位，未用预测赋值代替断言。

在本目录运行

```sh
python3 -B verify.py > /tmp/ap-prime-power-replay.json
cmp results.json /tmp/ap-prime-power-replay.json
```

[输出](results.json) 例示 $v_2(\tau_{16}(1))=3566$、$v_3(\tau_{27}(1))=8083$、$v_5(\tau_{25}(1))=4594$，所有首位均为一。维数七的 AP 回归只涉及上面的二部图，与单独受控的原迹标量、输入和系数表无关。

**后续问题。** 若 $m=p^a h$ 且 $h>1$、$p\nmid h$，式 (6) 中有 $h$ 个可能主导的左侧行，单独提出一行已不能保证其余项具有正赋值。下一步可把这 $h$ 行合并取 Schur 补，先判断合并后分母在模 $p$ 的抵消。另一路实区间无再交叉仍需独立论证。


### 4.1　逐块复核模二消去

[另一种复算](blocks.py)逐个核对 (8) 的**所有系数**，另在实际端点逐项核对 (9) 中的**全矩阵**。它和上面的原位置余子式复算使用不同的求和次序。两者都是作者检验。

先利用部分分式恒等式
$$
\sum_{j=0}^n\frac{w_j}{q+mj}=\frac{n!m^n}{\prod_{j=0}^n(q+mj)}
$$
把原始 Cauchy 展开中的 $j$ 求和消掉，暂时保留 $s$。设 $x=p^c u$，$p\nmid u$，记 $N=n!/p^f,\ b=B/p^a$。这时 $r_x$ 的 $Y^k$ 系数为
$$
\frac{\pi^k}{p^{D_x}}\frac{u^{2m-1}(-m^2)^k}{N b}
\sum_{s=k}^n\frac{w_s\binom sk}{\prod_{j=0}^n (u+p^{a-c}(j+ms))},
\qquad D_x=f+(2n+1)a-nc .
$$
程序按 $p^{D_x+1}$ 计算。写 $k=(p-1)h+r$，$0\le r<p-1$。先逐项断言除去 $\pi^k/p^{D_x}$ 的部分被 $p^{D_x-h}$ 整除，再按 $(-1)^h\pi^r$ 取剩余类。这里没有调用 (7) 的 Stirling 展开。

矩阵检验从 $G_x(j)$ 的分母乘积直接出发。令 $G_x(j)=p^{-mc}U_{xj}$，$P(j)=p^{k_j}V_j$，$D'_j=p^{-ma-k_j}L_j$，则
$$
L_j=\frac{w_n}{V_j}+\sum_{x<m}w_{x-1}p^{m(a-c)+k_j}U_{xj}.
$$
逐项确认 $L_j$ 是单位。若 $z=p^dv$，在 $Y=0$ 从 Schur 补得到
$$
 T_{xz}(0)=\frac{w_{z-1}u^m v^n}{N b}\cdot
 \frac{\sum_j w_j p^{k_j}U_{xj}U_{zj}/L_j}{p^{f+d}}.
$$
计算模 $p^{f+a}$，因 $d\le a-1$，抽去 $p^{f+d}$ 后至少余一位。对每格检验低位消失和剩下的一位，再查整列位置与消去。最后直接累加标量各因子的赋值和单位，核对 (1)。

`python3 -BI -S blocks.py | cmp - blocks.json` 覆盖 $2\le p\le31$ 的素数及其不超过 128 的所有正幂，合计 24 个维数、825 个左侧行。[结果](blocks.json)的 65,012 个 $r_x$ 系数、64,187 个 $T_{xz}(0)$ 格全部符合，非零格 247 个，全在七个二幂维数的 $z=m/2$ 列。每例的摘要先按 $x,k$ 递增写 $r_x$ 的各剩余类，再按 $x,z$ 递增写 $T(0)$ 的各剩余类，每个余数一字节。此检验不代替对 $T(Y)$ 的整性证明。
