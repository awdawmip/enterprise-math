# 全行的有符号 Poisson 展开

记号见[正文](README.md)。本节证明全行式 (1)，并保留一个较宽的角度权版本供恢复平方自由行。对任一固定 $0<\delta<1/2$，以下两种情形统一记误差计费量为 $D'$。

- 任意输入且 $B^{1+\delta}\le A\le B^{2-\delta}$ 时取 $D'=D(b)$。
- $b=\Gamma$ 为[前稿式 (8)](../cubic_prime/phase.md)的允许权时，可取 $B^{1-\epsilon_0}\le A\le B^{2-\delta}$，其中 $\epsilon_0>0$ 充分小。此时取 $D'=B$。小导子因子、乘积和共轭所需余量按[端点证明](boundary.md)预留。

两种情形均可将式 (1) 的误差写为 $O(RB^{-\kappa}D')$。下文的各个正节省可取较小公共值。第二种情形 $D(b)\ll B(\log B)^C$，其余固定幂误差可吸收这些对数。

## 1. 从非对角扩展到完整矩阵

对 $\pi\ne\rho$，应用[冻结稿 Poisson 公式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L171-L213)，取 $d=m=f=1$。非对角中 $b_\pi\overline{b_\rho}$ 的系数为

$$
 \frac A{9\sqrt{N\pi N\rho}}\sum_{0\ne y\in\mathcal O}
 e^{2\pi i\operatorname{Tr}(y/(3\lambda))}
 \widehat W\left(\frac{y\sqrt A}{3\lambda\pi\rho}\right)
 \chi_\pi(y)\overline{\chi_\rho(y)} .                                     \tag{4}
$$

采用 $\widehat W(z)=\int W(x)e^{-2\pi i\operatorname{Tr}(xz)}d\mathfrak m(x)$。两素元的 CRT 因子由互反消去，Gauss 因子也相消。零频为零。

原对角代价 $O(AD(b))$。把右式形式扩展到 $\pi=\rho$，由快速衰减，补上的代价 $\ll(A/B)HD(b)=BD(b)$。两者相对 $R D(b)$ 都省固定幂，因为 $A/R=(A/B^2)^{1/3}$，$B/R=(B/A^2)^{1/3}$。以下一直在这个完整的形式矩阵上做分离。

唯一写

$$
 y=\zeta\lambda^{i+3r}t j^3,\qquad \zeta\in\{\pm1,\pm\omega,\pm\omega^2\},
 \quad i=0,1,2,\quad r\ge0,\quad t=pq^2\in\mathcal T,
$$
其中 $j$ 是主生成元。这是先抽出 $\lambda$ 的精确次数，再对其余各素指数除以 3。$j$ 与 $t$ 可有公因子。

## 2. 大的 $Nt$ 省固定幂

固定充分小的 $\alpha>0$，暂限 $Nt>B^\alpha$。在频率范数 $Ny\asymp J$ 的二进层上，由快速衰减可截至 $J\le HB^\epsilon$，$\epsilon>0$ 可取任意小。层外用 $\|b\|_1^2\ll B D(b)$ 和格点数即可。于是 $Nj\ll J^{1/3}<B$，立方因子在所有列上的特征值为 1。

对 $N\pi/B,N\rho/B$ 做两变量 Mellin 分离。更明确地，在 $[1,2]$ 的固定稍大紧区间中乘光滑截断，等于一的区间覆盖 $[1,2]$。由于径向性，核的变动参数只有 $Ny/J$ 及两个范数比。对这两个范数比作 Mellin 变换，任意固定 $m$ 的共同包络为
$$
 \ll_m (A/B)(1+J/H)^{-m}(1+|u|+|v|)^{-m},
$$
此式含 (4) 的前置因子。包络由分部积分得到，对 $Ny/J$ 一致。取 $|u|,|v|\le B^\epsilon$，尾部可用平凡界。两侧和的乘积以各自绝对值平方的平均控制，外部加性相位在这一步取绝对值。

固定 $\zeta,i$，取 $Np\asymp P,Nq\asymp Q$。各 $p,q$ 对应的 $\lambda^r j$ 不超过 $O((J/(PQ^2))^{1/3})$ 个。故需要的矩为

$$
 T(P,Q)=\sum_{\substack{p,q\ {\rm squarefree}\\(p,q)=1}}
       \left|\sum_{\pi}b'_\pi\chi_\pi(pq^2)\right|^2,\qquad
 b'_\pi=b_\pi\chi_\pi(\zeta\lambda^i)(N\pi/B)^{iu}.                       \tag{5}
$$

其中 $p,q$ 在所述层内，可放宽到整层。所需结论是
$$
                T(P,Q)\ll B^{1-\sigma} D' (PQ^2)^{1/3}                    \tag{6}
$$
对某个 $\sigma>0$ 一致成立。因 $(A/B)B H^{1/3}=R$，恢复频率个数后，$J$ 层带权 $(J/H)^{1/3}(1+J/H)^{-m}$ 绝对可和。$P,Q$ 分层只有对数损失。

**证明 (6)。** 采用[冻结稿普通和三次大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L196)。本节输入全为素元，三次大筛的两边平方自由条件直接成立。考察 $\epsilon$ 趋零的假想违例，在角度权情形还令 $\epsilon_0$ 趋零。过子列取 $x=\lim\log_B P,\ z=\lim\log_B Q$，则 $\alpha\le x+2z\le1$，任意输入情形甚至有 $x+2z\le1-\delta$。

若 $x>z$，固定 $q$ 后用三次大筛。相对 $B D' (PQ^2)^{1/3}$，三个上界指数为
$$
            (2x+z)/3-1,\qquad (z-x)/3,\qquad (x+z-1)/3.
$$
只有 $(1,0)$ 可能不省。若 $z>x$，固定 $p$ 时三个指数为 $(2x+z)/3-1,\,2(x-z)/3,\,(2x-1)/3$，均严格为负。两者相等时普通大筛给 $-x,3x-1$，仅剩 $(1/3,1/3)$。每处先得到严格间隙，再把大筛的小幂损失取足够小。任意输入情形的两个例外都已被 $1-\delta$ 排除。角度权情形的第一邻域由[单素元角度矩](../cubic_prime/phase.md)式 (9) 排除，第二邻域由[混合导子式 (1)](../cubic_prime/mixed.md)排除。取 $\epsilon$ 足够小，附加范数高度不越过角度权的预留范围。故对某组固定 $\epsilon,\epsilon_0,\sigma>0$，(6) 一致成立。

## 3. 小的 $Nt$ 保留符号

设 $Nt\le B^\alpha$，令
$$
        K=\left(\frac{N\pi N\rho}{A\cdot3^i Nt}\right)^{1/3}.
$$
$K\gg B^{(\delta-\alpha)/3}$。对 $j$ 求和时可略去 $(j,\pi\rho)=1$，误差任意幂小，因为 $Nj\ge B$ 的非零项已在 (4) 的快速衰减尾部。$j\equiv1\bmod3$ 给 $j^3\equiv1\bmod 3\lambda$。故 $r=0$ 时加性相位为
$$
           e^{2\pi i\operatorname{Tr}(\zeta\lambda^i/(3\lambda))},
$$
其中 $t$ 可去掉，因为 $t\equiv1\bmod3$，而 $1/\lambda$ 属于迹对偶格。$r\ge1$ 时相位恒为一，理由是 $3\lambda=-\lambda^3$。

在固定 $r$ 上，删去相位和剩余符号后，$j$ 的和为
$$
        \frac{K3^{-r}}3\,J_W
                  +O\left(1+(K3^{-r})^{1/2}\right),
 \qquad J_W=\int_{\mathbb C}\widehat W(z^3)\,d\mathfrak m(z).
$$
这是尺度平方为 $3K3^{-r}$ 的格点 Riemann 和，主生成元密度为 $1/9$。对 $3^r\le K$ 直接求和，误差 $O(K^{1/2})$。其后实际和由 Schwartz 衰减合计 $O(1)$，主项几何尾也为 $O(1)$。由[冻结稿立方积分](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L540-L566)，$J_W=9 C_W$。

**符号决定四组权。** 固定 $\zeta$ 至正负号，两种符号的三次剩余值相同。写 $\zeta\lambda^i=a+b\omega$，则 $\operatorname{Tr}((a+b\omega)/\lambda)=b$，配对后的系数为
$$
        2\cos(2\pi b/3)+2\sum_{r\ge1}3^{-r}
        =2\cos(2\pi b/3)+1=3[3\mid b].
$$
对 $i=0$ 只留下 $\pm1$，对 $i=1$ 全部为零，对 $i=2$ 留下全部三对。每一保留对的主项是 $KJ_W$。代回 (4)，对应 $v=\eta t$ 的系数正好为
$$
              C_W A^{2/3}(Nv)^{-1/3}(N\pi N\rho)^{-1/6}.
$$
因而对 $\pi,\rho$ 求和就是正文 (1) 对应的平方。若提前对 (4) 取绝对值，就不能得到这一分歧因子。

对每个 $t$，$O(K^{1/2})$ 的总误差至多
$$
        O\big((A/B) H^{1/6}\|b\|_1^2\big)
         \ll R H^{-1/6}D(b).
$$
取 $0<\alpha<\delta/12$，共 $O(B^\alpha)$ 个 $t$，合计仍省固定幂。上限由 $Nt\le B^\alpha$ 换成 $Nv\le B^\alpha$ 及后续缩小截断，用下节完成。

## 4. 小扭转向量的统一上界

对任意固定 $0<\alpha<1/20$，
$$
         \sum_{\substack{v\in\mathcal V\\Nv\le 9 B^\alpha}}
                 |\langle b,b_v\rangle|^2\ll\frac{B}{\log B}D(b).           \tag{7}
$$

在四个 $\eta$ 组内分别证明。$\chi_\pi(\eta)$ 是共同列因子，范数权有界。对不同 $p q^2$，$\chi_\pi(pq^2)=\chi_p(\pi)\overline{\chi_q(\pi)}$ 由互反给出，有限特征互异。用[前稿投影证明第 2 节](../cubic_prime/obstruction.md)的 Selberg 权，取 $Z_0=B^{1/100}$，$\lambda_1=1,\ \sum_d|\lambda_d|\ll Z_0^2$，$Nd\le Z_0$。具体地，令 $\mathcal D_0$ 为这些平方自由主生成元，$\phi(k)$ 为理想 Euler 函数，$\mathcal G=\sum_{k\in\mathcal D_0}1/\phi(k)\gg\log B$，
$$
       \lambda_d=\frac{Nd}{\mathcal G}
                  \sum_{\substack{k\in\mathcal D_0\\d\mid k}}
                  \frac{\mu(k/d)\mu(k)}{\phi(k)} .
$$
把素元层扩大到所有主生成元 $n$，加平滑非负包络和 $\big(\sum_{d\mid n}\lambda_d\big)^2$。素元上该平方为 1。对所得行向量作 Gram。对角先用特征模至多一，再按[该文式 (6)](../cubic_prime/obstruction.md)展开，至多 $O(B/\mathcal G+Z_0^4\sqrt B)$。非对角在每个 $[d,f]$ 倍数上，若公共倍数击中任一模因子则为零。否则剩下一个非主特征和，模范数至多 $O(B^{2\alpha})$，按剩余类数格点得
$$
         O\big(Z_0^4(B^{2\alpha}+B^\alpha\sqrt B)\big)
$$
的逐项上界，包含了全部 $d,f$。乘 $O(B^\alpha)$ 行仍是 $o(B/\log B)$。绝对行和及对偶性给 (7)。

由 (7)，正文归一化的和中 $Nv>T$ 的尾部至多 $O(T^{-1/3}D(b)/\log B)$，这里始终限于上述小扭转范围。这证明了所有所需的截断变换。
