# 恰用状态维数那么多的正整数探针

使用[总述](README.md)三层表示。原颜色计数为 $N_i>0$，$N=\sum N_i$，$n(q)=\sum N_i q_i$。选定 $k\ge2$。本节构造只需 $d(k)$ 次、对所有正电阻全局单射的探针。**这里最小化次数，未最小化每次的细分规模。** [构造程序](probes.py)中的界刻意取宽，实际整数可能非常大。

## 1　选坐标和三组方向

取正向量 $o=(1,\ldots,1,8N+1)$，以及 $k-1$ 个向量 $v_i$，其前 $k-1$ 个分量为 $N_k(1+\delta_{ij})$，最后分量为 $-(N-N_k+N_i)$。它们都在 $n=0$ 中，前 $k-1$ 列的矩阵可逆，且每个分量都非零。把任一分段向量记作
$$
                    q=u o+\sum_{i=1}^{k-1} z_i v_i .
$$
故 $u=n(q)/n(o)$。为计算 $z_i$，取 $s_i=(q_i-u)/N_k$，则 $z_i=s_i-\sum_{j<k}s_j/k$。

把 $C_2/3$ 在 $u=0$ 的值延拓为只含 $z$ 的齐二次式 $Q(z)=\sum_{i\le j}Q_{ij}z_i z_j$。采用[总述](README.md)的以下等价写法，
$$
\begin{aligned}
 F_4(q)&=u P(u,z)+9Q(z)^2,\\
 F_2(q)&=Q(z)+n(q)\left(L(q)+\sum_i R_i(q_{\ne i})/q_i\right),\\
 F_0(q)&=\frac1{36}+\frac n{15}\sum_i \frac{a_i}{q_i}
 + n^2\left(\sum_i\frac{b_i}{q_i^2}
             +\frac29\sum_{i<j}\frac{a_i a_j}{q_iq_j}\right).
\end{aligned}                                                           \tag{1}
$$
分组记坐标 $X=(P,Q)$、$Y=(L,(R_i)_i)$、$Z=(a,b)$。$P$ 用 $P(1,\alpha),\ |\alpha|\le3$ 作坐标，$\alpha$ 是非负整数多重指标，$Y$ 直接用单项式系数。由总述的有符号质量公式及 $|K|\le1/4$，所有合法点满足
$$
  -H\le Q_{ii}\le-1/18,\qquad |Q_{ij}|\le H,\qquad
       a_i\ge0,\quad \sum a_i\le1,\qquad H=(2N^2)^2 .                  \tag{2}
$$
确实 $Q(v_i)$ 的负值绝对值至少为 $\sum_e\ell_e v_{i,\operatorname{col}(e)}^2/18\ge1/18$。这里 $Q(v_i)$ 指原坐标在 $v_i$ 的值。混合系数用 $C_2$ 的双线性形式，$v_i$ 各分量绝对值至多 $2N$，所给上界已足够。

任意两组坐标之差在 (1) 中都得到**严格线性**的差式。其系数只依赖两组 $Q,a$ 的中点 $\bar Q,\bar a$，因二次式之差等于中点处一次项作用在增量上。中点仍满足 (2)。以下用 $\Delta$ 表示差。先解三个假想分离的问题，再用真实正整数调用同时解出三组。

## 2　四次层的 $X$ 块

取第一组方向 $\mathcal X$，均在 $u=1$，令
$$
 z=\alpha,\ |\alpha|\le3,\quad\text{或}\quad
 z=4e_i,\quad\text{或}\quad z=3e_i+e_j\ (i<j).
$$
这里 $e_i$ 为第 $i$ 个坐标向量。对应 $q$ 均为正整数，因为末分量至少为 $8N+1-4\cdot2N=1$。点数正好是 $\binom{k+2}{3}+\binom{k}{2}$。对 $|\alpha|\le3$，设 $\alpha_0=3-|\alpha|,\ w=(3u-\sum z_i,z)$，则
$$
 p_\alpha(q)=u\prod_{j=0}^{k-1}
     \frac{\prod_{r=0}^{\alpha_j-1}(w_j-ru)}{\alpha_j!}.
