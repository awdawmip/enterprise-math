# 余差首位与归一化极限

保留 [素数幂证明](powers.md) 的记号。令
$$
 D_{a,N}=W_{p^a N}-\varepsilon p W_{p^{a-1}N},\qquad
 c_a=\frac{D_{a,1}}{18p^{3a}b_{p^a}}\quad(a\ge1).
$$
**定理。** 对所有 $p>3$ 和任意正整数 $a,N$，$c_a\in\mathbf Z_p$，且
$$
 \boxed{\displaystyle c_{a+1}\equiv c_a\pmod{p^a},\qquad
 D_{a,N}\equiv18p^{3a}c_a N^3 b_{p^aN}\pmod{p^{4a}}.}
 \tag{31}
$$
因此 $c_a$ 有极限 $c_\infty\in\mathbf Z_p$，(31) 的第二式中可直接换成 $c_\infty$。取一位得到
$$
 \frac{D_{a,N}}{p^{3a}}\equiv
 18N^3 b_N\,\frac{W_p-\varepsilon p}{p^3}\pmod p.
 \tag{32}
$$
特别若 $N=1$ 且原始一次截断的余差赋值恰为三，则每一层 $D_{a,1}$ 的赋值恰为 $3a$。例如 $p=7$ 时 $(W_p-\varepsilon p)/p^3\equiv1\bmod p$。

## 1　核内三次项的维数

置
$$
 C(X,Y)=\Phi(X,Y)/G(X),\qquad
 A f=\varepsilon \mathcal L f/p^3\quad(f\in\mathscr K).
$$
由 [核内整除性](powers.md)，$A$ 把 $\mathscr K$ 映到自身。这里 $C\in1+p\mathscr A$，$C(0,0)=1$。对任意 $f\in\mathscr K$，
$$
 A f=\frac{C(X,Y)}{p^3}
 \sum_{i=0}^{p-1}b_i(pX,pY) f(pX,pY+i).
$$
去掉外面的单位 $C$，内和已被 $p^3$ 整除，且总次数至少四的系数都被 $p^4$ 整除。因此 $A f\bmod p$ 是总次数至多三的多项式。另令
$$
 F_1=\varepsilon(\mathcal L w-pw)/p^3\in\mathscr K .
$$
同理，去掉单位 $C$ 后第一项的分子是上式的内和，第二项的分子为 $-\varepsilon p w/C$。因 $C^{-1}\bmod p^3$ 的总次数至多二，故 $F_1\bmod p$ 也至多三次。

对 $\mathscr K$ 中任何模 $p$ 可用三次或以下多项式表示的元素，其模 $p$ 值都在 [三次关系](fourth.md) $R$ 张成的一维空间中。对 $p\ge23$ 用该文的九阶行列式即可。对小素数，逐行按 [引理三](powers.md) 乘 $p^{e_r}$ 后再删去末列 $Y^3$。下表的每个行列式均按 $(1,X,Y,X^2,XY,Y^2,X^3,X^2Y,XY^2)$ 排列。

| $p$ | 所用行 $r$ | 依序所用 $e_r$ | 行列式模 $p$ |
|---|---|---|---:|
|5|0,1,2,3,4,5,13,14,19|0,0,0,1,0,0,3,2,1|2|
|7|0,1,2,3,4,5,6,7,12|0,0,0,0,2,1,0,0,1|2|
|11|0 至 8|0,0,0,0,0,0,2,1,1|1|
|13|0 至 7 及 9|0,0,0,0,0,0,0,2,1|3|
|17|0 至 8|全零|10|
|19|0 至 8|全零|10|

[短积复算](powers.py) 给出具体行列式。由于 $R$ 的末列为 $-9$，可先减去一个倍数消掉该列，再用表中可逆性得到结论。

## 2　精确不动向量

对 $T\in\mathscr A$ 定义
$$
 \begin{aligned}
 (\mathcal D T)(X,Y)=9\big[&
 (X+Y+1/2)(Y+1/3)(Y+2/3)\,T(X,Y+1)\\
 &-2Y(X+Y)(2X+Y)\,T(X,Y)\big].
 \end{aligned}
