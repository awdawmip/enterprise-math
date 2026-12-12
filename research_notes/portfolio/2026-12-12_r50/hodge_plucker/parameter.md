# 用固定的二次方程检测全部有限阶

本节证明[主文的定理二](README.md)。只需给定[固定族与嵌入](../hodge_degree/model.md)，在 $o$ 附近缩小一次也不改变 $R_n$。把缩小后的仿射基底 $T$ 写成 $\mathbf A^b$ 中的闭子簇，取坐标 $t$。用 $L=\mathcal O_\mathcal A(1)$ 表示相对超平面丛。

## 1　六维有限投影和一个固定乘法表

在中央纤维作一般线性投影到 $\mathbf P^6$，中心与 $A$ 不交。由总族射影性，缩小 $T$ 后这七条线性形式在总族无公共零点。所得
$$
 \pi:\mathcal A\longrightarrow\mathbf P^6_T
$$
有限平坦。确实拉回 $\mathcal O(1)$ 为 $L$，丰沛性排除正维纤维，真且拟有限即有限。源和靶均光滑且维数同为 15，故奇迹平坦性适用。记 $\mathcal F=\pi_*\mathcal O_\mathcal A$，这是局部自由的交换代数层，与任意底变换相容。它的秩为 $6!\,3m^6$。

在每条复纤维上，$\mathcal F$ 为 7 正则的。对 $1\le i\le6$，
$$
 H^i(\mathbf P^6,\mathcal F(7-i))=
 H^i(\mathcal A_t,L^{7-i})=0
$$
由 Kodaira 消失及阿贝尔簇的典范丛平凡得到。又由有限映射对偶，
$\mathcal F^\vee\simeq\mathcal F(7)$ 在每条纤维上成立，因
$\pi_*\omega_{\mathcal A_t}\simeq\mathcal F^\vee\otimes\omega_{\mathbf P^6}$。
于是 $\mathcal F(7)$ 和 $\mathcal F^\vee$ 在纤维上均 0 正则。由 Riemann–Roch 和 $h=m\theta$，它们的截面数均为
$$
 L_7=3(7m)^6.
$$
这里用 Castelnuovo–Mumford 正则性定理的两个标准结论，0 正则层由全局截面生成，且这些截面与任意非负次齐次多项式相乘生成对应扭转的截面。

由上同调换基和局部平凡化，缩小一次后在 $\mathbf P^6_T$ 上有
$$
 \mathcal E=\mathcal O(-7)^{L_7}
   \overset{\rho}{\twoheadrightarrow}\mathcal F
   \overset{\iota}{\hookrightarrow}\mathcal H=\mathcal O^{L_7}.
 \tag{14}
$$
第一箭头取 $\mathcal F(7)$ 的评价，第二箭头取 $\mathcal F^\vee$ 评价的对偶。各核、余核均为向量丛。特别 $\iota$ 在任意换基后仍单射。将 $\rho\otimes\rho$、$\mathcal F$ 的乘法和 $\iota$ 复合，得到固定映射
$$
 \mathcal E\otimes\mathcal E\to\mathcal H,
 \qquad (i,j)\longmapsto (C_{ij}^{k,7}(t;u))_{k\le L_7},
 \tag{15}
$$
其中 $C_{ij}^{k,7}$ 是 $u=(u_0,\ldots,u_6)$ 的 14 次齐次式。对 $1\le l<7$，再将 $\mathcal F(l)$ 的 $L_l=3(ml)^6$ 个纤维截面基在 $T$ 上局部平凡化。这里同样用 Kodaira 消失和上同调换基。把 (15) 输入端的 $\rho$ 改为这些截面给出的 $\mathcal O(-l)^{L_l}\to\mathcal F$，得到 $2l$ 次表 $C_{ij}^{k,l}$。不要求这六个评价映射作为层映射满射。所有表的系数都是 $T$ 上正则函数，各固定一个 $t$ 的多项式代表。令
$$
 D=\max\left(2,\ \text{基底方程的次数},\
                 2+\max_{i,j,k,\,1\le l\le7}\deg_t C_{ij}^{k,l}\right).
 \tag{16}
$$
这些选择都与 $n,s$ 无关。

对任意 $q\ge7$，在 $\mathbf P^6_{R_n}$ 上
$$
 H^0(\mathcal E(q))\longrightarrow H^0(\mathcal F(q))
                 =H^0(A_n,L^q)
 \tag{17}
$$
满射。中央满射由 0 正则性给出，且右侧的 $H^0$ 在中央换基时相容，因为中央高次上同调为零。也可逐层用极大理想滤过，得到 $H^0$ 自由且换基。再用 Nakayama 引理即得 (17)。只对给定 $q$ 和局部环使用该论证，无须为无限个 $q$ 重复缩小基底。

## 2　未知量和方程

给定一个候选 $s\ge1$。由[生成丛降秩](bundles.md)取秩六、行列式为 $L^s$ 的丛。选 12 个生成截面。由 Plücker 嵌入，得到 $\binom{12}6=924$ 个无公共零点的 $L^s$ 截面 $s_J$，满足 Grassmann 簇的齐次二次方程。这里 $J$ 遍历六元列标集。该步骤在完整的 $A_n$ 上成立。