$$
在 $u=1$ 的低阶格点中，这个基函数只有在 $\alpha$ 处为一，其余为零。因维数相同，$uP=\sum p_\alpha P(1,\alpha)$。

设 $\max_{q\in\mathcal X}|\Delta F_4(q)|\le h$。四阶前向差分消去三次部分，用到的点均属于 $\mathcal X$。分别除以 $4!$ 与 $3!$ 后读到
$$
                 18\bar Q_{ii}\Delta Q_{ii},\qquad
         18\bar Q_{ii}\Delta Q_{ij}+18\bar Q_{ij}\Delta Q_{ii} .
$$
每个未除的差分绝对值至多 $16h$。据 (2) 得
$$
       |\Delta Q_{ii}|\le 2h/3,\qquad
       |\Delta Q_{ij}|\le(3+12H)h .
$$
低阶格点上 $\sum_{i\le j}|\alpha_i\alpha_j|\le9$，故
$$
       \|\Delta X\|_\infty\le K_X h,\qquad K_X=1+1458H(3+12H).
                                                                         \tag{3}
$$

## 3　二次层的 $Y$ 块

第二组 $\mathcal Y$ 只需在函数
$$
                   n(q)\left(L(q)+\sum_i R_i(q_{\ne i})/q_i\right)
$$
上选出 $k+k\binom{k}{2}$ 行可逆的求值矩阵 $B_Y$。先除已知的 $n(q)>0$。括号乘 $\prod q_i$ 后各变量次数至多三，所以 $1,\ldots,4$ 的笛卡尔积上求值足以判零。极部的唯一性见总述。

还可只枚举至多三个坐标不为一的点。括号中每个单项式至多涉及三个坐标。以全一向量为锚，将求值算子在每个坐标写成「取一」加「当前位置减取一」。展开乘积后，超过三个差分的项必为零。故这张小表已决定整个网格的值。按[程序](probes.py) `y_grid` 次序，每增加秩才保留一行，以有理消元得到 $\mathcal Y$。记 $K_Y=\|B_Y^{-1}\|_\infty$，矩阵范数为最大绝对行和。

## 4　零次层的 $Z$ 块

对每个 $i$，取 $q_i=1$、其他分量全为 $t$，再把其余分量换成 $2t$，共 $2k$ 行记作 $\mathcal Z$。$t$ 从二开始依次加倍。置 $s=1/t$，$B_i=N-N_i>0$。给第一行记
$$
 \begin{aligned}
 H_i(s)&=(F_0(q)-1/36)/n^2\\
 &=b_i+s^2\sum_{j\ne i}b_j+
 \frac29 s a_i\sum_{j\ne i}a_j+
 \frac29 s^2\sum_{j<h,\ j,h\ne i}a_j a_h+
 \frac{s\left(a_i+s\sum_{j\ne i}a_j\right)}{15(B_i+N_i s)} .
 \end{aligned}
$$
第二行即 $H_i(s/2)$。把差式的行按下式变换，依次置于前、后两个 $k$ 行块，
$$
      2t\big(\Delta H_i(s)-\Delta H_i(s/2)\big),\qquad
            2\Delta H_i(s/2)-\Delta H_i(s) .
$$
当 $s$ 趋于零，两个表达式的系数分别趋于
$$
    \Delta\left(\frac{a_i}{15B_i}+\frac29 a_i\sum_{j\ne i}a_j\right),
       \qquad \Delta b_i .
$$
这里只用有限有理式确定加倍过程一定终止，不在任何极限位置取探针。

极限矩阵的 $a$ 列块中，第 $j$ 列对角元为 $1/(15B_j)+(2/9)\sum_{i\ne j}\bar a_i$，列外绝对和恰为 $(2/9)\sum_{i\ne j}\bar a_i$。后半块为单位阵。故每列的对角元减去同列其他元素的绝对值之和均为正。对有限 $t$，这个差关于 $\bar a$ 是凹函数，因矩阵各项仿射。只在单纯形顶点 $0,e_1,\ldots,e_k$ 核验即可。取第一个使全部列、全部顶点的最小差 $\delta>0$ 的 $t$，必在有限次内出现。

