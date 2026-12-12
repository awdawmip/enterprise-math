# 正平方类上的秩公式

沿用[正文](README.md)第 3 节。假定 \(a=r^2-s^2>b=2rs>0,\ r\equiv2\bmod4,\ s\) 奇，仍取允许的原始核。因 \(P=a+b,\ Q=a-b\)，有 \(a\equiv3\bmod8,\ b\equiv4\bmod8,\ P,Q\equiv7\bmod8\)。令
\[
 \mathcal A=\{p\mid a:p\text{ 奇}\},\qquad
 \mathcal B=\{p\mid b:p\text{ 奇}\},\qquad
 A=|\mathcal A|,\quad B=|\mathcal B|.
\]
本节 \(A,B\) 是素因子个数。定义二元矩阵和列
\[
 X=(\eta_p(q))_{p\in\mathcal A,\ q\in\mathcal B},
 \quad e_A=(\eta_p(-1))_{p\in\mathcal A},\qquad
 e=\binom{e_A}{0},\qquad S=\begin{pmatrix}0&X\\X^t&0\end{pmatrix}.
\]
把 \(\mathcal A,\mathcal B\) 依次拼接，按此顺序写 \(d=(v_p(ab)\bmod2)_p\) 为列向量。

## 1. 一个无需高次剩余的判别

**定理三。** 若 \(P,Q\) 都为素数，更一般地，若二者所有素因子均为 \(7\bmod8\)，且**各恰有一个奇重数素因子**，则完整二 Selmer 群等于竖直空间，第一配对秩和有理秩上界分别为
\[
 \begin{aligned}
   h &=2\big(\operatorname{rank}[X\mid e_A]-1\big),\\
   \operatorname{rank}E(\mathbf Q)
       &\le A+B+1-2\operatorname{rank}[X\mid e_A].                \tag{9}
 \end{aligned}
\]
故这条上界为零当且仅当 \(A=B+1\) 且增广方阵 \([X\mid e_A]\) 可逆。这是第一配对界的充要判别，没有把正上界解释成存在非挠点。

**证明。** 由[完整二 Selmer 压缩](../core98_full/odd.md)，\(W=V\) 有 \(1+A+B\) 维，基为 \(U_{-1}\) 加上 \(U_p\)（\(p\in\mathcal A\cup\mathcal B\)）。\(U_{-1}\) 的行列为零。以下只写其余正平方类。

正文式 (4) 的 \(H_0\) 矩阵为 \(S+ee^t\)。对 \(p,q\in\mathcal A\) 不同，相关两处贡献相加为 \(\eta_p(q)+\eta_q(p)=\eta_p(-1)\eta_q(-1)\)。同一素数的自项为 \(\eta_p(-1)\)，故左上角正是 \(e_A e_A^t\)。

令 \(u,v\) 分别为按上述顺序取 Jacobi 符号 \((p/P),(p/Q)\) 的非剩余位列，负号为 1。二次互反律给
\[
                         v=Sd,\qquad u=Sd+e.                    \tag{10}
\]
对 \(p\in\mathcal A\)，用 \(P\equiv b,\ Q\equiv-b\bmod p\)，因 \(v_2(b)=2\) 和 \(P,Q\equiv3\bmod4\)，分别得到 \(\eta_p(b)+\eta_p(-1)\) 与 \(\eta_p(b)\)。对 \(p\in\mathcal B\)，两项均为 \(\eta_p(a)+\eta_p(-1)\)，又因 \(a\equiv3\bmod4\)，这就是 \((p/a)\) 的非剩余位。式 (10) 对合数 \(P,Q\) 也成立。

在定理的奇重数假设下，式 (4) 的第二项恰为 \(uu^t+vv^t\)。所以正平方类上的配对矩阵
\[
   H=S+ee^t+uu^t+vv^t
     =S+e(Sd)^t+(Sd)e^t=(1+ed^t)S(1+de^t).                       \tag{11}
\]
末式用了 \(d^tSd=0\)。由 \(a\equiv3\bmod4\) 有 \(d^te=1\)，故 \(1+de^t\) 正好是沿 \(d\) 投影到 \(\ker e^t\)。于是 \(h\) 等于 \(S\) 在
\[
                    \ker e_A^t\oplus\mathbf F_2^B
\]
上的限制秩。其交叉部分的秩是 \(X\) 的列空间投到 \(\mathbf F_2^A/\langle e_A\rangle\) 的维数，即 \(\operatorname{rank}[X\mid e_A]-1\)。交替矩阵秩为此数两倍，得 (9)。设 \(w=\operatorname{rank}[X\mid e_A]\)，式 (9) 的界等于 \((A-w)+(B+1-w)\)。两项非负，故有上述零界判别。

## 2. 一般情形的误差维数

仍允许任意 \(P,Q\equiv7\bmod8\) 满足本节开头的条件。对每个 \(p\mid PQ\) 且 \(p\equiv1\bmod4\)，把在该处为平方的条件施加到 \(\mathcal A,\mathcal B\) 正平方类空间上，所得子空间记为 \(K\)，余维为 \(c\)。对 \(P,Q\) 分别数 \(3\bmod4\) 的奇重数素因子，记为 \(t_P,t_Q\)，二者均为奇数。置 \(h_*=2(\operatorname{rank}[X\mid e_A]-1)\)，则
\[
       h_*-2c-(t_P+t_Q-2)\ \le\ h\ \le\
                         h_*+(t_P+t_Q-2).                       \tag{12}
\]
这里 \(h\) 是竖直方块秩。因为 (10) 仍成立，(11) 右端在全空间的秩仍为 \(h_*\)。在 \(K\) 上，\(1\bmod4\) 的素数对 Jacobi 符号不贡献，\(u\) 是 \(t_P\) 个线性字符之和。用列拼成矩阵 \(C_P\) 表示这些字符在 \(K\) 上的限制。将 \(uu^t\) 换成逐个字符的外积和时，差为
\[
        C_P(I_{t_P}+\mathbf1\mathbf1^t)C_P^t .
\]
中间矩阵的秩是 \(t_P-1\)，因为 \(t_P\) 奇。\(Q\) 侧同理，再考虑限制到 \(K\) 最多损失 \(2c\) 秩得到 (12)。当 \(t_P=t_Q=1\) 时，竖直方块可直接在 \(K\) 上限制式 (11) 精确取得。

此压缩只用第一配对的竖直部分。出现 \(W/V\ne0\) 时仍须按[竖直矩形与余块](../core98_full/README.md)处理其他行，方可声称取得完整配对秩。
