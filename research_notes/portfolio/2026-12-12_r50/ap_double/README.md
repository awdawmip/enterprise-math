# Route A　两倍素数维数的 AP 临界余子式与最近根

母题 `OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M`，2026-12-13，知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究，未独立审查、未准入。本文续[素数幂稿](https://github.com/awdawmip/enterprise-math/blob/3a48881a40bd5bd6337f554500160353d3a4e8da/research_notes/portfolio/2026-12-12_r50/ap_cofactor/README.md)末段提出的多行问题。只用冻结的有理 AP 形变，未执行另一路受控的 `m7` 紧区间原迹作业，未改动原生任务或归属。

**结论。** 对任意素数 $p$，$m=2p$ 在实际 AP 端点 $t=1$ 满足 $\det(I_{m-1}-Q_m)\ne0$。$p=2$ 已由素数幂稿覆盖，$p=3$ 由 §5 的直接模计算覆盖。以下更强的式子适用于所有 $p\ge5$。

对非零有理数 $c$，记 $U(c)=p^{-v_p(c)}c$。在 $\mathbf Q_p(\pi)$ 中取 $\pi^{p-1}=-p$，以横线表示模极大理想约化。令
$$
\nu=16p^2-20p+1-v_p((8p)!),\qquad R(Y)=1-Y^{p-1}/3 .
$$
原有符号的二部图 Laplace 树余子式满足逐系数同余
$$
\boxed{\displaystyle
p^{-\nu}\tau_{2p}(1-m^2\pi Y)\ \text{整},\qquad
\overline{p^{-\nu}\tau_{2p}(1-m^2\pi Y)}
=\frac{256}{\overline{U(8!)}}\,R(Y)^{2p-2}.}
\tag{1}
$$
所以端点赋值恰为 $\nu$，且在 $\overline{\mathbf Q}_p$ 上
$$
\max_{\tau_{2p}(t)=0}v_p(1-t)=2+\frac1{p-1},\qquad
\#\{\text{达到最大值的根，按重数计}\}=2(p-1)^2 .
$$
这给出一族非素数幂维数。未判定其他合数的一般情形、实区间无再交叉或实数正号。

## 1　对象与提取因子

沿用母题[第二代的已接收化约](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/driver_reviews/PERFECT_PRIME_BETA_BERNSTEIN_REFREEZE_DRIVER_REVIEW_20260830.md) `RR-86E59AB8D7FBF3917D94`、[形变原稿 §§1–3](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_returns/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_RETURN_20260830.md) 和[树余子式规范](https://github.com/awdawmip/enterprise-math/blob/03308cb830a86ce97d9ee48fc0f6f6478078f929/research_returns/PERFECT_PRIME_AP_BINOMIAL_CAUCHY_LAYER_COFACTOR_POSITIVITY_RETURN_20260901.md)。

记 $n=m-1$，$w_i=(-1)^i\binom ni$，左点 $1\le x\le m$ 权 $u_x=w_{x-1}$，右点 $0\le j\le n$ 权 $v_j=w_j$。边权为
$$
u_xv_j H_t(x-1,j),\qquad
H_t(x-1,j)=\sum_{s=0}^n \frac{w_s t^s}{x+mj+m^2s}.
$$
删去最后一个右点的主余子式即 $\tau_m(t)$。证明中可改删左点 $m$，因行列和全零使所有单点删除的主余子式相等。端点从 $\tau_m(1)\ne0$ 到商行列式非零的桥接见素数幂稿 §1，那里这一步对一般 $m$ 有效。

在 $\mathbf Q_p(\pi)(Y)$ 上使用 Gauss 赋值 $v$，$v(p)=1$。多项式取系数最小赋值，分式取差，剩余域为 $\mathbf F_p(Y)$。$O_{>h}$ 表示赋值严格大于 $h$，$O_{\ge h}$ 类似。特别地，可在此域中用非零的 $R(Y)$ 作剩余分母，不需要假定任一特定 $Y$ 点可逆。最终回到多项式时 Gauss 估计即给出逐系数估计。

令 $C=n!m^{2n}$，$B=\binom{2n}n$，$\epsilon=\pi Y,\ t=1-m^2\epsilon,\ X=x+mj$。从每条边提取 $C/p^m$，余子式相应提出 $(C/p^m)^{2m-1}$。由素数幂稿 (4) 的一般恒等式，剩下的核为
$$
G_x(j)=\frac{p^m H_t(x-1,j)}C
 =\frac{p^m\Psi(X)}{\prod_{s=0}^n(X+m^2s)},\qquad
\Psi(X)=\sum_{\ell=0}^n\frac{\epsilon^\ell}{\ell!}
                       \prod_{s=0}^{\ell-1}(X+m^2s).
\tag{2}
$$
$v(\pi^\ell/\ell!)=s_p(\ell)/(p-1)$，其中 $s_p$ 表示数位和，故 $\Psi-1$ 各系数均为 $O_{>0}$。

## 2　普通左点的合消

令 $I=\{1,\ldots,m\}\setminus\{p,2p\}$。由 $u_x=\prod_{r=1}^{x-1}(1-2p/r)$ 得 $u_x\equiv1\bmod p$ 对 $x\le p$ 成立，且
$$
\frac{u_{x+p}}{u_x}
 =-\prod_{\substack{x\le r<x+p\\r\ne p}}(1-2p/r)
 \equiv-1\pmod {p^2}\qquad(1\le x\le p).
\tag{3}
$$
因为除去 $p$ 后倒数模 $p$ 取遍非零元。特别地 $u_{2p}=-1$ 给出 $u_p\equiv1\bmod p^2$。

对 $x\in I$ 置
$$
g_x(j)=x^m G_x(j)/p^m,\qquad
A_x=\sum_jv_jG_x(j),\qquad
S_x=p^m n! B m^n x^{-(2m-1)},\qquad r_x=A_x/S_x .
$$
把左坐标暂记为变量 $Z$。在单位上 $g_Z,r_Z$ 都有系数整且趋零的 Laurent 展开，且
$$
\overline{g_Z(j)}=1,\qquad
\overline{r_Z}=1-Z^{p-1}Y^{p-1}/3.
\tag{4}
$$
第一式由 (2) 直接得到。第二式使用素数幂稿 (7) 的**展开恒等式**，其推导仅需 $v(m/Z)>0$，这里分子分母多出的 $p^m$ 已经相消。详言之，令 $H_b(\ell,\dots,n)$ 为完全齐次对称多项式，花括号为第二类 Stirling 数，则
$$
r_Z=\sum_{\ell=0}^n\frac{(Z\epsilon)^\ell}{\ell!}
 \sum_{b,d\ge0}(-m/Z)^{b+d}m^b H_b(\ell,\dots,n)
   \frac{\binom{2n-\ell+b+d}{n+d}}B
   \left\{\begin{matrix}n+d\\n\end{matrix}\right\}.
$$
由 $B=\frac{2p}{4p-1}\binom{4p-1}{2p-1}$ 和 Lucas 定理，$v(B)=1,\ B/p\equiv-6\bmod p$。所以 $b>0$ 或 $d\ge2$ 以及 $\ell d>0$ 的项均为 $O_{>0}$。$b=\ell=0,d=1$ 的项等于 $-(m/Z)(2m-1)(m-1)/2$，也消失。余下 $b=d=0$，因 $n$ 末位为 $p-1$，只有 $\ell\equiv p-1\bmod p$ 才能使 $\binom{2n-\ell}n$ 不被 $p$ 整除。除常数外只有 $\ell=p-1$ 留下，$\ell=2p-1$ 的数位和已大于 $p-1$。此时 $\binom{3p-1}{2p-1}\equiv2\bmod p$ 且 $\pi^{p-1}/(p-1)!\equiv p\bmod p^2$，得 (4)。

对 $I$ 上的左对角块取 Schur 补，提出 $\prod_{x\in I}u_xS_xr_x$。余下右块中普通左点产生的部分为
$$
E_{jk}=\mathbf1_{\{j=k\}}v_j\sum_{x\in I}u_xG_x(j)
       -v_jv_k\kappa\sum_{x\in I}u_x\frac{g_x(j)g_x(k)}{x r_x},
\qquad \kappa=\frac{p^m}{n! B m^n},\quad v(\kappa)=-1 .
\tag{5}
$$
记 $f(Z)=g_Z(j)g_Z(k)/(Zr_Z)$。在每个 $x=1,\dots,p-1$ 附近把 $Z=x+h$ 代入，$r_x$ 是 Gauss 单位，故 $f$ 对 $h$ 有整系数 Taylor 展开。由 (3) 和 $u_x\equiv1\bmod p$，
$$
u_x f(x)+u_{x+p} f(x+p)=-p f'(x)+O_{\ge2}.
$$
式 (4) 给出 $\overline{f'(x)}=-x^{-2}/R(Y)^2$，因为 $Z\overline{r_Z}$ 的形式导数为一。对所有 $x$ 求和后约化为零，因 $p\ge5$。故 $E=O_{>0}$。

对任意 $0\le j_0<p$，置 $j_1=j_0+p,\ \gamma=v_{j_0}/v_{j_1},\ z=e_{j_0}-\gamma e_{j_1}$。还有
$$
E z=O_{>1},\qquad z^T E z=O_{>3}.
\tag{6}
$$
事实上 $g_x(j_0)-g_x(j_1)=O_{>2}$。式 (2) 的自变量相差 $2p^2$，$\Psi$ 的非常数项另有正赋值，逆分母乘积的一阶变分带有 $m$ 个模 $p$ 全相等的倒数之和，二阶以上已有至少四的赋值。于是 (5) 的第二项每用一次 $z$ 就产生一个这样的差，$\kappa$ 只损一位。第一项对角上原有赋值至少 $m$，足够。

## 3　两条特殊左行与一对退化右点

删去左点 $2p$ 后，记左点 $p$ 的坐标为 $\xi$，右点坐标为 $\eta_j$。余下的二次型为
$$
\sum_{j=0}^n [a_j(\xi-\eta_j)^2+b_j\eta_j^2]+\eta^TE\eta .
\tag{7}
$$
这里对 $\lambda=1,2$ 记
$$
F_\lambda(j)=\frac1{\prod_{s=0}^n(\lambda+2j+4ps)},\qquad
\widetilde F_\lambda(j)=F_\lambda(j)\Psi(p(\lambda+2j)),
$$
$$
a_j=v_j u_p\widetilde F_1(j),\qquad b_j=-v_j\widetilde F_2(j),\qquad
d_j=a_j+b_j .
$$
以上直接利用 $G_{\lambda p}(j)=\widetilde F_\lambda(j)$。若把 $d_j$ 全部当作可逆的单位，会遗漏以下三类中的第一类与第三类。

### 3.1　四个有极点的指标

$p\mid\lambda+2j$ 时称之为极点。$\lambda+2j$ 取遍 $1,\dots,4p$，对应 $lp$ 的 $l=1,2,3,4$ 各出现一次，且落在四个不同的 $j$。每个这样的 $d_j$ 恰有一个负赋值的加数。在 $\lambda=1$ 的极点作坐标替换 $\eta_j\gets\eta_j+\xi$，使 $a_j$ 只落在该对角元上。在 $\lambda=2$ 的极点保持原状即可。这些行列变换的行列式因子为一，除这四个对角元外，所有条目均整。

记这四个 $d_j$ 的乘积为 $P_*$。由 (2) 及
$\prod_{l=1}^4\prod_{s=0}^{m-1}(l+4s)=(8p)!$，
$$
v(P_*)=-4m-v_p((8p)!),\qquad
\overline{p^{-v(P_*)}P_*}=\frac1{\overline{U(8!)}}.
\tag{8}
$$
确实，四个 $v_j$ 可按间距 $p$ 分两对，模 $p$ 乘积为一，$u_p^2(-1)^2$ 亦然。分母 $(8p)!$ 的单位部分取模 $p$，非 $p$ 倍数按八个整块给出 $(-1)^8$，剩下的单位为 $\overline{U(8!)}$。

### 3.2　普通单位对角元

对其余 $j$ 记 $A=1+2j$。用 $a^{-2p}=a^{-2}$ 对 $a\in\mathbf F_p^\times$ 成立，得
$$
\overline{d_j}=\overline{v_j}\left(\frac1{A^2}-\frac1{(A+1)^2}\right).
$$
唯一的零类为 $A\equiv-1/2$，即 $4j+3\equiv0\bmod p$，对应两个右点 $j_0<p,\ j_1=j_0+p$。去掉这两个点及四个极点后，剩下的 $\overline{d_j}$ 之积为 $1/256$。为此在 $\mathbf F_p\setminus\{0,-1,-1/2\}$ 上取积，$\prod(2A+1)=1,\ \prod A=\prod(A+1)=-2$，故每轮的无权部分为 $1/16$。这个集合取遍两轮，$v_j$ 的总符号为 $(-1)^{p-3}=1$。

### 3.3　两点同时退化时的一阶差与二阶主元

以下 $\gamma,z$ 取 (6) 中上述特定的 $j_0,j_1$。需证
$$
d_{j_i}=O_{>1},\quad
a_{j_0}-\gamma a_{j_1}=O_{\ge2},\quad
d_{j_0}+\gamma^2d_{j_1}=-64p^2+O_{>2}.
\tag{9}
$$
对 $j=j_i$ 定义
$$
D(j)=u_p\widetilde F_1(j)-\widetilde F_2(j),\qquad
L_j=4j+3+4p(m-1)\in p\mathbf Z .
$$
把 $F_2$ 的乘积按 $s\leftrightarrow n-s$ 倒转并用 $m$ 偶，得到
$$
F_2(j)=F_1(j)\prod_{s=0}^n\left(1-\frac{L_j}{A+4ps}\right)^{-1}.
$$
关于 $L_j$ 的一次系数为 $\sum_s1/(A+4ps)\equiv2p/A\bmod p^2$，因为 $\sum_s s=p(2p-1)$。二次系数模 $p$ 为 $\binom{m+1}2/A^2=0$。从 $A\equiv-1/2,\ F_1(j)\equiv4\bmod p$ 得
$$
F_1(j)-F_2(j)\equiv -2p L_j F_1(j)/A\equiv16p L_j\pmod {p^3}.
$$
而 $F_\lambda(j_1)-F_\lambda(j_0)=O_{\ge2}$，因每因子自变量平移 $2p$，一次系数含模 $p$ 为零的倒数和。在两点上 $\Psi(p(\lambda+2j))-1=O_{>1}$，且此误差在两点的差为 $O_{>2}$，由 (2) 各项有正赋值系数且自变量平移 $2p^2$ 即知。连同 $u_p\equiv1\bmod p^2$，可知 $D(j_i)=O_{>1}$ 并有
$$
D(j_0)-D(j_1)=16p(L_{j_0}-L_{j_1})+O_{>2}=-64p^2+O_{>2}.
$$
这里 $u_p-1$ 乘 $F_1$ 及 $\Psi-1$ 引入的修正项在两点相减后均为 $O_{>2}$。由 $d_j=v_jD(j)$，$v_{j_0}\equiv1\bmod p$，$\gamma\equiv-1\bmod p^2$，即有 (9) 的末式。前两式也由同一组估计得出。

将这两个右点的基向量换为 $e_{j_0},z/p$，其余保持不动，对 (7) 作合同变换，行列式乘以 $\gamma^2/p^2$。这时 $z/p$ 对角元约化为 $-64$，与其余各坐标的交叉项均约化为零。与 $\xi$ 及 $e_{j_0}$ 的交叉分别用 (9) 的第二式和第一式，$E$ 及极点平移造成的项均用 (6)。再将每个极点行各除以相应的 $d_j$。约化后四行均只留单位对角元一，沿它们展开。余下的 $e_{j_0}$ 行列仅在与 $\xi$ 交叉的位置约化为 $-4$，自己的对角元为零。沿这行列展开，其他普通右点只贡献 §3.2 的对角乘积。故变换后行列式的剩余值为
$$
(-64)\cdot(-16)\cdot\frac1{256}=4.
$$
撤回变换，因 $\overline{\gamma^2}=1$，结合 (8) 得 (7) 的矩阵行列式的赋值及首位分别为
$$
2-4m-v_p((8p)!),\qquad \frac4{\overline{U(8!)}} .
\tag{10}
$$

## 4　合并以及最近根的剩余类

$n!$ 的赋值为一、单位模 $p$ 为一。故 $C/p^m$ 的赋值为 $n$、单位模 $p$ 为 $2^{2n}=4$，取 $2m-1$ 次幂后首位为 $64$。每个普通左点贡献的因子 $u_xS_xr_x$ 赋值为 $m+1+1+n=4p+1$，首位为 $-12\overline{u_x}x^{-3}R(Y)$。$I$ 中每个非零剩余类有两个代表，符号总积为一，合并首位为 $R(Y)^{2p-2}$。再乘 (10)，总赋值为
$$
(2p-1)(4p-1)+(2p-2)(4p+1)+2-8p-v_p((8p)!)=\nu .
$$
总首位恰为 (1) 的右端，证毕。

式 (1) 的常数项为单位，故 $Y$ 的根不可能有正赋值。归一多项式在分裂域中写成常数项乘 $\prod_\alpha(1-Y/\alpha)$ 后，负赋值根对应的因子约化为一。故赋值为零的根的个数按重数计恰为约化次数 $2(p-1)^2$。换回 $t$ 即得首段的最近根结论。

进一步，$R$ 有 $p-1$ 个不同的剩余根，每个剩余类承载 $2p-2$ 个最近根。每个剩余根 $\beta$ 满足 $\beta^p=3\beta$，所以 $\beta$ 的剩余域次数为 $\operatorname{ord}_p(3)$。若有限扩张 $K/\mathbf Q_p$ 含一个最近的 $t$，则 $p-1$ 整除 $K$ 的分歧指数，且 $\operatorname{ord}_p(3)$ 整除 $K(\pi)$ 的剩余域次数。后者使用 $Y=(1-t)/(m^2\pi)$。

## 5　原矩阵复算

[verify.py](verify.py) 续用[素数幂稿的作者复算](https://github.com/awdawmip/enterprise-math/blob/3a48881a40bd5bd6337f554500160353d3a4e8da/research_notes/portfolio/2026-12-12_r50/ap_cofactor/verify.py)的模素数幂消元方法。这里全程从 $H_t$ 的原始交错和构造边，删去原规定的最后一个右点，包括所有通向已删点的对角贡献。程序没有使用 §§2–3 的分块约化，样本为 $m=6,10,14,22,26,34,38$。

令 $t=1-pm^2h$，每行除以 $p^{b_i}$，其中 $b_i$ 是该点所有入射边在 $t=1$ 的最小赋值。记 $\sigma=\sum_i b_i$，$\mathcal P(h)=p^{-\sigma}\tau_m(1-pm^2h)$。由 (2) 用 $ph$ 代入 $\epsilon$，每条边除以其端点处的值后是整系数多项式，常数项为一、其余系数被 $p$ 整除。故 $\mathcal P\in\mathbf Z_p[h]$。每个采样点直接求原边权的通分分子，提取端点的 $p$ 幂并检查整除及首位非零。求行列式时每列选最小赋值 $e$ 的主元，提出 $p^e$ 并把工作精度相应减少 $e$，只逆单位。若当前列全零模现精度，则连同已提出的因子，整个行列式模原精度为零。

* 端点所需模数为 $p^K$，$K=\nu-\sigma+1$。在 $p=3$ 另取 $K=100-\sigma+1=66$ 作直接检查，不使用 (1)。此时 $\sigma=35$，实算 $v_3(\tau_6(1))=79$ 且首位为一，故 $m=6$ 也得非零。
* 在 $p=5,7$ 还重建整条首边。记 $D=n(2m-1)$ 为次数上界，取 $K=\nu-\sigma+D+v_p(D!)+1$。采样 $h=0,\ldots,D$，用 Newton 差分除以各阶乘，精度损失最多 $v_p(D!)$，再以整数运算转成单项式基，另用 $h=-1$ 核对。得到的 $c_i=[h^i]\mathcal P$ 逐项检查
$$
(p-1)\big(\sigma+v_p(c_i)-\nu-i\big)+i\ \ge\ 0 .
$$
  这是换元 $h=\pi Y/p$ 后的高度。若系数在现精度下为零，则以上高度严格为正。高度为零时 $p-1\mid i$，其首位应取 $(-1)^{i/(p-1)}\overline{U(c_i)}$。由此重建**所有**非零剩余系数，对比 (1) 的右端，首边长度分别为 $32,72$。

在本目录运行

```sh
python3 -BI -S verify.py | cmp - results.json
```

[输出](results.json)记录实算赋值、首位、行缩放指数之和、模数指数及两例的非零剩余系数。全程仅需 Python 标准库，需启用断言。前述计算为作者自检。

**下步。** 在 $m=hp$、$2<h<p/2$ 时特殊左行数为 $h$。先按右点模 $p$ 的剩余类定位
$$
\sum_{\lambda=1}^h(-1)^{\lambda-1}\binom{h-1}{\lambda-1}(\lambda+hj)^{-h}
$$
的极点与零点，再研究零点所在 $h$ 个右坐标的合消。这里的二点基变换不足以推出该情形的结论。