$$
于是 $\mathcal D1=R$。在 [望远镜等式](fourth.md) (19) 的正负端点分别乘 $T(X,q+1),T(X,q)$，即得 $\mathcal D T\in\mathscr K$。$r=0$ 时两项分别为零。

**交换公式。** 有精确恒等式
$$
 A(\mathcal D T)=\mathcal D\big(C(X,Y)T(pX,pY)\big).
 \tag{33}
$$
证明时先在有理函数系数的连乘中消去中间项。计算 $\sum_{i<p} b_i(pX,pY)(\mathcal D T)(pX,pY+i)$。下端项恰为
$$
 -18p^3Y(X+Y)(2X+Y)T(pX,pY).
$$
上端项为
$$
 18p^3(Y+1)(X+Y+1)(2X+Y+1)\, b_p(pX,pY)T(pX,pY+p).
$$
把 $b_p$ 的每条阶乘中唯一含显式 $p$ 的线性因子抽出，乘上端点的三因子后得到
$$
 9p^3(X+Y+1/2)(Y+1/3)(Y+2/3)V(X,Y)\,T(pX,pY+p).
$$
这里先乘后消去分母，故在分母消失点也得到同一限制幂级数。再乘 $C(X,Y)/p^3$，由 $C(X,Y+1)=V(X,Y)C(X,Y)$ 得 (33)。

取收敛乘积
$$
 P_*(X,Y)=\prod_{j=0}^\infty C(p^j X,p^jY),\qquad R_*=\mathcal D P_*.
$$
因为 $C(0,0)=1$ 且 $C\in1+p\mathscr A$，第 $j$ 项与一之差可被 $p^{j+1}$ 整除，故 $P_*\in1+p\mathscr A$。于是
$$
 R_*\in\mathscr K,\qquad R_*\equiv R\bmod p,\qquad
 R_*(0,0)=P_*(0,1)\in\mathbf Z_p^\times,\qquad A R_*=R_* .
$$

## 3　逐步逼近

写
$$
 F_a=\varepsilon^a(\mathcal L^a w-p\mathcal L^{a-1}w)/p^{3a}=A^{a-1}F_1,
 \qquad \gamma_a=F_a(0,0)/R_*(0,0).
$$
由第一节，$F_1-\gamma_1 R_*\in p\mathscr K$。若 $F_a=\gamma_a R_*+p^a g$，$g\in\mathscr K$，则
$F_{a+1}=\gamma_a R_*+p^a A g$。第一节又给出 $A g\bmod p$ 落在 $R$ 的张成空间，因此去掉其在原点确定的倍数后又多一个 $p$。归纳得
$$
 F_a-\gamma_a R_*\in p^a\mathscr K,\qquad
 \gamma_{a+1}\equiv\gamma_a\bmod p^a.
 \tag{34}
$$
这一步用到 $\mathscr K$ 对除去公共的 $p$ 因子封闭，因为 $\Lambda_r$ 是取值于 $\mathbf Q_p$ 的精确线性泛函。

对 (34) 用 $\mathcal M_N$。左边 $\mathcal M_N(F_a)=D_{a,N}/p^{3a}$，而望远镜等式给出
$$
 \mathcal M_N(R_*)=18N^3 b_N P_*(0,N).
$$
由 (23) 以及 $G(0)=1$，
$$
 b_N\prod_{j=0}^{a-1} C(0,p^j N)=b_{p^aN},\qquad
 b_N P_*(0,N)\equiv b_{p^aN}\bmod p^{a+1}.
$$
从而
$$
 D_{a,N}/p^{3a}\equiv18N^3 b_{p^a N}\gamma_a\bmod p^a.
$$
取 $N=1$ 时，$18 b_{p^a}\equiv18 b_1=1\bmod p$，故 $c_a\equiv\gamma_a\bmod p^a$。这证明 (31)。再用 $b_{p^aN}\equiv b_N\bmod p$ 和 $c_a\equiv c_1\bmod p$ 就得到 (32)。

这里没有给出极限的特殊函数值。它由一个有误差精度的有限截断序列确定。若要求 $d$ 位，用第 $d$ 层即可，但直接算出该层需要长度 $p^d$ 的求和。
