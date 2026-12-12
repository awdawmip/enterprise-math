# 同侧配对只需求一条范数锥曲线

这是[正文](README.md)计数之外的计算结论。仍取允许的原始核，任选 \(I=P\) 或 \(Q\)，\(J\) 为另一个参数。以下始终把三元平方类按 \(0,I^2,J^2\) 排序。取两个二 Selmer 类
\[
                  U_\alpha=(\alpha,\alpha,1),\qquad
                  U_\beta=(\beta,\beta,1)
\]
其中 \(\alpha,\beta\) 是 \(\mathcal P_I\) 的非空子集乘积。**允许两者有共同素因子**。本节不要求这两个类与竖直空间正交。若落在正文的 \(S_I\)，其在余块里的配对就是这里的值，不需要竖直修正。

## 1. 只用整数和剩余类的公式

置 \(\Delta=I^2-J^2\)，它可为负。取
\[
  A^2+B^2=\alpha,\qquad
  z^2-\alpha y^2=\Delta t^2,\qquad \gcd(y,z,t)=1.                 \tag{10}
\]
第一式可对各 \(p\mid\alpha\) 用二平方和定理，再在高斯整数中相乘。第二式是 \([U_\alpha]\) 的一个投影锥，按[三元约化](../core98_full/conic.md)可得到本原整数解。令 \(H=\alpha y-Az-BJt\)。

对 \(p\in\mathcal P_I\) 如下给一个非零的 \(p\) 进平方类代表 \(c_p\)。

- 若 \(p\nmid\alpha\)，则在 \(H\not\equiv0\bmod p\) 时取 \(c_p=2\alpha H\)，在 \(H\equiv0\bmod p\) 时取 \(c_p=y\)。
- 若 \(p\mid\alpha\)，令 \(u=B/A\bmod p,\ h=u z+J t\bmod p\)。在 \(h\ne0\) 时取 \(c_p=2B h\)，在 \(h=0\) 时取 \(c_p=\alpha B J t\)。

写 \(\eta_p\) 为奇素数处非平方单位的指示位，\((\, ,\,)_p\) 为 Hilbert 符号。则以乘法符号记
\[
 \boxed{\displaystyle
 \langle U_\alpha,U_\beta\rangle
   =\prod_{p\in\mathcal P_I}(c_p,\beta)_p
      \prod_{\substack{p\mid J\\p\equiv3\bmod4}}
       (-1)^{v_p(J)\eta_p(\alpha)\eta_p(\beta)} .}               \tag{11}
\]
所有 \(c_p\) 只依赖源类的 (10)。给定两个整数表示后，式 (11) 不需要再开局部平方根。第二行的 \(c_p\) 在 \(h=0\) 时含一次 \(p\)，必须保留 Hilbert 符号的赋值项。

## 2. 切线和消去的地方

按[前篇式 (3)、(4)](../core98_full/local.md)，源二覆盖的方程可写为
\[
 \alpha X^2-\alpha Y^2=I^2T^2,\qquad
 \alpha X^2-Z^2=J^2T^2 .
\]
目标第三项为一，无需计算第三条切线。前两条取
\[
 L_0=\alpha yY-zZ+\Delta tT,\qquad
 L_I=\alpha X-AZ-BJT .
\]
切点分别为 \((y,z,t)\) 与 \((1,A,B/J)\)，允许有理缩放。局部贡献为 \((L_0L_I,\beta)_p\)。在好素数处，第二个切点也本原，因为 \(J\) 是单位，首项为一。两条线的值都取偶赋值，证明见前篇局部公式第 1 节。实处、2 处、奇 \(p\mid D\) 以及 \(p\mid J,\ p\equiv1\bmod4\) 处，\(\beta\) 都是局部平方，分别由正号、\(\beta\equiv1\bmod8\) 和[局部像表](../core98_full/odd.md)推出。故只须处理下列几类素数。

如遇线值为零，沿用前篇的邻域约定。即在共同的任意小邻域内避开有限个切线零点，非零线值的平方类不变，已知的单位条件和坐标整除条件也能保持。

## 3. \(p\mid I,\ p\nmid\alpha\)

