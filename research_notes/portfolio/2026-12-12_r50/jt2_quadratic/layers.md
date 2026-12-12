# 含参递推、两端点和正分支乘积

## 1　整倍截断的一步精度

沿用[矩阵证明](matrix.md)的记号。固定正整数 $m$，取 $e=A,C_t,C_{-t}$。在 $e=A$ 时取 $\xi=X$，另两型取 $\xi=2X$，其中 $X\in\mathbf Z_p$。记
$$
 \mathbf Y_{a,e}=\mathbf S_{e,p^a m}(p^a\xi),\qquad
 \binom{u_{a,e}}{v_{a,e}}=
  \operatorname{diag}\big(p^{-\lceil a/2\rceil},p^{-\lfloor a/2\rfloor}\big)
  \mathbf Y_{a,e}.
 \tag{17}
$$
这里 $u,v$ 的参数 $m,X$ 暂不写出。由 (12)、(13) 有
$$
 \mathbf Y_{a,e}=R_A(p^{a-1}X)\mathbf Y_{a-1,e'}+O(p^{2a})
 \qquad (a\ge1).
 \tag{18}
$$
所用端项是 $p$ 整的。对任何 $\alpha\in\mathbf Z_p$，$(\alpha)_j/j!=(-1)^j\binom{-\alpha}j$ 由整数逼近得整性，所以 (12) 的端项还带有 $m^2$ 和未删去的 $b$ 因子。

(17) 两分量均整，且有
$$
 \begin{array}{c|cc}
 a &u_{a,e}-k v_{a-1,e'}& v_{a,e}-\lambda u_{a-1,e'}\\ \hline
 2j+1 & O(p^{2j}) & O(p^{2j+1})\\
 2j\ (j\ge1)&O(p^{2j})&O(p^{2j})
 \end{array} \tag{19}
$$
这是从 $a=0$ 起归纳的直接计算。奇步以前一层的 $p^j$ 提出后，首行还需除以 $p$，在 (10) 中第一列误差从 $p^{2j+1}$ 降到 $p^{2j}$。偶步前一层首项多一个 $p$，第二列误差本来又多一个 $p$，故两项都保持 $p^{2j}$。若 $X=0$，只有 (18) 的端项，(19) 的两行误差可分别加强到
$$
 \big(O(p^{3j+1}),O(p^{3j+2})\big),\qquad
 \big(O(p^{3j}),O(p^{3j})\big).
 \tag{20}
$$

相邻两次应用 (19)，用 $k\lambda=1$ 且 $e''=e$，得到
$$
 \begin{array}{c|cc}
 a\ge2 &u_{a,e}-u_{a-2,e}&v_{a,e}-v_{a-2,e}\\ \hline
 2j+1&O(p^{2j})&O(p^{2j})\\
 2j&O(p^{2j-1})&O(p^{2j-2})
 \end{array} \tag{21}
$$
所以每个归一化量在每种奇偶性上均收敛。对任意 $m,X$，奇层在模 $p^2$ 下由第一层确定，正偶层在模 $p^2$ 下由第二层确定。

## 2　把终止参数与原始截断放在同一张表内

以下固定 $m=1$。使用四种取法，第二列和第三列对应 (17) 的 $e,X$。最后两列为除以 $p$ 幂之前的值。
$$
\begin{array}{c|c|c|c|c}
 \text{标记}&e&X&\mathbf Y_{a,e}^{(1)}&\mathbf Y_{a,e}^{(2)}\\\hline
 -&A&-1/6&P_{n_a}(t)&P_{n_a}(t)-3P'_{n_a}(t)/t\\
 +&A& 1/3&P_{2n_a}(t)&P_{2n_a}(t)-3P'_{2n_a}(t)/t\\
 0&A&0&g_{p^a}&h_{p^a}\\
 \tau&C_\tau&0&B_a(\tau)&B_a(\tau)-3 B'_a(\tau)/\tau
\end{array} \tag{22}
$$
标记 $\tau$ 可为 $t$ 或 $-t$。第一行由 (14) 已证。第二行的两个上参为 $n_a+1/2,-n_a$，故给出 $P_{2n_a}$。对后两行保留全部下标至 $p^a-1$。分别记 (17) 的归一化列为 $u_a^s,v_a^s$，其中 $s$ 为标记。

四行的第零层都是 $(1,1)^t$。由 (19)、(20) 有
$$
 v_1^s\equiv\lambda\pmod p,\qquad
 u_1^0\equiv u_1^\tau\equiv k\pmod p,\qquad
 u_2^s\equiv1,\quad v_2^s\equiv\lambda u_1^s\pmod p.
 \tag{23}
$$
第一层 $A$ 型的两个截断都是 $X$ 的有限多项式，第 $j$ 次的系数含因子 $p^j$，因为分母只有 $k!$ 和常数单位，$k<p$。在 $X=1/3,-1/6$ 两点按权 $1,2$ 相加，线性项抵消。两终止行给出
$$
 u_1^++2u_1^-\equiv3u_1^0\equiv3k\pmod p,\qquad
 v_1^++2v_1^-\equiv3v_1^0\pmod {p^2}.
 \tag{24}
$$
首式只在证明三项均带 $p$ 后才作除法。另由 (20) 有
$v_1^0\equiv v_1^\tau\equiv\lambda\bmod p^2$。这里的 $\tau$ 两位置均为原始完整截断。

因此在奇层
$$
 u_a^++2u_a^-\equiv3u_a^\tau\equiv3k\pmod p,\qquad
 v_a^-\equiv\lambda\pmod p .
 \tag{25}
$$
在偶层 $a\ge2$ 有
$$
 u_a^s\equiv1,\qquad v_a^s\equiv\lambda u_1^s\pmod p,\qquad
 u_a^++2u_a^-\equiv3u_a^\tau\pmod {p^2}.
 \tag{26}
$$
末式在 $a=2$ 时用 (19) 取 $u_2^s\equiv k v_1^{s'}\bmod p^2$，再用 (24)，其中 $s'=-\tau$ 若 $s=\tau$，其他标记不变。对更高偶层用 (21)。同一推理还给出 $v_{2j}^++2v_{2j}^-\equiv3\bmod p$，所以
$$
 P'_{2n_{2j}}(t)+2P'_{n_{2j}}(t)\in p^{j+1}\mathcal O\qquad(j\ge1).
$$

## 3　读出三个乘积

由 (22)，写 $\eta_a=p$ 若 $a$ 奇，$\eta_a=1$ 若 $a$ 偶，则
$$
 \frac{3D_a}{p^{\lfloor a/2\rfloor}}
      =\eta_a u_a^--v_a^-=d_a,\qquad
 (U_a,V_a,F_a)
    =d_a\left(u_a^t,\frac{u_a^++2u_a^-}3,3u_a^-\right).
 \tag{27}
$$
由 (21) 即得全部整性以及[主文式 (3)](README.md) 的同奇偶第二位，偶层的额外等式由 (26) 得到。奇层由 (25) 得 $U_a\equiv V_a\equiv-1$。这给出奇层 UR，包含第一层。

现在为范数原函数使用[首层接口第 3 节](../jt2/ports.md)中从既有消元得到的同余
$$
 3u_1^-(p u_1^--v_1^-)=
    9\frac{P_{n_1}(t)}p\frac{P'_{n_1}(t)}t\equiv 3+2J_1\pmod p .
 \tag{28}
$$
这个输入可用同一首层接口中已保留 $x^p$ 的消元和 $g_p h_p\equiv p\bmod p^2$，后者也直接由 (23) 与 $k\lambda=1$ 得到。这里没有从自由改变的局部导数数据推演多项式恒等式。由 (23)，
$$
 1-\lambda u_1^-\equiv 2+2J_1/3\pmod p .
$$
当 $a$ 偶，(26)、(27) 给 $U_a\equiv V_a\equiv1-\lambda u_1^-$ 且 $F_a\equiv3(1-\lambda u_1^-)$。当 $a$ 奇，$F_a\equiv F_1$。最后用[原函数的逐位证明](primitive.md)中 $J_a\equiv(-1)^{a-1}J_1$，便得到[主文式 (2)](README.md)。
