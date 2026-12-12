# 全部有限阶上的相容整数提升

沿用 [模型](model.md) 与 [整数种子](primitive.md)。给定一个局部 Artin $\mathbf C$ 代数 $R$，剩余域为 $\mathbf C$，以及把闭点送到 $o$ 的 $T$ 值点。记 $X=\mathcal A_R$，$i:A\hookrightarrow X$ 为闭纤维。$f=[2]+\sigma$ 在整个 $X$ 上有定义。

**命题。** 在中央纤维上一次选定下文所说的两个零同伦类后，对所有这样的 $R$ 可同时选出
$$
 D_R,S_R\in K_0(X),\qquad
 i^*(D_R,S_R)=(D,S),\qquad L(f^*)(D_R,S_R)=0,
 \tag{1}
$$
满足任意保持所给 $T$ 值点的底变换相容性。这里是完美复形的**整数** $K_0$，拉回为导出拉回。相容的是类。没有对各阶指定相容的复形或转移矩阵。

## 1　统一的相对消去式

设 $F_R=\operatorname{fib}(K(X)\to K(A))$。将证明
$$
 H_*(f^*)^{34}\,\pi_0 F_R=0,\qquad
 H_*(f^*)^{22}\,\pi_{-1}F_R=0 .
 \tag{2}
$$
$H_*(z)$ 是模型中的 47 次多项式。两个幂次不随 $R$ 的长度或嵌入维数增加。