令 $l=\min(s,7)$。每个 $s_J$ 都能用 $L_l$ 个 $u$ 次数为 $s-l$ 的齐次多项式 $Z_{Ji}(u)$ 表示。对 $s\ge7$ 用 (17)，对 $s<7$ 直接用所选截面基。进一步只需给其中 $L_s=3(ms)^6$ 个单项式系数赋予未知量。确实，先在中央纤维将各输入位置和各次为 $s-l$ 的单项式配对，取其像。这组截面张满，选出恰为一组基的 $L_s$ 个配对。对 $A_n$，相同的配对由 Nakayama 引理仍生成整个截面模，故其余系数可以固定为零。此选择只对中央点作一次线性代数，无需在别处仍为基。把保留的系数和 $t$ 合在一起作为仿射变量，共
$$
 M(s)=b+924 L_s .
$$
每条 Plücker 式写成 $\sum_{J,K}c_{JK}s_J s_K=0$，系数取固定整数。对每个 $k=1,\ldots,L_7$ 加入下式的全部 $u$ 系数方程
$$
 \sum_{J,K,i,j} c_{JK} C_{ij}^{k,l}(t;u) Z_{Ji}(u) Z_{Kj}(u)=0 .
 \tag{18}
$$
左边为 $u$ 的 $2s$ 次式，在未知量上的次数至多 $D$。由 (14) 的可换基单射，(18) 与原 Plücker 方程等价，包含非约化底。其余只加固定基底方程。特别不需对每个 $s$ 重新生成总族理想的消元式。

所得闭参数概形记作 $\mathcal P_s$。用 $l$ 对应的评价映射恢复实际截面，在 $\mathcal P_s$ 上要求它们无公共零点，得到开集 $\mathcal P_s^\circ$。这是开条件，因为总族射影，公共零点的像闭。给定的生成丛经上述操作给出 $\mathcal P_s^\circ$ 的 $R_n$ 点。反向在此开集上，截面定义到 Grassmann 簇的态射，拉回万有商得到总族上的秩六向量丛。这样恢复的是实际向量丛，因而在曲线特殊化时无需跟踪有理分母和附加竖直循环。

## 3　非支配分支及显式阶数阈值

反设 $\mathsf{Alg}$ 不成立。若有上述 $R_n$ 点，记中央点为 $y\in\mathcal P_s^\circ$。通过 $y$ 的 $\mathcal P_s$ 每个不可约分支都不支配 $T$。否则在该分支开集 $\mathcal P_s^\circ$ 上，前节的总向量丛给出纤维间相容的第三 Chern 类，平坦 Weil 投影在 $y$ 处非零，沿整个连通开集保持。具体地可取通过 $y$ 并进入支配分支指定稠密开集的曲线，正规化后用光滑真族上同调的局部平凡性。也可直接将该开集上的拓扑丛类在每个局部平凡化邻域限制到纤维。于是在几何泛点有非零 Weil 投影的循环，矛盾。这里与[前篇模型的泛点判据](../hodge_degree/model.md)使用同一平坦子局部系统。

在 $T$ 上用八个通过 $o$ 的一般线性方程截得在 $o$ 光滑的曲线，其切线避开上述有限多个真闭像闭包在 $o$ 的切锥。可取这样的直线，因为 $T$ 光滑九维，各切锥维数至多八。再取一个仿射线性函数 $\ell$，限制到曲线为 $o$ 处的一阶参数。将八个线性方程加入 $\mathcal P_s$ 的方程，所得理想记作 $I$。通过 $y$ 的每条约化分支的基底像在 $o$ 附近仅剩 $o$，故 $\ell\in\sqrt{I_y}$。

由[前篇有效幂次界第 4 节](../hodge_degree/bound.md)所用的 [Kollár，Theorem 6.1](https://arxiv.org/pdf/math/9805091v1)，在 $M$ 个变量中由次数至多 $D$ 的多项式生成的理想满足
$$
 (\sqrt I)^{M D^{M+1}}\subset I.
$$
该推论先用至多 $M+1$ 个一般线性组合保持零点集，再用文献的素理想乘积包含。它在局部化后仍成立。取 $M=M(s)$，可知 $\ell^{\mathcal N(s)}\in I_y$。将原来 $R_n$ 点限制到上述曲线的第 $n$ 阶截断，给出了这个局部商环的点，故该一阶参数的 $\mathcal N(s)$ 次幂必须消失。于是
$$
 n+1\le M(s)D^{M(s)+1}.
$$
这就证明了[主文定理二](README.md)的判据。又因 $M(s)\le M(1)s^6$，对上式取对数得所列下界。若 $\mathsf{Alg}$ 成立，[前篇的总族提升](../hodge_degree/cycles.md)给 $u(n)$ 一致上界，再用 $\mu(n)\le u(n)$ 及单调性即得最终恒定。