考虑模 \(p\) 的非退化锥
\[
                 \alpha x^2-Z^2-J^2T^2=0 .
\]
\(v=(y,z,t)\) 和 \(w=(1,A,B/J)\) 均为非零锥点，因为 \(\Delta\equiv-J^2\)。锥有 \(p+1\) 个射影点，可从已知点作直线参数化。舍去 \(x=0\) 的至多两点和两个切点，仍可选到一点，因为原始族有 \(p\ge7\)。保持 \(Z,T\) 的提升，分别由
\[
 \alpha X^2=Z^2+J^2 T^2,\qquad
 \alpha Y^2=Z^2-\Delta T^2
\]
取 \(X\equiv Y\equiv x\bmod p\)，由 Hensel 引理可行。在此点上 \(L_0,L_I\) 均为单位，模 \(p\) 即同一锥上 \(v,w\) 的切线值。

向量 \(v,w\) 的双线性积为 \(H\bmod p\)。若 \(H\ne0\bmod p\)，由[前篇式 (7)](../core98_full/local.md)的三维行列式恒等式，在 \(\mathbf F_p\) 中有
\[
          L_0L_I\sim2(\alpha J^2)H\sim2\alpha H .
\]
若 \(H=0\bmod p\)，锥点 \(v\) 在 \(w\) 的切线上，故二者成比例。首项比较给 \(v=yw\)，\(y\ne0\bmod p\)，线值乘积的类为 \(y\)。这证明第一组规则。若 \(p\notin\mathcal P_I\)，则 \(\beta\) 是单位，和该单位类配对为一。

## 4. \(p\mid\alpha\)

\(\alpha\) 平方自由，故 \(A,B\) 均为单位。若 \(t\) 或 \(z\) 被 \(p\) 整除，(10) 强制二者都被整除，进而 \(p\mid y\)，与本原矛盾。故 \(u=B/A\) 定义且 \(u^2\equiv-1\bmod p\)，又 \(zt\) 是单位。令 \(M=I^2/\alpha\)，取
\[
   T=1,\qquad X=(1+M)/2,\qquad Y=(1-M)/2,\qquad
   Z^2=\alpha X^2-J^2,\quad Z\equiv uJ\bmod p .
\]
根可提升，且 \(X^2-Y^2=M\)。两线模 \(p\) 分别是
\(L_I\equiv-2BJ,\ L_0\equiv-Jh\)。若 \(h\ne0\)，相乘得到 \(2Bh\) 的平方类。

若 \(h=0\)，将第一切点的 \(z\) 改号，得 \(L_0^-\equiv-2J^2t\bmod p\)。由[前篇改号恒等式 (6)](../core98_full/local.md)，\(L_0\) 的类为 \(-\alpha\Delta L_0^-\)，且 \(-\Delta\) 为平方。故 \(L_0L_I\sim\alpha\cdot4BJ^3t\sim\alpha BJt\)，正是第二组规则。

## 5. \(p\mid J,\ p\equiv3\bmod4\)

第一锥的系数全是单位。以下点在此锥的投影本原，故 \(L_0\) 的赋值偶。若 \(\alpha\) 是平方，取 \(T=0,\ Z=1,\ X^2=Y^2=1/\alpha\)。可选 \(X\) 的符号使 \(L_I\) 是单位。

若 \(\alpha\) 是非平方，由[前篇二分取点法](../core98_full/local.md)选正整数 \(a,b\) 使 \(a,b\) 为非零平方，\(a+b\) 为非平方，皆指模 \(p\)。取 \(T=1,\ V=J^2a/(a+b)\)。则 \(\alpha X^2=V,\ \alpha Y^2=V-I^2,\ Z^2=V-J^2\) 均可解，\(Y\) 是单位，\(X,Z\) 都在 \(J\mathbf Z_p\)。这时
\[
                L_I/J=\alpha(X/J)-A(Z/J)-B
\]
是非退化整锥 \(\alpha x^2-z^2-u^2=0\) 在本原点 \((1,A,B)\) 的切线，于本原点 \((X/J,Z/J,1)\) 的值。由同一偶赋值论证，\(v_p(L_I)\equiv v_p(J)\bmod2\)。因 \(\beta\) 是单位，此处正给出 (11) 第二个乘积。证毕。