由 [Cortiñas–Haesemeyer–Weibel，Definition 5.1、Theorem 6.1](https://arxiv.org/pdf/math/0703133v2)，特征零概形幂零理想的相对 Chern 特征给出谱等价
$$
 F_R\simeq HC(X,A)[1]\simeq HN(X,A).
$$
取此处的非连通代数 $K$ 理论和绝对底域 $\mathbf Q$ 上的同调。按该文的移位约定 $\pi_j F_R=HC_{j-1}(X,A)$。这些群本身是有理向量空间。使用到的自然性仅为与自态射拉回可交换。特别要控制两个**相对**普通循环同调群，直接从单个 $X$ 的负次群估计 $HC_{-1}(X,A)$ 会漏掉边界上的 $HC_0(A)$。

### 相对 Hochschild 同调层

先计算绝对同调层。对 $W$ 光滑于 $B$，这里 $(W,B)=(X,R)$ 或 $(A,\mathbf C)$，有自然有限滤过
$$
 \operatorname{gr}_c\mathscr H\!H_q(W/\mathbf Q)=
 \Omega^c_{W/B}\otimes_B HH_{q-c}(B/\mathbf Q),
 \qquad 0\le c\le\min(q,6).
 \tag{3}
$$
在仿射环 $S$ 上用 $HH_{q-j}(B/\mathbf Q)$ 与 $j$ 个一次绝对微分的 shuffle 积、允许 $S$ 系数，$j\le c$，生成第 $c$ 层。改变一次相对微分的提升只会影响较低层，所以有从右边到滤商的自然满射。多项式环的情形由域 $\mathbf Q$ 上的 Hochschild Künneth 公式和多项式环对角的 Koszul 解消给出同构。这里没有对可能奇异的 $B$ 用光滑公式。

该同构按 étale 坐标局部成立。具体地对 étale 的 $S\to S'$，令 $S^e=S\otimes_{\mathbf Q}S$。平坦换基给出
$$
 S'\otimes_S HH_q(S/\mathbf Q)
 \simeq \operatorname{Tor}^{S^e}_q(S,S')
 \simeq \operatorname{Tor}^{(S')^e}_q(S'\otimes_S S',S')
 \simeq HH_q(S'/\mathbf Q).
$$
末步使用仿射 étale 对角开闭，补项与对角的 Tor 全零。这些映射保持乘积和一次微分，证明 (3)。

现在同时给 $X$ 和 $A$ 取同一组 étale 坐标及其限制。$R\to\mathbf C$ 有 $\mathbf C$ 代数截面，故每个次数的底环 Hochschild 同调映射满。由 (3) 的各级满射，$X\to A$ 表示的限制在同调层上满且严格保持滤过。结合相对长正合列得
$$
 \mathscr H\!H_q(X,A)=0\ (q<0),\qquad
 \operatorname{gr}_c\mathscr H\!H_q(X,A)
 =\Omega^c_{X/R}\otimes_R
 \ker\big(HH_{q-c}(R/\mathbf Q)\to HH_{q-c}(\mathbf C/\mathbf Q)\big).
 \tag{4}
$$
这里用 $X,A$ 的相同底空间，右边再用 $\Omega^c_{X/R}$ 对 $R$ 的平坦性。只需底环有截面，完全不需要 $X\to A$ 有几何收缩。此处相对滤过直接除去了可能从零次同调进入的额外特征值。

### 不按底环长度加幂

对任意 $R$ 模 $M$，
$$
 H^p(X,\Omega^c_{X/R}\otimes_R M)
   =H^p(X,\Omega^c_{X/R})\otimes_R M,\qquad
 H^p(X,\Omega^c_{X/R})=
 \wedge^c H^0(X,\Omega^1_{X/R})\otimes_R\wedge^p H^1(X,\mathcal O_X).
 \tag{5}
$$
所用的是阿贝尔概形的不变微分平凡化及结构层上同调的外代数定理。也可先在光滑复基底 $T$ 上用各纤维共同的 Hodge 数和上同调换基得到这些向量丛，外积同构逐纤维检验，再任意换基到 $R$。有限仿射覆盖给出有界平坦 Čech 复形，上同调模均自由，故再张量任意 $M$ 仍有第一式。

两个一次模上 $f^*=2+\sigma^*$。这是因为一次不变微分和 $H^1(\mathcal O)$ 对加法都是本原的，后者亦可由乘积的 Künneth 分解及两轴限制得到。$\sigma^{*2}=-1$，两根在 $R$ 上之差可逆，特征子模的秩由闭纤维知各三。故 (5) 中 $f^*$ 的特征值为 $\alpha^u\bar\alpha^v$，能取 $(u,v)=(6,0),(0,6)$ 的情形只可能是 $p=c=3$。特别，若 $q<p$，(4) 中 $c\le q<p$，每个滤商的 $p$ 次上同调都由 $H_*(f^*)$ 消去一次，和 $M$ 无关。

局部到整体谱序列
$$
 H^p(X,\mathscr H\!H_q(X,A))\ \Longrightarrow\ HH_{q-p}(X,A)
$$
每条对角线至多七项。由子商和扩张，$HH_{-j}(X,A)$ 对 $1\le j\le6$ 可用的消去幂是
$$
 e_j=\sum_{p=j}^6(p-j+1),\qquad
 (e_1,\ldots,e_6)=(21,15,10,6,3,1).
$$
相对普通循环同调在低于 $-6$ 时也为零。仿射局部普通循环同调无负次，零次限制满，故相对项在仿射上无负次，随后用 Zariski 上同调维数六即可。由相对 Connes 正合列
$$
 HH_n(X,A)\longrightarrow HC_n(X,A)\longrightarrow HC_{n-2}(X,A)
$$
逐级相加，得到 $21+10+3=34$ 与 $15+6+1=22$，这就是 (2)。

## 2　一次选择中央零同伦

对带 $f^*$ 自映射的谱 $Y$，记
$$
 B(Y)=\operatorname{fib}\big(L(f^*):Y\to Y\big).
$$
在谱的稳定范畴内这是正合构造。取底变换、限制与 $f^*$ 的标准拉回相容同构，因而也可自然地对这些图取同伦纤维。

由 (2)、$\gcd(L,H_*)=1$ 及相对群唯一可除性，$L(f^*)$ 在 $\pi_0F_R,\pi_{-1}F_R$ 上均可逆。因此
$$
 \pi_{-1}B(F_R)=0,\qquad
 \pi_0B(F_R)\longrightarrow\pi_0F_R\ \text{为零}.
$$
由 [整数等式](primitive.md) (1)，可在 $\pi_0 B(K(A))$ 上一次选择 $D,S$ 的前像。前像的选择包含对 $L(f^*)$ 作用结果的零同伦信息。应用纤维序列
$$
 B(F_R)\longrightarrow B(K(X))\longrightarrow B(K(A))
$$
知这两个前像均能提升。任意两次提升之差来自 $\pi_0B(F_R)$，故忘掉零同伦信息后在 $K_0(X)$ 中的差为零。这就定义了 (1)。拉到另一底环后仍是同一中央前像的提升，唯一性给出底变换相容。

这里没有假定 $K_0(X)\to K_0(A)$ 的核是有理向量空间。该核是 $\pi_0F_R$ 的像，可能要商去 $K_1(A)$ 的边界。上述同伦纤维保证了**先固定中央前像**以后再取整数类的唯一性。不同中央选择在有理化后相同，下面还给出统一乘数。

## 3　一个统一的清除常数

取
$$
 \lambda=\alpha^6=-117+44i,\qquad
 C(z)=H_*(z)^{34},\qquad c=|C(\lambda)|^2\in\mathbf Z_{>0},\qquad
 J(z)=C(z)C(-234-z).
$$
则 $J(z)\equiv c\bmod L(z)$，因为 $-234-\lambda=\bar\lambda$，且 $L$ 首一。由 (2)，$J(f^*)$ 消去 $K_0(X)\to K_0(A)$ 的整个核。因此对任意整数 $a,b$，若 $\xi|_A=aD+bS$，就有
$$
 J(f^*)\xi=c(aD_R+bS_R)\qquad\text{于 }K_0(X).
 \tag{6}
$$
特别，更改中央零同伦选择造成的差都被同一整数 $c$ 杀掉。此式可直接用于总族上代数类的有限阶限制，不必逐阶清分母。
