# 单素元三次 Gauss 矩阵的极限谱与校正后残差

母题 `MP-OAI023-CUBIC-GAUSS`，关联[校正平方](../../../../research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)。承接 [R50 正平方](https://github.com/awdawmip/enterprise-math/blob/45c92a687e0b3e7aa230fde4981f0c12c3e95cef/research_notes/portfolio/2026-12-12_r50/cubic/README.md)和[单素元例外矩](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/README.md)。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 条件推导及有限核对，未独立审查、未准入。采用经典复数与 Eisenstein 整数，保留 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED` 标记，不作原生 BRC 推论。

**结果。** 当外变量比单素元长度大一个固定幂且比长度平方小一个固定幂时，任意复输入的整个 Gram 算子有显式近似，误差在算子范数中省固定幂。由此求出极限奇异值、最佳秩截断误差及原模型校正后的首值。奇异值的相对渐近对前 $B^\xi$ 个序号一致，$\xi>0$ 固定。平方自由输出的首项校正只消去一个方向，剩余最大奇异值的平方与原值之比趋于 $(16/125)^{1/3}$。即使继续校正一批平方自由小导子，仍会留下来自 3 的分歧处的三重项。

当两边长度相当时，同一展开适用于[前稿两分量误差](../cubic_prime/phase.md)。这给出实际平方能量再除以一个对数的上界，以及任意输入矩阵前 $B^\xi$ 个奇异值的同尺度下界。**平衡端点的任意输入算子上界仍开。**

## 1. 固定矩阵

$\mathcal O=\mathbb Z[\omega],\ \omega=e^{2\pi i/3},\ \lambda=\sqrt{-3}=1+2\omega,\ Nz=|z|^2$。除全格和明确列出的因子外，理想均与 3 互素，按 $1\bmod3$ 的唯一主生成元计，分裂的共轭标签分开。$\chi_\pi(x)$ 为三次剩余符号，非互素时取零，分母乘法延拓。沿用[冻结外稿的规范](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L1-L85)

$$
 G(n)=\frac1{\sqrt{Nn}}\sum_{x\bmod n}\chi_n(x)e^{2\pi i\operatorname{Tr}(x/n)},
 \quad |G(n)|=\mu^2(n),\quad G(mn)=G(m)G(n)\overline{\chi_n(m)} .
$$

取 $B\to\infty$，输入为主素元集 $\mathcal P_B=\{\pi:B\le N\pi\le2B\}$ 上的复向量 $b$，$D(b)=\sum|b_\pi|^2$，内积对第一位置线性。定义

$$
 F(b)(a)=\sum_{\pi\in\mathcal P_B} b_\pi G(\pi)\overline{\chi_\pi(a)} ,
 \qquad R=(AB)^{2/3},\qquad H=B^2/A.
$$

$W$ 为固定非负非零光滑径向函数，支撑在复平面上避开零点的紧环带。令 $W_A(a)=W(a/\sqrt A)$。下标 $0$ 与 $*$ 分别表示全部主生成元及平方自由主生成元作行，行空间带权 $W_A$，只取正权行。因此 Gram 算子 $F^*F$ 的二次型为 $\|F(b)\|_s^2=\sum_a W_A(a)\mu_s(a)|F(b)(a)|^2$，其中 $\mu_0=1,\ \mu_*=\mu^2$。记

$$
 c_*=\frac{(2\pi)^{2/3}}{3\Gamma(2/3)},\qquad
 d\mathfrak m(z)=\frac2{\sqrt3}\,d\Re z\,d\Im z,\qquad
 C_W=\frac{c_*^2}9\int_{\mathbb C}W(z)|z|^{-2/3}\,d\mathfrak m(z).
$$

## 2. 四种扭转与二次型展开

设 $\mathcal T$ 为所有无立方因子的主生成元，含 1。每个 $t\in\mathcal T$ 唯一写作 $pq^2$，其中 $p,q$ 平方自由且互素。定义

$$
\begin{split}
 \mathcal V&=\{\eta t:t\in\mathcal T,\ \eta\in\{1,-3,-3\omega,-3\omega^2\}\},\\
 b_v(\pi)&=(N\pi/B)^{-1/6}\overline{\chi_\pi(v)},\qquad
 \mathcal D=\prod_{\rho\nmid3}(1-(N\rho)^{-2}),\\
 d_0(v)&=(Nv)^{-1/3},\qquad
 d_*(v)=\mathcal D\,(Nv)^{-1/3}\prod_{\rho\mid t}(1+1/N\rho)^{-1}
 \quad(v=\eta t).
\end{split}
$$

乘积中 $\rho$ 遍历主素元。固定 $0<\delta<1/2$。当
$$
                   B^{1+\delta}\le A\le B^{2-\delta},                    \tag{I}
$$
存在 $h,\kappa>0$，对 $s=0,*$ 和**任意** $b$ 一致有

$$
 \boxed{\displaystyle
 \|F(b)\|_s^2=\frac{C_W R}B
   \sum_{\substack{v\in\mathcal V\\Nv\le B^h}} d_s(v)|\langle b,b_v\rangle|^2
            +O(R B^{-\kappa}D(b)).}                                      \tag{1}
$$

没有除数界、高度、角度或小导子消去条件。$h$ 可换为任意较小的固定正数，$\kappa$ 相应缩小。证明见[全行的 Poisson 展开](poisson.md)和[平方自由恢复](squarefree.md)。

对平方自由 $u$ 定义
$$
 M_u(b)(a)=c_*\overline{G(au)}(N(au))^{-1/6}
   \sum_{\pi\in\mathcal P_B}b_\pi\chi_\pi(u)(N\pi)^{-1/6}.
$$
$M_1$ 即冻结外稿的原模型。存在固定 $0<r<h$，对任意 $\mathcal U\subset\{u:\mu^2(u)=1,\ Nu\le B^r\}$，令 $F_{\mathcal U}=F-\sum_{u\in\mathcal U}M_u$。则 (1) 对 $F_{\mathcal U}$ 仍成立，对 $u\in\mathcal U$ 将权 $d_s(u)$ 减去 $d_*(u)$，误差中的 $\kappa$ 可缩小。包括空集、仅含 1 及整批删去。证明见[校正项](correction.md)。

## 3. 极限谱与实际误差

将 $d_s(v)$ 按重数从大到小排列成 $d_{s,j}$。以 $\sigma_j$ 表示第 $j$ 个奇异值。置
$$
       I=\int_1^2 x^{-1/3}\,dx,\qquad L=\log B .
$$
在 (I) 上，对每个固定 $j\ge1$，
$$
             \lim_{B\to\infty}\frac{L\,\sigma_j(F)^2}{C_W I R}=d_{s,j}.    \tag{2}
$$
校正固定集合时，或取全部 $Nu\le B^r$ 的平方自由校正时，把相应标签的权改为 $d_s(u)-d_*(u)$ 后重新排列并去掉零。对平方自由行，前五项除以 $\mathcal D$ 为
$$
                    1,\quad (16/125)^{1/3},\quad
              9^{-1/3},\quad9^{-1/3},\quad9^{-1/3}.
$$
分别来自 $1,-2,-3,-3\omega,-3\omega^2$。其中后三个标签的素因子只在 3 上，不能由主生成元的平方自由 $u$ 校正。固定秩 $j-1$ 的最佳算子逼近误差平方由 (2) 第 $j$ 项给出。极限序列另有 $d_{s,j}\sim c_s j^{-1/3}$。对未校正、固定有限校正和全部小平方自由校正，存在 $\xi>0$ 使 (2) 左侧除以对应的右侧后，对 $1\le j\le B^\xi$ 一致趋于 1。关键是对多项式个小扭转给出[素元 Gram 阵的偏差平方和](gram.md)，再用[低秩扰动及谱尾计数](spectrum.md)。

当 $B\le A\le B^{2-\delta}$，对[前稿允许的角度及高度权](../cubic_prime/phase.md)取 $b=\Gamma_0+\overline G\,\Gamma_1$。平方自由行的 (1) 与上述校正继续成立，误差换为 $O(RB^{1-\kappa})$。全行要另加一组来自原变量立方倍数的正项。两种行集在校正前后都得到

$$
              \|F_{\mathcal U}(b)\|_s^2
                 \ll R\big(D(b)/L+B^{1-\kappa}\big).                      \tag{3}
$$

在更宽区间，(2) 的对应下界对前 $B^\xi$ 个序号一致成立，允许缩小 $\xi$。以上延伸的具体适用条件和全行附加项见[端点证明](boundary.md)。

## 4. 证据边界和复算

冻结外稿为 [openai/math 的 adc7f12](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections)。[原色散命题](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L53-L81)在 (SW) 和粗糙性等条件下提取立方频率并作单项校正。本轮沿用其 Poisson 和立方积分常数、普通与三次大筛、Type I 比较。下文保留非主三次类，另算分歧处的有符号平均、平方自由行的局部密度与任意单素元输入的谱。谱极限另用该稿列明的固定域素理想定理及其 Siegel–Walfisz 形式。[各项输入的冻结 blob 表](../cubic_prime/README.md)及证明中的行号链接供复核。未据此改写外稿或断言文献优先权。

[程序](check.py)先校验 [b70ea47 的环运算程序](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/check.py)。[结果](results.json)含 10,368 个带符号频率、41,472 次剩余符号检查、243 个局部指数向量上的 7,776 项 Möbius 反演、250 个投影相位例和前 12 个归一化权的精确有理数立方。另以 24 个素元和 52 个扭转构成等径向权的有限矩阵，按 2,164 个形式商特征聚合 2,652 个有序非对角项，平方和与直接内积逐项求和同为 $5093/48$。另对 36 个有序非对角项用高斯权、范数比截断 8、浮点容差 $10^{-10}$ 对照 Poisson 两侧，计 4,128 个原项与 66,408 个对偶项。高斯试算只核归一化，未作为紧支撑定理或渐近估计的证据。

本目录用 Python 3.10 以上标准库复算。

```sh
python3 -BI -S check.py | cmp results.json -
```