对任意向量 $x$，变换后的矩阵 $J$ 满足 $\|Jx\|_1\ge\delta\|x\|_1$，由三角不等式逐列求和即得。行变换从原始 $\Delta F_0$ 到变换值的最大绝对行和至多 $4t$，故
$$
       \|\Delta Z\|_\infty\le K_Z\max_{\mathcal Z}|\Delta F_0|,
                         \qquad K_Z=8kt/\delta.                         \tag{4}
$$

## 5　用真实整数倍数合并

记 $K_*=\max(K_X,K_Y,K_Z)$。每个方向 $q$ 有以下非负量，
$$
 \begin{aligned}
 V(q)&=\sum_{i\le j}|z_i z_j|,\\
 U(q)&=\sum_\alpha |p_\alpha(q)|+18H V(q)^2+V(q)\\
 &\quad+n\left(\sum q_i+\sum_i\sum_{j\le h,\ j,h\ne i} q_j q_h/q_i\right)\\
 &\quad+\sum_i\left(\frac{n}{15q_i}+\frac{n^2}{q_i^2}\right)
            +\frac{4n^2}9\sum_{i<j}\frac1{q_i q_j}.
 \end{aligned}
$$
这是对 (1) 三层全部差式行的绝对行和上界，分别使用 $|\bar Q|\le H$ 的系数界和 $0\le\bar a_i\le1$。取 $U_*=\max_{\mathcal X\cup\mathcal Y\cup\mathcal Z} U(q)$，再取
$$
                T=1+\lfloor2K_* U_*\rfloor .
$$
真正执行的正整数探针为
$$
            T^2\mathcal X,\qquad T\mathcal Y,\qquad\mathcal Z .          \tag{5}
$$
每个探针只读 $\beta_2$ 一次，用已知 $n^4/2$ 转回 $F$。

把三组差式的行分别乘 $T^{-4},T^{-1},1$，列也按 $X,Y,Z$ 组乘相同因子。令 $r=1/T$，记 $F_{j,V}$ 为方向所在行上第 $j$ 层对坐标块 $V$ 的差式系数。由齐次性，变换后的矩阵恰为
$$
 \begin{pmatrix}
 F_{4,X}+r^4 F_{2,X}&r F_{2,Y}&r^4 F_{0,Z}\\
 r F_{4,X}+r^3 F_{2,X}&F_{2,Y}&r F_{0,Z}\\
 r^4(F_{4,X}+F_{2,X})&r F_{2,Y}&F_{0,Z}
 \end{pmatrix}.
$$
其常数项是前三节证明可逆的三个对角块，逆矩阵范数至多 $K_*$。其余项范数至多 $r U_*<1/(2K_*)$。对任何向量用三角不等式，整个矩阵使无穷范数至少保留 $1/(2K_*)$ 倍。于是相同读数只可能来自相同的三组坐标，而且
$$
    \|(\Delta X,\Delta Y,\Delta Z)\|_\infty
               \le 2K_*\,\max_{q\ \text{在 (5)}}|\Delta F(q)| .          \tag{6}
$$
这里变换后矩阵的输入应是 $(T^4\Delta X,T\Delta Y,\Delta Z)$，故 (6) 可直接成立。若输入量为 $\beta_2$，每行误差需先乘其自己的 $n^4/2$。这个保守界不保证探针在定点算术或相对误差下的经济性。

对来自合法圈的精确有理或代数观测，(1)、(2)、(5) 为有限实代数系统，(6) 在整个 (2) 域内成立，故可用实闭域消元与根隔离求唯一解。对于一般实输入直接常驻 (5) 的读数亦为连续最小维状态。求到坐标后，把后续的整数倍逐色相乘回代即可。上述不等式只约束必要域，未声称它们足以实现一组任意输入。
